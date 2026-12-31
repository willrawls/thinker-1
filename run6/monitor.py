import time,json
from pathlib import Path
p=Path('record.jsonl');n=0
while True:
 ev=list(map(json.loads,p.read_text().splitlines())) if p.exists() else []
 for x in ev[n:]:
  if x['k']!='prompt':print(time.strftime('%T',time.gmtime(x['t'])),x.get('who',x['agent']),x['k'],x.get('brief',x.get('text','')),flush=True)
 n=len(ev)
 if ev and ev[-1]['k']=='end':break
 time.sleep(.5)
