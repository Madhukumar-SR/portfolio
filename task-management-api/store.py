import sqlite3, os
from contextlib import contextmanager
STATES={'todo','doing','done'}
@contextmanager
def db(path):
    c=sqlite3.connect(path,timeout=5);c.row_factory=sqlite3.Row
    try:
        c.execute('CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY AUTOINCREMENT,title TEXT NOT NULL,assignee TEXT NOT NULL,status TEXT NOT NULL CHECK(status IN (\'todo\',\'doing\',\'done\')))');yield c;c.commit()
    finally:c.close()
def validate(data):
    if not isinstance(data,dict):raise ValueError('Expected an object.')
    title=data.get('title','');assignee=data.get('assignee','');status=data.get('status','todo')
    if not isinstance(title,str) or not 1<=len(title.strip())<=120:raise ValueError('Title required, maximum 120 characters.')
    if not isinstance(assignee,str) or len(assignee)>80:raise ValueError('Assignee maximum 80 characters.')
    if status not in STATES:raise ValueError('Invalid status.')
    return title.strip(),assignee.strip(),status
