import fcntl,time,json,sys
from pathlib import Path
with open('record.jsonl','r+') as f:
 fcntl.flock(f,fcntl.LOCK_EX)
 data=list(map(json.loads,f))
 st=[x for x in data if x['k']=='start'][-1]
 ep=data[0]
 assert data[-1]['k']!='end'
 if sys.argv[1]=='pause':
  assert not Path('hold').exists()
  Path('hold').write_text(json.dumps([time.time(),st['cut'],ep['end']]))
  st['cut']=ep['end']=time.time()+86400*365
 else:
  t,old,end=json.loads(Path('hold').read_text())
  dt=time.time()-t
  st['cut']=old+dt;ep['end']=end+dt
  print('Pause seconds',dt)
  Path('pause.json').write_text(json.dumps(dict(start=t,duration=dt,agent=st['agent'])))
 f.seek(0);f.truncate()
 for r in data:print(json.dumps(r),file=f)
