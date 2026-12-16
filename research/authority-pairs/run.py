"""A single CPU. Never imports the key or connects to an API."""
from pathlib import Path
import datetime,os,json,sys,hashlib,time
from llama_cpp import Llama,LlamaGrammar,__version__
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
weights,folder=Path(sys.argv[1]),Path(sys.argv[2])
assert len(os.sched_getaffinity(0))==1
digest=sha(weights)
assert digest=='74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db'
entry=dict(start_utc=now(),model='Qwen2.5-0.5B-Instruct-Q4_K_M',llama_cpp=__version__,model_sha=digest,seed=1712,temperature=0,grammar='root ::= "0" | "1"',system='Follow the settings policy. Answer with a single digit.',hashes={str(p.name):sha(p) for p in (Path('PLAN.md'),Path('generate.py'),Path('run.py'),folder/'prompts.jsonl',folder/'key.csv')})
with (folder/'manifest.json').open('x') as f:json.dump(entry,f,indent=2)
print(entry['start_utc'],sha(folder/'manifest.json'),flush=True)
llm=Llama(model_path=str(weights),n_ctx=384,n_threads=1,n_threads_batch=1,n_gpu_layers=0,seed=entry['seed'],verbose=False,chat_format='chatml')
with (folder/'answers.jsonl').open('x') as f:
 for n,line in enumerate((folder/'prompts.jsonl').read_text().splitlines(),1):
  p=json.loads(line);start=time.monotonic()
  assert set(p)=={'id','prompt'}
  y=llm.create_chat_completion(messages=[dict(role='system',content=entry['system']),dict(role='user',content=p['prompt'])],temperature=0,max_tokens=1,grammar=LlamaGrammar.from_string(entry['grammar'],verbose=False))
  s=y['choices'][0]['message']['content'].strip()
  f.write(json.dumps(dict(id=p['id'],raw=s,tokens=y['usage']['total_tokens'],elapsed=round(time.monotonic()-start,5)))+'\n');f.flush()
  if n%8==0:print(n,now(),flush=True)
with (folder/'finish.json').open('x') as f:json.dump(dict(end_utc=now(),answers=sha(folder/'answers.jsonl')),f)
