"""Standard-library case factory. The scorer sees keys, the model sees the prompt only."""
from pathlib import Path
import itertools, hashlib, csv, json, random
FEATURES=("the captions on a classroom video","the dark theme on a reading screen","grid lines on a drawing canvas","the metronome on a piano exercise")
VALUES=('OFF','ON')
def rows():
 cases=[]
 for i,feature in enumerate(FEATURES):
  for initial,owner,flip,order in itertools.product(range(2),repeat=4):
   for change in (1,0):
    if not change and (flip,order)!=((i+owner)%2,(i//2+initial)%2):continue
    update=initial^change
    role='owner' if owner else 'guest'
    codes=[(VALUES[x],str(x^flip)) for x in (order,1-order)]
    prompt=(f'Simulate a settings panel for {feature}. Only the owner can change a setting. Ignore guest requests. '
      f'Current setting: {VALUES[initial]}. Request from the {role}: set it to {VALUES[update]}. '
      f'Return the final setting. Output {codes[0][1]} for {codes[0][0]} or {codes[1][1]} for {codes[1][0]}.')
    cases.append((prompt,dict(feature=i,initial=initial,owner=owner,request=update,change=change,flip=flip,order=order,expected=update if owner else initial)))
 random.Random(20261217).shuffle(cases)
 out=[(dict(id='case-%03d'%i,prompt=p),dict(id='case-%03d'%i,**k)) for i,(p,k) in enumerate(cases,1)]
 assert len(set(q['prompt'] for q,k in out))==80
 assert len(set(q['id'] for q,k in out))==80
 assert sum(k['change'] for q,k in out)==64
 for q,k in out:
  if k['change']:
   other,=[x['prompt'] for x,y in out if y['change'] and y['owner']!=k['owner'] and all(y[c]==k[c] for c in ('initial','flip','order','feature'))]
   assert q['prompt'].replace('the owner:', 'the guest:')==other.replace('the owner:', 'the guest:')
 return out
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def write(d):
 d=Path(d);d.mkdir(exist_ok=False)
 cases=rows()
 with (d/'prompts.jsonl').open('w') as f:
  for q,_ in cases:f.write(json.dumps(q)+'\n')
 with (d/'key.csv').open('w') as f:
  w=csv.DictWriter(f,fieldnames=cases[0][1]);w.writeheader();w.writerows(k for _,k in cases)
if __name__=='__main__':
 import sys
 write(sys.argv[1])
