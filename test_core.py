import importlib.util, sqlite3, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).parent
def module(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
rag=module('rag_core','document-qa-rag/core.py')
sql=module('sql_core','text-to-sql/core.py')
prompt=module('prompt_core','prompt-eval-toolkit/core.py')
tasks=module('task_core','task-management-api/store.py')
class CoreTests(unittest.TestCase):
    def test_document_retrieval(self):
        results,backend=rag.retrieve([(1,'Revenue grew by ten percent in Q4.'),(2,'The company launched a mobile app.')],'What was revenue growth?')
        self.assertEqual(results[0][0],1)
    def test_no_retrieval(self):
        results,_=rag.retrieve([(1,'Revenue grew.')],'kangaroo');self.assertEqual(results,[])
    def test_sql_presets(self):
        for query in sql.PRESETS.values():self.assertTrue(sql.run(query)[1])
        self.assertEqual(sql.run(sql.PRESETS['Number of records'])[1],[(240,)])
    def test_sql_blocks_mutations(self):
        for query in ['DELETE FROM sales','SELECT * FROM sqlite_master','SELECT load_extension(\'foo\')','SELECT * FROM sales; DROP TABLE sales','WITH x AS (SELECT 1) DELETE FROM sales']:
            with self.subTest(query=query),self.assertRaises((ValueError,sqlite3.Error)):sql.run(query)
    def test_prompt_evaluation(self):
        self.assertEqual(prompt.score('Positive','positive','exact'),1)
        self.assertEqual(prompt.score('not negative','positive','contains'),0)
        self.assertEqual(prompt.score('{"x":1,"y":2}','{"y":2,"x":1}','json'),1)
        self.assertEqual(prompt.score('not JSON','{}','json'),0)
    def test_task_store(self):
        with tempfile.TemporaryDirectory() as t:
            path=str(Path(t)/'tasks.sqlite3')
            with tasks.db(path) as c:
                c.execute('INSERT INTO tasks(title,assignee,status) VALUES (?,?,?)',tasks.validate({'title':' Review report ','assignee':'Demo','status':'todo'}))
            with tasks.db(path) as c:
                row=c.execute('SELECT * FROM tasks').fetchone();self.assertEqual(row['title'],'Review report');c.execute('UPDATE tasks SET status=? WHERE id=?',('done',row['id']))
            with tasks.db(path) as c:self.assertEqual(c.execute('SELECT status FROM tasks').fetchone()[0],'done')
            with self.assertRaises(ValueError):tasks.validate({'title':'','status':'unknown'})
if __name__=='__main__':unittest.main(verbosity=2)
