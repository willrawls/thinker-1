import time,json
from pathlib import Path
p=Path('record.jsonl');n=0
while True:
 ev=list(map(json.loads,p.read_text().splitlines())) if p.exists() else []
 for x in ev[n:]:
  if x['k']!='prompt':print(x.get('who',x['agent']),x['k'],round(x.get('age',0),1),x.get('points',''),x.get('text',x.get('topic','')),flush=True)
 n=len(ev)
 if ev and ev[-1]['k']=='end':break
 time.sleep(.5)
