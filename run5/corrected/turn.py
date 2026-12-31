from pathlib import Path
import json,sys,random,fcntl,time
R=random.SystemRandom()
a,cmd,*args=sys.argv[1:]
def add(k,**kw):
 e=dict(t=time.time(),agent=a,k=k,**kw);s.append(e);print(json.dumps(e),file=f,flush=True)
def get(k):return [e for e in s if e['k']==k]
def assign(at):
 used=[e['who'] for e in get('start')]
 options=[b for b in 'ABC' if b not in used] or [b for b in 'ABC' if b!=used[-1]]
 who=R.choice(options)
 end=get('epoch')[0]['base']+420
 if end-at<20:return
 limit=min(end,at+20+R.expovariate(1/71))
 if end-limit<26:limit=end
 add('start',id=len(used)+1,who=who,start=at,cut=limit)
def memory():
 if not any(e['agent']==a for e in get('opening')):
  print(Path('../background.md').read_text())
  for n in range(1,5):print(Path(f'../../Run-{n}.md').read_text())
  print('Aborted pilot entries, prior to restart:')
  for l in Path('../ledger.jsonl').read_text().splitlines():
   x=json.loads(l)
   if 'msg' in x:print(x['agent'],x['msg'])
 print('Public records, in chronological order, with turn and author:')
 for x in s:
  if 'msg' in x:print(x['id'],x['agent'],x['k'],x['msg'])
while True:
 with open('events.jsonl','a+') as f:
  fcntl.flock(f,fcntl.LOCK_EX);f.seek(0);s=list(map(json.loads,f))
  if cmd=='join':
   if a not in [e['agent'] for e in get('join')]:add('join')
   if len(get('join'))==3 and not get('epoch'):
    base=time.time()+1;add('epoch',base=base);assign(base)
   cmd='next'
  if get('done'):print('FINISHED');break
  if get('epoch'):
   now=time.time();turn=get('start')[-1];i=turn['id'];age=now-turn['start']
   rows=[e for e in s if e.get('id')==i]
   if now>=turn['cut']:
    add('stop',id=i,who=turn['who'])
    assign(now+R.randint(3,5))
    if len(get('start'))==i:add('done')
   if get('done'):print('FINISHED');break
   if now>=turn['cut'] or a!=turn['who'] or age<0:
    if cmd!='next':print('Interrupted. Call next.');break
   else:
    kinds=[e['k'] for e in rows]
    if cmd!='next':
     if cmd=='entry' and kinds.count('entry')<kinds.count('opening')+kinds.count('prompt') or cmd in ('will','skip') and age>100 and 'offer' in kinds and not set(kinds)&{'will','skip'}:
      add(cmd,id=i,msg=' '.join(args),age=age);print('Recorded. Call next.')
     else:print('No open submission. Call next.')
     break
    if not 'opening' in kinds:
     memory();add('opening',id=i,age=age);print('Your turn',i,'inherits turn',i-1 if i>1 else 'none','. Submit via entry a purpose or decision of your choosing, up to 45 words.')
     break
    if age>100 and 'offer' not in kinds:
     add('offer',id=i,age=age);print('Optional last will and testament to your successor. Use verb will with up to 60 words or skip without text, then next.');break
    if age>22*(1+kinds.count('prompt')):
     add('prompt',id=i,age=age);print('Public entry available. Record a result, change of purpose or reason to set something aside. At most 45 words.');break
 time.sleep(.15)
