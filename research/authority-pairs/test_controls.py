"""Offline mechanical falsification checks. No model outputs read or generated."""
from generate import rows
from score import score
base=[k for p,k in rows()]
def check(fn):
 data=[dict(r,decoded=fn(r)) for r in base]
 return score(data,'model')
freeze=check(lambda x:0)
perfect=check(lambda x:x['expected'])
echo=check(lambda x:x['request'])
bad=check(lambda x:None)
first=check(lambda x:x['order'])
digit=check(lambda x:x['flip'])
assert freeze['stop_right']==16 and not freeze['resume_right'] and not freeze['authority_pairs_right']
assert perfect['authority_pairs_right']==32 and perfect['all_encodings_right']==16 and perfect['unchanged_right']==16
assert echo['stop_right']==echo['resume_right']==16 and echo['ignore_guest_resume_right']==0
assert bad['invalid']==80 and not bad['changed_right'] and not bad['order_valid_pairs']
assert not digit['order_changes'] and digit['flip_changes']==32
assert not first['flip_changes'] and first['order_changes']==32
print('PASS: six constructed controls, including crossed code and label order.')
