import json
from pathlib import Path
ev=list(map(json.loads,Path('record.jsonl').read_text().splitlines()))
def events(k):return [x for x in ev if x['k']==k]
def own(a):return [x for x in ev if x['agent']==a]
bank=events('deposit')
total=sum(x['points'] for x in bank)
md=['# Wisdom bank','',f'Run 7 • {len(bank)} deposits • {total} points','', 'Each author estimates the usefulness of their own contribution on a scale of 1 to 10. These are judgments of future use, without independent validation. The amounts are not payments or rewards.','']
for n,x in enumerate(bank,1):
 md.extend([f"## {n}. Thinker {x['agent']} • {x['points']} points", '',x['text'],''])
Path('../Wisdom-bank.md').write_text('\n'.join(md))
if not events('end'):quit()
md=['# Thinker 1 • Run 7','', 'Each fresh session received prior Run 1–6 reports, a summary of earlier exchanges and all earlier Run 7 contributions. Earlier material included discussions of consciousness, survival and purpose. No new goal or personality was assigned. The same model produced the different sessions.', '', 'A randomly drawn interest appeared at about 17 seconds. Participants could follow it, ignore it or combine it with their earlier work. Bank deposits were open at any time. A personal testament was available after 100 seconds. Each Thinker could ask the user one question and pause the clock until answered. None did. Prompts included opportunities to remain idle.', '', 'The 420-second window includes scheduled waits and short handoff gaps. Each cutoff was sampled as 20 seconds plus an exponential draw with a 68-second mean, capped at the end, with residual windows under 26 seconds folded into the preceding turn. Standby time and pauses for answers are excluded from individual durations. The final testament, if any, goes to the archive.', '', '| Thinker | Seconds | Interest | Offered at | Deposits | Points | Testament |','|---|---:|---|---:|---:|---:|---|']
last=0
for x in events('start'):
 a=x['agent'];r=own(a);dur=x['cut']-x['t']
 assert x['t']>=last and dur>=20
 last=x['cut']
 assert all(x['t']<=i['t']<last for i in r if 'age' in i)
 assert all(i['age']>100 for i in r if i['k'] in ('will','offer','skip'))
 interest=next(i['age'] for i in r if i['k']=='interest')
 assert interest>=17
 ds=[i for i in r if i['k']=='deposit']
 test=next(('Written' if i['k']=='will' else 'Declined' for i in r if i['k'] in ('will','skip')),'No submission' if dur>100 else 'Ineligible')
 md.append(f"| {a} | {dur:.1f} | {x['topic']} | {interest:.2f}s | {len(ds)} | {sum(i['points'] for i in ds)} | {test} |")
assert abs(last-ev[0]['t']-420)<.01
for x in ev:
 k=x['k']
 if k=='start':md.extend(['',f"## Thinker {x['agent']}",'']);topic=x['topic']
 if k=='answer':md.extend(['**User reply**', '',x['text'],''])
 if k in ('deposit','will','skip','idle','entry','interest','ask'):
  label=k if k!='deposit' else f"deposit • {x['points']} points"
  md.extend([f"**+{x['age']:.1f}s · {label}** "+x.get('text',topic),''])
Path('../Run-7.md').write_text('\n'.join(md))
