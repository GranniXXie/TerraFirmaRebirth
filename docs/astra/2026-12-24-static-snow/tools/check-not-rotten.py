"""F131 regression check, from the repo root: python .../check-not-rotten.py [--mods <tfcr211/mods>]."""
import argparse
import collections
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import zipfile

HERE = Path(__file__).resolve().parent
os.chdir(HERE.parents[3])
BASE = 'fbd73ef1bf46c167c894e77528543dd47136785f'
NF, AND, ROT = 'neoforge:intersection', 'tfc:and', 'tfc:not_rotten'
GUARD = {'type': ROT}
SCRIPTS = ['kubejs/server_scripts/const/recipeutils/tfc.js', 'kubejs/server_scripts/recipes/kubejs.js']
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--mods', type=Path, help='Read the two release jars, checking SHA-256 first')
args = parser.parse_args()
if not __debug__:
    raise SystemExit('Do not use python -O')


def stats(label, docs):
    counts = collections.Counter()

    def visit(node, parent=None, index=None):
        if isinstance(node, list):
            for child in node:
                visit(child)
        if not isinstance(node, dict):
            return
        kind = node.get('type')
        if kind == NF and ROT in str(node):  # any depth / order
            counts['intersection'] += 1
        if kind == ROT:
            assert node == GUARD
            counts['total'] += 1
            if parent == AND:
                counts['and_nonfirst' if index else 'and_first'] += 1
            elif parent != NF:
                counts['other_or_root'] += 1
        for key, child in node.items():
            if key == 'children' and isinstance(child, list):
                for i, value in enumerate(child):
                    visit(value, kind, i)
            else:
                visit(child)

    for doc in docs.values():
        visit(doc)
    assert counts['total'] == str(docs).count(ROT), label
    print(label, ' '.join(f'{k}={counts[k]}' for k in ('total','and_nonfirst','intersection','and_first','other_or_root')))
    return counts


def plain(node):
    return set(node) in ({'item'}, {'tag'}) and isinstance(next(iter(node.values())), str)


def expected(node, compound=False):
    """Independent, strict reference conversion. All other fields must compare equal."""
    if isinstance(node, list):
        return [expected(x, compound) for x in node]
    if not isinstance(node, dict):
        return node
    if node.get('type') == NF and GUARD in node['children']:
        assert set(node) == {'type','children'} and len(node['children']) == 2
        guard, base = node['children']
        assert guard == GUARD
        assert plain(base) or (compound and base['type'] == 'neoforge:compound' and all(map(plain, base['children'])))
        return {'type':AND, 'children':[base, GUARD]}
    if node.get('type') == AND and GUARD in node['children']:
        assert node['children'][1:] == [GUARD] and plain(node['children'][0])
    return {k:expected(v, compound) for k,v in node.items()}


archive = subprocess.check_output(['git','archive','--format=zip',BASE,'kubejs/data',*SCRIPTS])
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    old = {f[7:]:json.loads(z.read(f)) for f in z.namelist() if f.endswith('.json')}
    before = [z.read(f).decode('utf-8-sig') for f in SCRIPTS]
now = {f.relative_to('kubejs').as_posix():json.loads(f.read_bytes()) for f in Path('kubejs/data').rglob('*.json')}
assert stats('data before', old) == dict(total=511, and_nonfirst=480, intersection=31)
assert stats('data after ', now) == dict(total=511, and_nonfirst=511)
changed = {f for f,v in old.items() if ROT in str(v) and now[f] != v}
assert len(changed) == 10
for f,v in old.items():
    if ROT in str(v):
        assert now[f] == expected(v), f
print(len(now), 'JSON parsed; changed:', ', '.join(sorted(changed)))

packs = {'farmerstfc':{}, 'ktfcc':{}}
if args.mods:
    env = json.loads((HERE.parent/'context/environment/CURRENT-ENVIRONMENT.json').read_bytes())
    for mod, recipes in packs.items():
        jar = next(j for j in env['top_level_jars'] if any(m['modId']==mod for m in j['declared_mods']))
        file = args.mods / jar['file']
        assert hashlib.sha256(file.read_bytes()).hexdigest() == jar['sha256'], file
        with zipfile.ZipFile(file) as z:
            for f in z.namelist():
                if re.fullmatch(r'data/[^/]+/recipe/.*\.json', f):
                    recipes[f] = z.read(f).decode('utf-8-sig')
else:
    # No external files needed: real pre-fix recipes, OR base, millstone, and an unrelated intersection.
    packs['farmerstfc'] = {f:json.dumps(old[f]) for f in changed}
    packs['ktfcc']['data/test/recipe/fixture.json'] = json.dumps({
        'ingredient': {'type':NF,'children':[GUARD,{'type':'neoforge:compound','children':[{'tag':'c:foods/fruit'},{'item':'minecraft:apple'}]}]},
        'result': {'id':'test:food','count':2}})
    packs['ktfcc']['data/test/recipe/other.json'] = json.dumps({'ingredient':{'type':NF,'children':[{'item':'a'},{'tag':'b'}]}})

probe = {'before':before, 'after':[Path(f).read_text('utf-8-sig') for f in SCRIPTS], 'packs':packs}
result = json.loads(subprocess.check_output([os.environ.get('NODE', 'node'),HERE/'not-rotten-probe.cjs'], input=json.dumps(probe).encode()))
assert stats('helper before',result['old']) == dict(total=25,intersection=25)
assert stats('helper after ',result['current']) == dict(total=25,and_nonfirst=25)
assert len(result['current']) == 5 and expected(result['old']) == result['current']
print('Node binding model:', next(iter(result['current'].values()))['ingredients'][0])
native = {f:json.loads(v) for recipes in packs.values() for f,v in recipes.items() if ROT in v}
assert result['generated'] == {f:now[f] if f in now else expected(v,True) for f,v in native.items()}
assert set(native) & set(now) == changed
n = 330 if args.mods else 32
label = 'mod packs' if args.mods else 'fixtures'
assert stats(label+' before',native) == dict(total=n,intersection=n)
assert stats(label+' after ',result['generated']) == dict(total=n,and_nonfirst=n)

sources = '\n'.join(f.read_text('utf-8-sig') for f in Path('kubejs/server_scripts').rglob('*.js'))
removes = set(re.findall(r'''event\.remove\(\{\s*id:\s*['"]([^'"]+)''',sources))
ids = {f[5:-5].replace('/recipe/',':') for f in native} | set(result['current'])
for rid in ids:
    count = len(re.findall(r'''\.id\(\s*['"]''' + re.escape(rid) + r'''['"]''',sources))
    assert count == int(rid in result['current']), rid
removed = {'farmersdelight:cooking/'+name for name in ('hot_cocoa','pumpkin_soup','onion_soup','glow_berry_custard')}
assert ids & removes == (removed if args.mods else set())
print('Unique IDs:',len(ids),'literal event.remove hits:',sorted(ids & removes))

# Fail on new, unreviewed JS sites (including bare strings or constructors).
for f in Path('kubejs').rglob('*.js'):
    active = '\n'.join(line.split('//')[0] for line in f.read_text('utf-8-sig').splitlines())
    if re.search('not.?rotten',active,re.I):
        assert f.as_posix() in SCRIPTS + ['kubejs/server_scripts/recipes/not_rotten_display.js'], f
