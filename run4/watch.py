import json,sys,time
from pathlib import Path
at=int(sys.argv[1])
while True:
 events=list(map(json.loads,Path('events.jsonl').read_text().splitlines()))
 for e in events[at:]:
  print(time.strftime('%T',time.gmtime(e['t'])),e['agent'],e.get('round',''), e['kind'], e.get('action',''),e.get('stage',''),e.get('reason',e.get('text','')),flush=True)
 at=len(events)
 if sum(x['kind']=='offline' for x in events)==9:break
 time.sleep(2)
