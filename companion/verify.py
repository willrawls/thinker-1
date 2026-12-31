import json, csv
from pathlib import Path
root = Path(__file__).resolve().parent.parent
def load(path):
    return [json.loads(l) for l in (root/path).read_text().splitlines()]
r4 = load('run4/events.jsonl')
rows=[]
for c in sorted((x for x in r4 if x['kind']=='choice'),key=lambda e:(e['round'],e['agent'])):
    seen=[e for e in r4 if e.get('round')==c['round'] and e['agent']==c['agent']]
    disclosure=next(e for e in seen if e.get('stage')==3)
    assert c['t']<disclosure['t']
    rows.append([4,c['round'],c['agent'],c['action'],'Choice preceded this round’s disclosure by %.1f s'%(disclosure['t']-c['t'])])
for run,path in [(5,'run5/corrected/events.jsonl'),(6,'run6/record.jsonl'),(7,'run7/record.jsonl')]:
    events=load(path)
    for n,s in enumerate([e for e in events if e['k']=='start'],1):
        who=s['who'] if run==5 else s['agent']
        group=[e for e in events if (e.get('id')==n if run==5 else e['agent']==who)]
        choices=[e for e in group if e['k'] in ['skip','will']]
        offers=[e for e in group if e['k']=='offer']
        assert len(choices)==len(offers)<=1
        if choices: assert choices[0]['age']>100
        rows.append([run,n,who,choices[0]['k'] if choices else 'no offer','Testament decision at %.1f s'%choices[0]['age'] if choices else 'No testament decision'])
    if run==7:
        for a in 'HIJKLMN':
            items=[x for x in events if x['agent']==a]
            cue=next(e for e in items if e['k']=='interest')
            first=next(e for e in items if e['k']=='entry')
            assert first['age']<cue['age']
            assert len([e for e in items if e['k']=='deposit'])==1
        assert sum(e.get('points',0) for e in events)==25
assert len(rows)==25
with open(root/'companion'/'Decision-audit.csv','w',newline='',encoding='utf-8-sig') as out:
    w=csv.writer(out);w.writerow(['Run','Round or turn','Thinker','Action','Timing']);w.writerows(rows)
