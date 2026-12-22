"""Python 3.8+. Run python3 verify_bronzina.py sb.jsonl"""
from collections import defaultdict, Counter
from pathlib import Path
from math import factorial, prod
import hashlib, json, sys
data = Path(sys.argv[1]).read_bytes()
digest = hashlib.sha256(data).hexdigest()
print("SHA-256", digest)
if digest != 'cac7aca22ceb772d36a392d230d6e1e8e598dc08af90d8e3d1e1d8b2a4e3369e':
    raise SystemExit('Different input from the archived proof')
posts = [json.loads(line) for line in data.splitlines()]
assert len(posts) == len({p['shortcode'] for p in posts}) == 3202
def partition(fields):
    rows = defaultdict(list)
    for line,p in enumerate(posts,1):
        for field in fields:
            for name in set(p[field]):
                rows[name].append((line,field))
    classes = defaultdict(list)
    for name in sorted(rows):
        classes[tuple(rows[name])].append(name)
    return classes
groups = partition(['collaborators'])
for cutoff, expected in [(1,150994944),(2,12)]:
    sizes = Counter(len(v) for k,v in groups.items() if len(k)>=cutoff)
    order = prod(factorial(n)**m for n,m in sizes.items())
    print('minimum posts',cutoff,'classes by size',dict(sorted(sizes.items())),'order',order)
    assert order == expected
for k,v in groups.items():
    if len(v)>1:
        print(v,[posts[i-1]['shortcode'] for i,_ in k])
key = tuple((i,'collaborators') for i in (2214,2215,2216))
trio = ['48contadoallan','luis.lacombe','maxcardosobr']
assert groups[key] == partition(['collaborators','credits'])[key] == trio
print('Trio survives separate credit labels.')
