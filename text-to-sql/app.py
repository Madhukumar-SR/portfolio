import os,hmac
from flask import Flask,request,jsonify,send_from_directory
from llm import available,ask
app=Flask(__name__)
app.config['MAX_CONTENT_LENGTH']=11*1024*1024
@app.get('/')
def index():return send_from_directory('static','index.html')
@app.get('/health')
@app.get('/_stcore/health')
def health():return jsonify(status='ok')
@app.get('/api/config')
def config():return jsonify(llm=bool(available() and os.getenv('LLM_ACCESS_TOKEN')))
def authorized():
    key=os.getenv('LLM_ACCESS_TOKEN','')
    return bool(available() and key and hmac.compare_digest(request.headers.get('X-LLM-Token',''),key))
@app.errorhandler(413)
def too_large(e):return jsonify(error='Upload exceeds size limit.'),413
def fail(msg,code=400):return jsonify(error=msg),code

from core import SCHEMA,PRESETS,run
@app.get('/api/catalog')
def catalog():return jsonify(schema=SCHEMA,presets=PRESETS)
@app.post('/api/query')
def query():
    d=request.get_json(silent=True) or {};sql=d.get('sql','')
    if not isinstance(sql,str):return fail('SQL must be text.')
    try:
        cols,rows=run(sql);return jsonify(columns=cols,rows=rows[:500],truncated=len(rows)>500)
    except Exception:return fail('Query rejected. Use a valid read-only SELECT against sales.')
@app.post('/api/generate')
def generate():
    if not authorized():return fail('LLM access is not configured or token is invalid.',403)
    d=request.get_json(silent=True) or {};q=d.get('question','')
    if not isinstance(q,str) or not q.strip() or len(q)>1500:return fail('Enter a business question.')
    try:
        sql=ask('Return exactly one SQLite SELECT statement, no markdown. Use only '+SCHEMA+'. Never modify data.',q).strip().removeprefix(chr(96)*3+'sql').removesuffix(chr(96)*3).strip()
        return jsonify(sql=sql)
    except Exception:return fail('Model request failed.',502)
