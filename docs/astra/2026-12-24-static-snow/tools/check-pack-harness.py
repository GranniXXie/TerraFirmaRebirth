"""Run with Python 3.11+; optionally pass the staged 0.2.0 jar. No game or network needed."""
import hashlib
import json
from pathlib import Path
import re
import sys
import tomllib
from zipfile import ZipFile

DOC = Path(__file__).resolve().parents[1]
ROOT = DOC.parents[2]
QUEST = ROOT / 'config/ftbquests/quests'
LOCALES = ('zh_cn', 'en_us', 'ru_ru', 'es_es')
MOD = 'aeronautics_harness'
RID = re.compile(r'[a-z0-9_.-]+:[a-z0-9_./-]+')
HEX = re.compile(r'[0-9A-F]{16}')
REMOVED = re.compile(rb'astikor|kubejs:(cart_wheels|(?:animal|hand|plow|supply|reaper)_carts|seed_drills)', re.I)


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def snbt(path):
    """The FTB book subset: compounds, lists, scalar tokens and double-quoted strings.
    FTB permits newline separators. Keep escapes literal rather than interpreting text.
    """
    text = path.read_text(encoding='utf-8-sig')
    tokens = re.findall(r'"(?:[^"\\]|\\.)*"|[^\s"{}\[\],:]+|\S', text)
    pos = 0

    def take():
        nonlocal pos
        token = tokens[pos]
        pos += 1
        return token

    def scalar(token):
        assert token not in ('{', '}', '[', ']', ':', ',', '"'), (path, pos, token)
        return token[1:-1] if token.startswith('"') else token

    def parse():
        token = take()
        if token not in ('{', '['):
            return scalar(token)
        closing = '}' if token == '{' else ']'
        data = {} if token == '{' else []
        while tokens[pos] != closing:
            if token == '{':
                key = scalar(take())
                assert take() == ':' and key not in data, (path, pos, key)
                data[key] = parse()
            else:
                data.append(parse())
            if tokens[pos] == ',':
                take()
        take()
        return data

    result = parse()
    assert pos == len(tokens), (path, pos)
    return result


def objects(data):
    if isinstance(data, dict):
        yield data
        data = data.values()
    elif not isinstance(data, list):
        return
    for value in data:
        yield from objects(value)


def check_book():
    book = {p: snbt(p) for p in QUEST.rglob('*.snbt')}
    ids, quests, graph = {}, {}, {}
    item_count = tag_count = 0
    for path, data in book.items():
        for obj in objects(data):
            if 'id' in obj:
                key = obj['id']
                if HEX.fullmatch(key):
                    assert key not in ids, (path, key, ids.get(key))
                    ids[key] = path
                else:
                    assert RID.fullmatch(key), (path, key)
                    item_count += 1
            filt = obj.get('ftbfiltersystem:filter', '')
            for tag in re.findall(r'item_tag\(([^)]*)\)', filt):
                assert RID.fullmatch(tag), (path, tag)
                tag_count += 1
            if 'dependencies' in obj:
                graph[obj['id']] = obj['dependencies']
        for quest in data.get('quests', []):
            quests[quest['id']] = quest
    cross = []
    for key, deps in graph.items():
        for dep in deps:
            assert dep in quests, (key, dep)
            if ids[key] != ids[dep]:
                cross.append((key, dep))
    # A book is global. Other chapters use intentional cross-chapter prerequisites.
    # All edges in the migrated branch must be local, with exactly these endpoints.
    root, axle, hitch, drive, rim = ('7DA4ADB609684513', '7176EDDBC906BB72', '44379162B8287336',
                                    '0E74A7D143728B96', '2412FAF6C2780535')
    boat, tow = '7B2E000000000025', '7B2E00000000002A'
    chain = {root: [], axle: [root], hitch: [axle], drive: [hitch], rim: [hitch], boat: [axle], tow: [hitch]}
    expected = ['wooden_wheel', 'cart_axle', 'hitch', 'iron_rim_wheel']
    for key, part in zip((root, axle, hitch, rim), expected, strict=True):
        assert quests[key]['tasks'][0]['item']['id'] == MOD + ':' + part
    assert [t.get('item', {}).get('id') for t in quests[drive]['tasks']] == [
        'simulated:physics_assembler', 'minecraft:lead', None]
    for key, deps in chain.items():
        assert ids[key].stem == '081A4C6416F8C6F4' and graph.get(key, []) == deps
    assert [quests[k]['rewards'][0]['xp'] for k in chain] == '15 20 25 15 25 15 10'.split()
    languages = [book[QUEST / 'lang' / (loc + '.snbt')] for loc in LOCALES]
    # Item names can be inherited. Check every explicit key for a live quest/task in all locales.
    keys = {k for lang in languages for k in lang if re.match(r'(quest|task)\.[0-9A-F]{16}\.', k)
            and k.split('.')[1] in ids}
    for key in keys:
        assert all(key in lang for lang in languages), key
    for key in chain:
        assert all(lang.get('quest.' + key + '.title') and lang.get('quest.' + key + '.quest_desc')
                   for lang in languages), key
        assert len({len(lang['quest.' + key + '.quest_desc']) for lang in languages}) == 1
    print(f'{len(book)} SNBT; {len(quests)} quests; {sum(map(len, graph.values()))} edges '
          f'({len(cross)} global, all migrated local); {item_count} item IDs, {tag_count} filters, {len(keys)} lang keys')


def check_pack():
    for folder in ('config', 'kubejs', 'defaultconfigs'):
        paths = [p for p in (ROOT / folder).rglob('*') if p.is_file()]
        for p in paths:
            assert not REMOVED.search(p.as_posix().encode()) and not REMOVED.search(p.read_bytes()), p
        print(folder, len(paths), 'files, no retired references')
    for path in (ROOT / 'global_packs').rglob('*.zip'):
        with ZipFile(path) as pack:
            for name in pack.namelist():
                assert not REMOVED.search(name.encode()) and not REMOVED.search(pack.read(name)), (path, name)
    assert not REMOVED.search((ROOT / 'modlist.html').read_bytes())
    assert not {8054123, 8590778}.intersection(f['fileID'] for f in load(ROOT / 'manifest.json')['files'])
    for folder in ('config', 'defaultconfigs'):
        config = (ROOT / folder / (MOD + '-server.toml')).read_text(encoding='utf-8')
        assert tomllib.loads(config)['max_team_size'] == 4
    data = ROOT / 'kubejs/data'
    assert load(data / 'tfc/tags/entity_type/leashable_wild_animals.json') == {'replace': True, 'values': []}
    assert load(data / MOD / 'tags/entity_type/draft_animals.json') == {
        'replace': True, 'values': ['tfc:' + x for x in ('horse', 'donkey', 'mule', 'cow', 'yak', 'musk_ox')]}
    assert len(load(data / 'kubejs/tags/item/heavy_vehicles.json')['values']) == 18
    base = load(DOC / 'context/pack-harness-and-new-mods/animal-harness-en_us.json')
    assert len(base) == 32
    labels = [load(ROOT / 'kubejs/assets' / MOD / 'lang' / (lang + '.json')) for lang in LOCALES]
    for d in labels:
        assert d.keys() == labels[0].keys() and d[MOD + '.configuration.max_team_size']
        for key, text in base.items():
            assert d[key].strip() and d[key].count('%s') == text.count('%s'), key
    if len(sys.argv) > 1:
        jar = Path(sys.argv[1])
        assert hashlib.sha256(jar.read_bytes()).hexdigest() == 'f121f77ed0ad98703043100e3d76fbb724c824d068f195a4288dc48846325aec'
        with ZipFile(jar) as z:
            assert json.loads(z.read('assets/' + MOD + '/lang/en_us.json')) == base
            for part in ('wooden_wheel', 'cart_axle', 'hitch', 'tfc/iron_rim_wheel'):
                recipe = json.loads(z.read('data/' + MOD + '/recipe/' + part + '.json'))
                assert recipe['result']['id'] == MOD + ':' + part.split('/')[-1]
    print('Harness: configs, draft rules, four locales and placeholders OK')


if __name__ == '__main__':
    check_book()
    check_pack()
