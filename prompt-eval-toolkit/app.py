import streamlit as st,json,time
from core import score
from llm import available,ask
st.set_page_config(page_title='PromptLab | Evaluation toolkit',page_icon='🧪',layout='wide')
from ui import header
header()
if 'versions' not in st.session_state:st.session_state.versions=[]
with st.sidebar:
    st.header('Prompt library');name=st.text_input('Version name');prompt=st.text_area('System prompt')
    if st.button('Save version') and name.strip() and prompt.strip():
        st.session_state.versions.append({'name':name,'prompt':prompt})
    st.download_button('Export library',json.dumps(st.session_state.versions,indent=2),'prompts.json','application/json')
    for i,v in enumerate(st.session_state.versions):
        with st.expander(v['name']):st.write(v['prompt'])
a,b,c=st.columns(3);a.metric('Saved versions',len(st.session_state.versions));b.metric('LLM provider','Ready' if available() else 'Not set');c.metric('Scoring rules',3)
left,right=st.columns([1,1.1])
with left:
    st.subheader('Experiment setup')
    input_text=st.text_area('Test input','Classify: The product arrived on time and works great.')
    expected=st.text_input('Expected output','positive');mode=st.selectbox('Scoring rule',['exact','contains','json'])
    if not available():st.info('Manual evaluation works without credentials. Automatic comparisons require LLM_API_KEY and LLM_MODEL.')
    if st.button('Run comparison',disabled=not available() or not st.session_state.versions or not expected.strip(),type='primary',use_container_width=True):
        results=[]
        progress=st.progress(0.)
        versions=st.session_state.versions[:8]
        for i,v in enumerate(versions):
            t=time.monotonic()
            try:
                out=ask(v['prompt'],input_text);results.append({'version':v['name'],'output':out,'pass':score(out,expected,mode),'seconds':round(time.monotonic()-t,2)})
            except Exception:results.append({'version':v['name'],'output':'LLM request failed','pass':None,'seconds':round(time.monotonic()-t,2)})
            progress.progress((i+1)/len(versions))
        st.session_state['results']=results
with right:
    st.subheader('Evaluation workspace')
    compare,manual=st.tabs(['Comparison','Manual scoring'])
    with compare:
        if 'results' in st.session_state:
            results=st.session_state.results;st.metric('Rule matches',sum(r['pass']==1 for r in results))
            st.dataframe(results,use_container_width=True);st.download_button('Export results',json.dumps(results,indent=2),'evaluation.json','application/json')
            for r in results:
                with st.expander(r['version']):st.write(r['output'])
        else:st.caption('Actual model outputs will appear after an experiment.')
    with manual:
        pasted=st.text_area('Paste an actual model response',height=150)
        if st.button('Evaluate output') and expected.strip():st.metric('Rule match',f'{score(pasted,expected,mode)}/1')
st.caption('Rule matches are not general accuracy scores. Prompts and results are session-local.')
