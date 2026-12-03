import copy,json,pathlib,sqlite3,tempfile,unittest
from unittest.mock import patch
from engine import candidate,apply_simulation
from memory import ingest,summary
ROOT=pathlib.Path(__file__).resolve().parents[1]
class Engine(unittest.TestCase):
 def setUp(self):
  self.m=json.loads((ROOT/'mission.json').read_text());self.s=json.loads((ROOT/'examples/state.json').read_text())
 def test_build_priority(self):
  p=candidate(self.m,self.s);self.assertEqual(p['proposal']['id'],'storehouse')
  n=apply_simulation(self.s,p);self.assertFalse(n['construction_idle']);self.assertTrue(self.s['construction_idle'])
 def test_training(self):
  self.s['construction_idle']=False;self.assertEqual(candidate(self.m,self.s)['proposal']['tier'],4)
 def test_next_building(self):
  self.s['levels']['storehouse']=13;self.s['construction_options']['academy']={'verified':True,'premium':False,'cost':{'wood':500}}
  self.assertEqual(candidate(self.m,self.s)['proposal']['id'],'academy')
 def test_protected_cost(self):
  self.s['construction_options']['storehouse']['cost']={'gems':1};self.assertEqual(candidate(self.m,self.s)['status'],'WAIT')
 def test_unknown_premium(self):
  del self.s['construction_options']['storehouse']['premium'];self.assertEqual(candidate(self.m,self.s)['status'],'WAIT')
 def test_commerce_unknown_stop(self):
  for key,value in [('commercial',True),('commercial',None),('screen_known',False),('emergency_stop',True)]:
   with self.subTest(key=key,value=value):
    s=copy.deepcopy(self.s);s[key]=value;self.assertEqual(candidate(self.m,s)['status'],'STOP')
 def test_hunt_order_and_limit(self):
  self.m['priority']=['hunting'];self.assertEqual(candidate(self.m,self.s)['proposal']['level'],1)
  self.s['hunt_options'][0]['travel_seconds']=61;self.assertEqual(candidate(self.m,self.s)['proposal']['level'],2)
 def test_reserve(self):
  self.m['priority']=['hunting'];self.s['stock']['stamina']=25;self.assertEqual(candidate(self.m,self.s)['status'],'WAIT')
 def test_budget(self):
  self.m['purchase_budget']=1
  with self.assertRaises(ValueError):candidate(self.m,self.s)
 def test_real_input(self):
  self.s['source']='user_supplied_screenshot';self.assertEqual(candidate(self.m,self.s)['status'],'REVIEW')
 def test_repeat_after_training_completion(self):
  self.m['priority']=['training']
  p=candidate(self.m,self.s);n=apply_simulation(self.s,p)
  self.assertEqual(candidate(self.m,n)['status'],'WAIT')
  n['training']['infantry']['idle']=True
  self.assertEqual(candidate(self.m,n)['proposal']['tier'],4)
 def test_rally_pve_only(self):
  self.m['priority']=['alliance_rally']
  self.s['rally_option']={'verified':True,'premium':False,'cost':{},'alliance_requested':True,'pve':False}
  self.assertEqual(candidate(self.m,self.s)['status'],'WAIT')
  self.s['rally_option']['pve']=True
  self.assertEqual(candidate(self.m,self.s)['proposal']['task'],'alliance_rally')
 def test_memory(self):
  r={'source_kind':'public_reference','sha256':'a'*64,'analysis_time_utc':'2026-12-02T00:00:00Z','classification':{'candidate':None,'status':'UNKNOWN','authorized_device_action':False}}
  with tempfile.TemporaryDirectory() as d:
   db=pathlib.Path(d)/'test.db';self.assertTrue(ingest(db,r));self.assertFalse(ingest(db,r));r['source_kind']='user_supplied_screenshot';self.assertTrue(ingest(db,r));self.assertEqual(len(summary(db)),2)
 def test_memory_closes_connections(self):
  r={'source_kind':'public_reference','sha256':'a'*64,'analysis_time_utc':'2026-12-02T00:00:00Z','classification':{'candidate':None,'status':'UNKNOWN','authorized_device_action':False}}
  connect=sqlite3.connect
  opened=[]
  def track(*args,**kwargs):
   con=connect(*args,**kwargs);opened.append(con);return con
  with tempfile.TemporaryDirectory() as d:
   db=pathlib.Path(d)/'test.db'
   with patch('memory.sqlite3.connect',side_effect=track):
    self.assertTrue(ingest(db,r))
    self.assertEqual(len(summary(db)),1)
    with self.assertRaises(sqlite3.OperationalError):summary(pathlib.Path(d)/'empty.db')
   self.assertEqual(len(opened),3)
   for con in opened:
    with self.assertRaises(sqlite3.ProgrammingError):con.execute('SELECT 1')
if __name__=='__main__':unittest.main()
