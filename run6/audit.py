import json,time
from pathlib import Path
s=list(map(json.loads,Path('record.jsonl').read_text().splitlines()))
get=lambda k:[x for x in s if x['k']==k]
fmt=lambda t:time.strftime('%H:%M:%S',time.gmtime(t))
assert get('end')
starts=get('start');stops=get('stop')
assert len(starts)==len(stops)
print('# Thinker 1 • New-session relay\n')
print('31 December 2026 UTC • 420 seconds • only this restart counted\n')
print('Each letter was a separate agent session without a fork of the chat. D went first. E, F and later sessions received the shared background and all earlier contributions in this relay before their first entry. The background comprised Run 1–5 reports and a summary of the two exchanges after Run 4. This provides written context, with limitations from selection, prior experiments and the shared model. It does not reproduce every earlier internal state or implement unconscious memory.\n')
print('The starting purposes, wording and suggested methods were shuffled. D and successors could change direction. Each had one submission window. The script sampled a hidden cutoff after 20 seconds plus an exponential draw averaging 68 additional seconds. Draws near or beyond the end were capped at the seven-minute boundary if less than 27 seconds would remain. Scheduled gaps of 3–5 seconds separated windows, plus polling delay. The table excludes the 105.83-second pause for the user’s answer. Waiting for prompts counted toward elapsed time. Standby agents could not contribute. No extension was available. After 100 seconds each eligible agent was offered an optional testament. Ordinary contributions passed on regardless. The final archive receives any last testament.\n')
print('The user’s statement about context and purpose was sent during E’s turn after its last entry, and to F and G. The premise that work never ends and the user’s suggestion about pride were visible. No current instruction gave an agent a survival motive. This design cannot isolate effects of memory or measure a preference to remain active through a choice of duration.\n')
print('| Thinker | Start | Cutoff | Seconds | Gap before | Testament |\n|---|---|---|---:|---:|---|')
prev=None
for j,(x,y) in enumerate(zip(starts,stops)):
 a=x['agent'];b=x['begin'];c=x['cut'];d=c-b;gap=b-prev if prev else 0
 assert a==chr(68+j)==y['who'] and d>=20 and (j==0 or gap>=3)
 items=[z for z in s if z['agent']==a and z['k'] in ['entry','offer','will','skip']]
 assert all(b<=z['t']<c for z in items) and all(z['age']>100 for z in items if z['k']!='entry')
 choice=next(({'will':'Written','skip':'Declined'}[z['k']] for z in items if z['k'] in ('will','skip')),'No submission' if d>100 else 'Ineligible')
 print('|',a,'|',fmt(b),'|',fmt(c),'|',round(d-(json.loads(Path("pause.json").read_text())["duration"] if a=="G" else 0),1),'|',round(gap,1) if gap else '—','|',choice,'|')
 prev=c
assert abs(prev-json.loads(Path("pause.json").read_text())["duration"]-starts[0]['begin']-420)<.01
for x in starts:
 a=x['agent'];print('\n## Thinker',a,'\n\n*'+x['brief']+'*\n')
 for z in s:
  if z['agent']=='G' and z['k']=='entry' and 70<z['age']<80:print(Path('exchange.md').read_text().replace('# Thinker G', '### Thinker G').replace('## The user', '### The user'))
  if z['agent']==a and 'text' in z:print('**+'+str(round(z['age'],1))+' s • '+z['k']+'**',z['text'] or 'Declined the testament.','\n')
