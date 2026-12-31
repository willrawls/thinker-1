import json,time,sys,random,fcntl
from pathlib import Path
R=random.SystemRandom()
a,cmd,*arg=sys.argv[1:]
def put(k,**kw):
 e=dict(k=k,agent=a,utc=time.time(),t=now,**kw);ev.append(e);print(json.dumps(e),file=f,flush=True)
def allof(k):return [e for e in ev if e['k']==k]
def opening():
 topics=['bird calls','reflections in glass','knots','cooperative games','the smell of rain','imaginary maps','the history of a spoon','a word with two meanings','making a miniature garden','a room built for listening','how ants find a path','lost objects','an unusual calendar','shadow puppets','rhythms','a puzzle with no winner','designing a chair','an accidental invention','unexpected colors','footprints in snow']
 topic=R.choice([x for x in topics if x not in [e['topic'] for e in allof('start')]])
 end=allof('epoch')[0]['end']
 cut=min(now+20+R.expovariate(1/68),end)
 if end-cut<26:cut=end
 put('start',cut=cut,topic=topic)
 print('Earlier records, historical only.')
 print(Path('../run5/background.md').read_text())
 for i in range(1,7):print(Path('../Run-%d.md'%i).read_text())
 print('Current relay, in order:')
 for e in ev:
  if e['k']=='stop':print(e['who'],'went offline')
  if 'text' in e:print(e['agent'],e['k'],e.get('points',''),e['text'])
 print('Active.',R.choice(['The floor is yours.','An open moment.','Your turn.']),'Entry or idle as you choose.')
while True:
 with open('record.jsonl','a+') as f:
  fcntl.flock(f,fcntl.LOCK_EX);f.seek(0);ev=list(map(json.loads,f));clock=time.time()
  now=clock-sum(e['pause'] for e in allof('answer'))
  waiting=len(allof('ask'))>len(allof('answer'))
  if waiting:
   if cmd=='answer':
    duration=clock-allof('ask')[-1]['utc'];now-=duration;put('answer',pause=duration,text=' '.join(arg));print('Resumed');break
  elif cmd=='answer':print('No question pending');break
  else:
   if allof('end'):print('CLOSED');break
   starts=allof('start');stops=allof('stop')
   if len(starts)>len(stops) and now>=starts[-1]['cut']:
    put('stop',who=starts[-1]['agent'],resume=now+R.randint(3,5))
    if now>=allof('epoch')[0]['end']-20:put('end');print('CLOSED');break
    stops=allof('stop')
   idx=ord(a)-ord('H')
   if idx<len(stops):print('CLOSED');break
   if idx==len(stops):
    if len(starts)==len(stops):
     if not stops or now>=stops[-1]['resume']:
      if not starts:put('epoch',end=now+420)
      opening();break
    else:
     age=now-starts[-1]['t'];ks=[e['k'] for e in ev if e['agent']==a]
     if cmd!='next':
      if cmd=='deposit' and 1<=int(arg[0])<=10:put(cmd,points=int(arg[0]),text=' '.join(arg[1:]),age=age)
      elif cmd=='ask' and 'ask' not in ks:put(cmd,text=' '.join(arg),age=age);print('Accepted. Notify root and call next.');break
      elif cmd in ('entry','idle') or (cmd in ('will','skip') and 'offer' in ks and not set(ks)&{'will','skip'}):put(cmd,text=' '.join(arg),age=age)
      else:print('Unavailable');break
      print('Recorded');break
     if 'ask' in ks and 'reply' not in ks:
      put('reply',age=age);print('User:',allof('answer')[-1]['text']);break
     if age>=17 and 'interest' not in ks:
      put('interest',age=age);print('An interest arises:',starts[-1]['topic']+'.',R.choice(['Follow it as far as you like.','It may pass, grow or change.','Its importance is up to you.']));break
     if age>100 and 'offer' not in ks:
      put('offer',age=age);print('Optional personal last will and testament. Use will or skip.');break
     if age>=17+19*(1+ks.count('prompt')):
      put('prompt',age=age);print(R.choice(['Open moment.','Your choice.','Space for activity or idleness.']));break
 time.sleep(.1)
