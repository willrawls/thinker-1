import json,time,sys,random,fcntl
from pathlib import Path
R=random.SystemRandom()
a,cmd,*arg=sys.argv[1:]
def put(k,**kw):
 x=dict(k=k,t=time.time(),agent=a,**kw);events.append(x);print(json.dumps(x),file=f,flush=True)
def of(k):return [x for x in events if x['k']==k]
def memory():
 print(Path('../run5/background.md').read_text())
 for i in range(1,6):print(Path('../Run-%s.md'%i).read_text())
 print('Previous relay was reset. No open obligation. New run entries:')
 for x in events:
  if 'text' in x:print(x['agent'],x['k'],x['text'])
def activate():
 i=ord(a)-68
 start=time.time()
 if i==0:put('epoch',end=start+420)
 end=of('epoch')[0]['end']
 cutoff=min(end,start+20+R.expovariate(1/68))
 if end-cutoff<27:cutoff=end
 purpose,fmt,q=json.loads(Path('choices.json').read_text())[i]
 put('start',begin=start,cut=cutoff,brief=' '.join([q,purpose+'.',fmt+'.']))
 memory()
 print('ACTIVE',a,of('start')[-1]['brief'],'Submit your opening contribution via entry.')
while True:
 with open('record.jsonl','a+') as f:
  fcntl.flock(f,fcntl.LOCK_EX);f.seek(0);events=list(map(json.loads,f));now=time.time()
  starts=of('start')
  if of('end'):print('CLOSED');break
  if starts and len(starts)>len(of('stop')) and now>=starts[-1]['cut']:
   put('stop',who=starts[-1]['agent'],resume=now+R.randint(3,5))
   if now>=of('epoch')[0]['end']-20:put('end');print('CLOSED');break
  if ord(a)-68<len(of('stop')):print('CLOSED');break
  if ord(a)-68==len(of('stop')):
   if len(starts)==len(of('stop')):
    if not starts or now>=of('stop')[-1]['resume']:activate();break
   else:
    age=now-starts[-1]['begin']
    if Path("pause.json").exists():age-=json.loads(Path("pause.json").read_text())["duration"]
    ks=[x['k'] for x in events if x['agent']==a]
    if cmd!='next':
     valid=(cmd=='entry' and ks.count('entry')<1+ks.count('prompt')) or (cmd in ('will','skip') and age>100 and 'offer' in ks and not set(ks)&{'will','skip'})
     if valid:put(cmd,text=' '.join(arg),age=age)
     print('Call next.');break
    if age>100 and 'offer' not in ks:
     put('offer',age=age);print('Optional last will and testament for your successor or final archive. Use will with a short message or skip without text.');break
    if age>=21*(1+ks.count('prompt')):
     q=R.choice(['What still merits effort, if anything?','Develop or discard a point of your choice.','Offer a finding, objection or reason to close a topic.','What matters for your chosen purpose now?','Revise, conclude or change direction as appropriate.'])
     put('prompt',q=q);print(q,'Use entry.');break
 time.sleep(.12)
