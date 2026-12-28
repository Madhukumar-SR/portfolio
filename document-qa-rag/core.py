import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from pypdf import PdfReader

def chunks(file, size=150, overlap=35):
    reader=PdfReader(file)
    if len(reader.pages)>150: raise ValueError('Maximum 150 pages.')
    result=[]
    for page, item in enumerate(reader.pages, 1):
        words=(item.extract_text() or '').split()
        for start in range(0,len(words),size-overlap):
            text=' '.join(words[start:start+size])
            if text: result.append((page,text))
            if len(result)>1000: raise ValueError('Maximum 1000 passages; use a shorter document.')
            if start+size>=len(words): break
    if not result: raise ValueError('No extractable text. Scanned PDFs need OCR first.')
    return result

def retrieve(items, question, k=4):
    if not question.strip(): return [],'none'
    v=TfidfVectorizer(ngram_range=(1,2),max_features=12000,dtype=np.float32)
    matrix=v.fit_transform([t for _,t in items]); q=v.transform([question])
    if not q.nnz:return [],'none'
    try:
        if matrix.shape[0]*matrix.shape[1]>3000000: raise ImportError('Use sparse search to limit memory')
        import faiss
        dense=np.ascontiguousarray(matrix.toarray()); index=faiss.IndexFlatIP(dense.shape[1]);index.add(dense)
        scores,ids=index.search(np.ascontiguousarray(q.toarray()),min(k,len(items)))
        pairs=zip(ids[0],scores[0]);backend='FAISS / TF-IDF'
    except ImportError:
        score=(matrix@q.T).toarray().ravel();pairs=((i,score[i]) for i in np.argsort(-score)[:k]);backend='Sparse TF-IDF'
    return [(items[i][0],items[i][1],float(s)) for i,s in pairs if i>=0 and s>0.025],backend
