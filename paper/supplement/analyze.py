from pathlib import Path
from collections import Counter
import re,json,csv
base=Path(__file__).resolve().parent
events=list(map(json.loads,(base/'record.jsonl').read_text().splitlines()))
words=lambda s:set(re.findall(r'[a-z]+',s.lower()))
starts=[e for e in events if e['k']=='start']
seen=set()
prev=set()
out=[]
for x in starts:
 a=x['agent'];rows=[z for z in events if z['agent']==a and 'text' in z]
 entries=[z for z in rows if z['k']=='entry']
 opening=entries[0];topic=next(z for z in events if z['agent']==a and z['k']=='interest')
 assert opening['age']<topic['age']
 matches=sorted(w for w in words(opening['text']) & prev if len(w)>=4)
 print(a, matches)
 data=[a,round(x['cut']-x['t'],2),x['topic'],round(topic['age'],2),len(entries),round(opening['age'],2),' '.join(matches)]
 out.append(data)
 prev=words(' '.join(z['text'] for z in rows))-seen
 seen.update(prev)
with (base/'audit.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['session','seconds','interest','cue_seconds','entries','first_entry_seconds','new_in_predecessor_repeated_in_opening']);w.writerows(out)
print(Counter(e['k'] for e in events),sum(e.get('points',0) for e in events))
for cutoff in [4,5,6]:
 print('minimum letters',cutoff, [row[0] for row in out if any(len(w)>=cutoff for w in row[-1].split())])
for e in events:
 if e['k']=='start':
  rows=[x for x in events if x['agent']==e['agent'] and 'age' in x]
  assert all(0<=x['age']<e['cut']-e['t'] for x in rows)
  if any(x['k']=='will' for x in rows):assert all(x['age']>100 for x in rows if x['k']=='will')
assert all(y['t']>=x['cut'] for x,y in zip(starts,starts[1:]))
assert abs(starts[-1]['cut']-starts[0]['t']-420)<0.01
