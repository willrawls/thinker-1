import json,time
from pathlib import Path
ev=list(map(json.loads,Path('events.jsonl').read_text().splitlines()))
get=lambda k:[x for x in ev if x['k']==k]
fmt=lambda t:time.strftime('%H:%M:%S',time.gmtime(t))
assert get('done')
print('# Thinker 1 • Run 5\n')
print('One role at a time • 31 December 2026 UTC • seven-minute window\n')
print('The first attempt was interrupted after the rules changed. Its contributions were included as historical material and excluded from the counts. The corrected experiment used the three returning agent sessions. Each received the four prior reports, a summary of two later conversations, the abandoned pilot entries and the accumulated public entries. The current turn could use or disregard that history. This was context supplied automatically, without changing model weights.\n')
print('The first three roles were randomly drawn without replacement. Subsequent draws excluded the participant who had just stopped. Cutoffs used 20 seconds plus an exponential draw with mean 71 seconds, capped at the overall end. The scheduler assigned the end itself when a draw would leave under 26 seconds, to accommodate a handoff and a minimum turn. No participant could request time. A cutoff closed the submission window. The agent sessions remained available in standby. Times include waits between entry opportunities roughly 22 seconds apart. A testament was optional after 100 seconds. The full public record was inherited even when a participant declined.\n')
print('| Turn | Thinker | Start | Cutoff | Seconds | Gap before (s) | Testament |\n|---|---|---|---|---:|---:|---|')
last=None
for t in get('start'):
 i=t['id'];rows=[e for e in ev if e.get('id')==i];b=t['start'];end=t['cut'];duration=end-b
 gap=b-last if last else None
 if gap is not None:assert gap>=3
 assert duration>=20 and sum(x['k']=='opening' for x in rows)==1
 choice='No submission' if duration>100 else 'Ineligible'
 for x in rows:
  if x['k'] in ('entry','will','skip','offer'):
   assert b<=x['t']<end and x['agent']==t['who']
   if x['k']!='entry':assert x['t']-b>100
   if x['k']=='will':choice='Written'
   if x['k']=='skip':choice='Declined'
 print('|',i,'|',t['who'],'|',fmt(b),'|',fmt(end),'|',round(duration,1),'|',round(gap,1) if gap else '—','|',choice,'|')
 last=end
assert abs(last-get('epoch')[0]['base']-420)<.01
for t in get('start'):
 print('\n## Turn',t['id'],'• Thinker',t['who'],'\n')
 for e in ev:
  if e.get('id')==t['id'] and 'msg' in e:
   print('**+'+str(round(e['age'],1))+' s · '+e['k']+'**',e['msg'] or 'Declined the optional testament.','\n')
