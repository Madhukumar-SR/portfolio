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

import time
from core import score
def fields(d):
    expected=d.get('expected','');mode=d.get('mode','exact')
    if not isinstance(expected,str) or not expected.strip() or len(expected)>6000 or mode not in ('exact','contains','json'):raise ValueError()
    return expected,mode
@app.post('/api/score')
def manual():
    d=request.get_json(silent=True) or {}
    try:
        expected,mode=fields(d);output=d.get('output','')
        if not isinstance(output,str) or len(output)>12000:raise ValueError()
        return jsonify(match=score(output,expected,mode))
    except (ValueError,TypeError):return fail('Enter valid output, expected answer and scoring rule.')
@app.post('/api/compare')
def compare():
    if not authorized():return fail('LLM access is not configured or token is invalid.',403)
    d=request.get_json(silent=True) or {}
    try:
        expected,mode=fields(d);prompt=d.get('prompt','');input_text=d.get('input','')
        if not isinstance(prompt,str) or not isinstance(input_text,str) or not prompt.strip() or len(prompt)>6000 or len(input_text)>6000:raise ValueError()
    except (ValueError,TypeError):return fail('Enter valid prompt and input.')
    try:
        t=time.monotonic();output=ask(prompt,input_text)
        return jsonify(output=output,match=score(output,expected,mode),seconds=round(time.monotonic()-t,2))
    except Exception:return fail('Model request failed.',502)
