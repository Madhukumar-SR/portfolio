import os,hmac
from flask import Flask,request,jsonify,send_from_directory
from store import db,validate
app=Flask(__name__);app.config['MAX_CONTENT_LENGTH']=64*1024
PATH=os.getenv('TASK_DB','tasks.sqlite3');KEY=os.getenv('TASK_API_KEY','')
@app.before_request
def authorize():
    if request.path.startswith('/api/') and request.method in {'POST','PUT','DELETE'}:
        if not KEY:return jsonify(error='Read-only demo: configure TASK_API_KEY for writes.'),403
        if not hmac.compare_digest(request.headers.get('X-API-Key',''),KEY):return jsonify(error='Invalid API key.'),401
@app.get('/')
def index():return send_from_directory('static','index.html')
@app.get('/health')
def health():return jsonify(status='ok')
@app.get('/api/tasks')
def list_tasks():
    with db(PATH) as c:return jsonify([dict(r) for r in c.execute('SELECT * FROM tasks ORDER BY id DESC LIMIT 500')])
@app.get('/api/tasks/<int:id>')
def get_task(id):
    with db(PATH) as c:r=c.execute('SELECT * FROM tasks WHERE id=?',(id,)).fetchone();return (jsonify(dict(r)),200) if r else (jsonify(error='Not found'),404)
@app.post('/api/tasks')
def create():
    try:values=validate(request.get_json(silent=True))
    except (ValueError,TypeError):return jsonify(error='Invalid title, assignee or status.'),400
    with db(PATH) as c:
        cur=c.execute('INSERT INTO tasks(title,assignee,status) VALUES (?,?,?)',values);return jsonify(id=cur.lastrowid),201
@app.put('/api/tasks/<int:id>')
def update(id):
    try:values=validate(request.get_json(silent=True))
    except (ValueError,TypeError):return jsonify(error='Invalid title, assignee or status.'),400
    with db(PATH) as c:
        cur=c.execute('UPDATE tasks SET title=?,assignee=?,status=? WHERE id=?',(*values,id));return (jsonify(status='updated'),200) if cur.rowcount else (jsonify(error='Not found'),404)
@app.delete('/api/tasks/<int:id>')
def delete(id):
    with db(PATH) as c:
        cur=c.execute('DELETE FROM tasks WHERE id=?',(id,));return (jsonify(status='deleted'),200) if cur.rowcount else (jsonify(error='Not found'),404)
