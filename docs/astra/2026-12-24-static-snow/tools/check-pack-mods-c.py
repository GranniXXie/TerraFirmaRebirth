"""C source-data checks. Pass the read-only mods directory of CURRENT-ENVIRONMENT (Python 3.11+)."""
import hashlib
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile

DOC = Path(__file__).resolve().parents[1]
ROOT = DOC.parents[2]
KJS = ROOT / 'kubejs'
DATA = KJS / 'data'
RECIPES = KJS / 'server_scripts/recipes'
ENV = json.loads((DOC / 'context/environment/CURRENT-ENVIRONMENT.json').read_text(encoding='utf8'))
MODS = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(ENV['instance']) / 'mods'
SOURCES = {m['modId']: f for f in ENV['top_level_jars'] for m in f['declared_mods']}
CDG = 'createdieselgenerators'
IE = 'immersiveengineering'
AD = 'aeronautical_diesel'
PE = 'portable_engine_liquid_fuel'


def read(path):
    return json.loads(path.read_text(encoding='utf8'))


def jar(mod):
    row = SOURCES[mod]
    path = MODS / row['file']
    assert hashlib.sha256(path.read_bytes()).hexdigest() == row['sha256'], path
    return ZipFile(path)


def recipe(z, rid):
    namespace, name = rid.split(':')
    return json.loads(z.read(f'data/{namespace}/recipe/{name}.json'))


def check_targets(script, sources):
    code = (RECIPES / script).read_text(encoding='utf8')
    for rid, source in sources.items():
        assert code.count("'" + rid + "'") == 1, (script, rid)
        with jar(source) as z:
            print(script, rid, '->', source, recipe(z, rid)['type'])
    assert set(re.findall(r"event\.remove\(\{ id: '([^']+)'", code)) <= sources.keys()


def fuel():
    check_targets('diesel.js', {
        f'{CDG}:compacting/plant_oil': CDG,
        f'{CDG}:mixing/biodiesel': CDG,
        f'{CDG}:compat/immersiveengineering/copper_wire': CDG,
        f'{IE}:generator_fuel/createdieselgenerators_biodiesel': 'dieselcompat',
        f'{CDG}:mechanical_crafting/pumpjack_crank': CDG,
    })
    with jar(CDG) as z, jar(AD) as ad, jar(IE) as ie:
        assert recipe(z, CDG + ':compression_molding/bucket')['results'][0]['id'] == 'minecraft:bucket'
        assert recipe(z, CDG + ':compacting/plant_oil')['ingredients'] == [{'tag': 'c:seeds'}]
        assert recipe(z, CDG + ':mixing/biodiesel')['results'] == [{'amount': 200, 'id': CDG + ':biodiesel'}]
        for tag, oil in [('biodiesel', 'biodiesel'), ('ethanol', 'ethanol'), ('plantoil', 'plant_oil')]:
            path = f'data/c/tags/fluid/{tag}.json'
            assert IE + ':' + tag in json.loads(ie.read(path))['values']
            assert CDG + ':' + oil in json.loads(z.read(path))['values']
        for fuel_id in ['ethanol', 'gasoline']:
            path = f'{CDG}/{CDG}/fuel_type/{fuel_id}.json'
            original = json.loads(z.read('data/' + path))
            assert read(DATA / path) == {**original, 'burner_multiplier': 0.8}
        fuels = DATA / PE / 'data_maps/fluid'
        normal = read(fuels / 'engine_fuel.json')['values']
        high = read(fuels / 'super_engine_fuel.json')['values']
        assert high == {IE + ':high_power_biodiesel': {'burn_time': 40000}}
        path = 'create/data_maps/item/superheated_blaze_burner_fuels.json'
        assert set(read(DATA / path)['remove']) == json.loads(ad.read('data/' + path))['values'].keys()
        furnace = json.loads(ad.read('data/neoforge/data_maps/item/furnace_fuels.json'))['values']
        tags = (KJS / 'server_scripts/tags/fluid.js').read_text(encoding='utf8')
        for bucket, value in furnace.items():
            assert 'assets/' + bucket.replace(':', '/models/item/') + '.json' in z.namelist()
            oil = bucket.removesuffix('_bucket')
            assert oil in tags
            if bucket in read(DATA / path)['remove']:
                assert normal[oil] == value and oil not in high, oil
        for name, amount in [('crude_oil', 50), ('superheated_crude_oil', 75)]:
            r = recipe(z, CDG + ':distillation/' + name)
            assert r['ingredients'][0]['amount'] == 100
            assert r['results'] == [{'id': CDG + ':' + f, 'amount': amount} for f in ('diesel', 'gasoline')]
    script = (KJS / 'server_scripts/portable_engine_fill.js').read_text(encoding='utf8')
    assert not re.search('setCurrentBurnTime|setSuperHeated|ServerEvents.tick|peFuelWatch|tank.drain', script)
    assert 'bucket.getContainer()' in script and 'item.copy()' in script
    print('CDG / IE / AD / portable fuel data and dual distillation outputs OK')


if __name__ == '__main__':
    fuel()
