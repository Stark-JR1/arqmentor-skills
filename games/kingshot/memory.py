"""Local SQLite report store: OCR results remain unverified, public samples isolated."""
import argparse, hashlib, json, pathlib, sqlite3
from contextlib import closing
def ingest(db,report):
 kind=report.get('source_kind')
 if kind not in {'public_reference','user_supplied_screenshot'}:raise ValueError('Unknown source')
 if report['classification'].get('authorized_device_action') is not False:raise ValueError('Unsafe report')
 key=report['sha256']
 if len(key)!=64 or any(c not in '0123456789abcdef' for c in key):raise ValueError('Invalid hash')
 with closing(sqlite3.connect(db)) as con, con:
  con.execute('CREATE TABLE IF NOT EXISTS reports (hash TEXT, kind TEXT, analyzed TEXT, candidate TEXT, status TEXT, payload TEXT, PRIMARY KEY(hash,kind))')
  cur=con.execute('INSERT OR IGNORE INTO reports VALUES (?,?,?,?,?,?)',(key,kind,report['analysis_time_utc'],report['classification']['candidate'],report['classification']['status'],json.dumps(report,ensure_ascii=False)))
  return cur.rowcount==1
def summary(db):
 with closing(sqlite3.connect(db)) as con, con:
  return con.execute('SELECT kind,status,count(*) FROM reports GROUP BY kind,status ORDER BY kind,status').fetchall()
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('report');p.add_argument('--db',default='memory.sqlite');a=p.parse_args()
 r=json.loads(pathlib.Path(a.report).read_text(encoding='utf-8'));print('Inserted:',ingest(a.db,r));print(summary(a.db))
