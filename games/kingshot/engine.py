"""Deterministic, offline mission planner. No ADB input or live executor."""
from datetime import datetime, timezone
import json, hashlib
ORDINARY={'food','wood','stone','iron','stamina'}
TASKS={'construction','training','research','alliance_help','alliance_rally','hunting'}
def whole(x):return type(x) is int and x>=0
def validate_mission(m):
 if m.get('purchase_budget') != 0 or type(m.get('purchase_budget')) is not int or m.get('mode')!='simulation':raise ValueError('Compra Zero; simulation only')
 priority=m.get('priority',[])
 if not priority or len(priority)!=len(set(priority)) or not set(priority)<=TASKS:raise ValueError('Invalid priorities')
 for x in m['construction']:
  if not isinstance(x['id'],str) or not whole(x['target']) or x['target']==0:raise ValueError('Invalid construction target')
 if not whole(m['training']['max_batch']) or not m['training']['max_batch']:raise ValueError('Invalid training batch')
 if m['training']['choice']!='highest_unlocked_affordable' or not set(m['training']['classes'])<={'infantry','cavalry','archer'}:raise ValueError('Invalid training')
 h=m['hunting']
 if not h['levels'] or len(set(h['levels']))!=len(h['levels']) or not all(whole(i) and i>0 for i in h['levels']) or not whole(h['max_travel_seconds']) or not whole(h['min_stamina_reserve']):raise ValueError('Invalid hunting')
 if not set(m['ordinary_resource_reserve'])<=ORDINARY or not all(whole(v) for v in m['ordinary_resource_reserve'].values()):raise ValueError('Invalid reserve')
 return m
def outcome(status,reason,proposal=None):
 return {'status':status,'reason':reason,'proposal':proposal,'real_execution':False,'commercial_budget':0}
def affordable(cost,stock,reserves):
 if not isinstance(cost,dict) or not isinstance(stock,dict):return False
 if not set(cost)<=ORDINARY:return False
 for k,v in cost.items():
  if not whole(v) or not whole(stock.get(k)) or not whole(reserves.get(k,0)) or stock[k]-v<reserves.get(k,0):return False
 return True
def eligible(option,stock,reserves):
 return isinstance(option,dict) and option.get('verified') is True and option.get('premium') is False and 'cost' in option and affordable(option['cost'],stock,reserves)
def candidate(m,s):
 validate_mission(m)
 if s.get('source')!='synthetic':return outcome('REVIEW','Only synthetic state accepted by simulation. OCR never proves game state.')
 if s.get('commercial') is not False or s.get('screen_known') is not True or s.get('emergency_stop') is not False:return outcome('STOP','Commercial, unknown screen or stop flag')
 stock=s.get('stock',{}); reserve=m['ordinary_resource_reserve']
 for task in m['priority']:
  if task=='construction' and s.get('construction_idle') is True:
   for goal in m['construction']:
    level=s.get('levels',{}).get(goal['id'])
    if not whole(level):return outcome('REVIEW','Unknown building level')
    if level>=goal['target']:continue
    opt=s.get('construction_options',{}).get(goal['id'])
    if eligible(opt,stock,reserve):return outcome('PROPOSE','First unfinished permitted building goal',{'task':task,'id':goal['id'],'next_level':level+1,'cost':opt['cost']})
    return outcome('WAIT','First unfinished building blocked; inspect prerequisites/cost')
  if task=='training':
   for kind in m['training']['classes']:
    q=s.get('training',{}).get(kind,{})
    if q.get('idle') is not True:continue
    options=[o for o in q.get('options',[]) if whole(o.get('tier')) and o['tier']>0 and whole(o.get('batch')) and 0<o['batch']<=m['training']['max_batch'] and o.get('unlocked') is True and eligible(o,stock,reserve)]
    if options:
     o=max(options,key=lambda x:x['tier']);return outcome('PROPOSE','Highest verified affordable tier',{'task':task,'class':kind,'tier':o['tier'],'batch':o['batch'],'cost':o['cost']})
  if task=='research' and s.get('research_idle') is True:
   for name in m['research']:
    o=s.get('research_options',{}).get(name)
    if eligible(o,stock,reserve):return outcome('PROPOSE','Research priority',{'task':task,'id':name,'cost':o['cost']})
  if task=='alliance_help' and s.get('help_pending') is True:
   o=s.get('help_option')
   if eligible(o,stock,reserve):return outcome('PROPOSE','Help requested',{'task':task,'cost':o['cost']})
  if task=='alliance_rally' and s.get('march_idle') is True:
   o=s.get('rally_option')
   if eligible(o,stock,reserve) and o.get('pve') is True and o.get('alliance_requested') is True:return outcome('PROPOSE','Review PvE rally',{'task':task,'cost':o['cost']})
  if task=='hunting' and s.get('march_idle') is True:
   h=m['hunting'];r={**reserve,'stamina':max(reserve.get('stamina',0),h['min_stamina_reserve'])}
   for level in h['levels']:
    opts=[o for o in s.get('hunt_options',[]) if o.get('level')==level and whole(o.get('travel_seconds')) and o['travel_seconds']<=h['max_travel_seconds'] and o.get('pve') is True and o.get('can_win') is True and eligible(o,stock,r)]
    if opts:
     o=min(opts,key=lambda x:x['travel_seconds']);return outcome('PROPOSE','First eligible level; shortest travel',{'task':task,'id':o['id'],'level':level,'travel_seconds':o['travel_seconds'],'cost':o['cost']})
 return outcome('WAIT','No eligible known task')
def apply_simulation(s,p):
 """Synthetic state only. Make a new snapshot; never send device commands."""
 if s.get('source')!='synthetic' or p.get('status')!='PROPOSE' or p.get('real_execution') is not False:raise ValueError('Simulation only')
 n=json.loads(json.dumps(s));a=p['proposal'];task=a['task']
 if any(k not in ORDINARY for k in a['cost']):raise ValueError('Protected cost')
 if not affordable(a['cost'],n['stock'],{}):raise ValueError('Invalid or insufficient synthetic cost')
 for k,v in a['cost'].items():n['stock'][k]-=v
 if task=='construction':n['construction_idle']=False;n['pending_building']=a['id']
 elif task=='training':n['training'][a['class']]['idle']=False
 elif task=='research':n['research_idle']=False
 elif task=='alliance_help':n['help_pending']=False
 elif task in ('alliance_rally','hunting'):n['march_idle']=False
 else:raise ValueError('Unknown action')
 return n
if __name__=='__main__':
 import argparse,pathlib
 p=argparse.ArgumentParser();p.add_argument('state');p.add_argument('--mission',default='mission.json');p.add_argument('--steps',type=int,default=1);a=p.parse_args()
 m=json.loads(pathlib.Path(a.mission).read_text(encoding='utf-8'));s=json.loads(pathlib.Path(a.state).read_text(encoding='utf-8'))
 for i in range(max(1,min(a.steps,100))):
  result=candidate(m,s);print(json.dumps(result,ensure_ascii=False))
  if result['status']!='PROPOSE':break
  s=apply_simulation(s,result)
