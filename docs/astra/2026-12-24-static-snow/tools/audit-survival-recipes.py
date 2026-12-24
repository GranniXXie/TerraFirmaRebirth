#!/usr/bin/env python3
"""TFCR 1.21.1 potential survival reachability (Python >=3.11, Node >=18).

Run on a TRUSTED checkout: Node evaluates this repo's declarative recipe and tag
callbacks against recorders, not Minecraft. No Java, network, jar code or actual
KubeJS registry is run. JVM-only callbacks and implicit game mechanics need review.
Use --help, --self-test, --explain ID, --blocked REGEX. See the accompanying report
for the intentionally small vanilla supplement and confidence boundaries.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import runpy
import shutil
import subprocess
import tomllib
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from pathlib import Path
from zipfile import ZipFile

DOC = Path(__file__).resolve().parents[1]
ROOT = DOC.parents[2]
KJS = ROOT / 'kubejs'
MODS = Path('E:/TFCR2 1.1/.minecraft/versions/tfcr211/mods')
LOGS = Path('E:/TFCR2 1.1/KIMI/sandbox1/logs')
SUMMARY = DOC / 'context/survival-recipe-audit-summary.json'
REPAIR = 'recipes/pack_survival_repair.js'
RID = r'[a-z0-9_.-]+:[a-z0-9_./-]+'
RETIRED = {'tfcastikorcarts', 'astikorcartsredux'}
HARNESS = 'aeronautics_harness'
COLORS = ('white orange magenta light_blue yellow lime pink gray light_gray cyan '
          'purple blue brown green red black').split()


def many(v):
    return v if isinstance(v, list) else [] if v is None else [v]


def rl(s, default='minecraft'):
    return s if ':' in s else default + ':' + s


def text(path):
    return path.read_text(encoding='utf-8-sig', errors='replace') if path.is_file() else ''


def log_info(logs):
    latest = text(logs / 'latest.log')
    server = text(logs / 'kubejs/server.log')
    mods = set(re.findall(r'(?m)^\t+[^\n]+\(([a-z0-9_.-]+)\)\s*$', latest))
    # The server-pack sort includes overlays not visible in the top-level data/ root.
    lines = [l for l in text(logs / 'debug.log').splitlines()
             if 'Final sorting result:' in l and 'create:dynamic_data' in l]
    order = re.findall(r'mod/([a-z0-9_:.\-]+)', lines[-1]) if lines else []
    counts = {}
    for name, pattern, s in [
        ('discovered skipped', r'Found ([\d,]+) recipes \(skipped ([\d,]+)\)', server),
        ('added removed modified failed', r'Added (\d+) recipes, removed (\d+) recipes, modified (\d+) recipes, with (\d+) failed', server),
        ('item_tags item_adds item_removes', r'\[minecraft:item\] Found (\d+) tags, added (\d+) objects, removed (\d+)', server),
        ('manager', r'RecipeManager/\]: Loaded (\d+) recipes', latest),
        ('hidden_handles', r'simulated handles=(\d+)', server),
    ]:
        hits = list(re.finditer(pattern, s))
        if hits:
            counts.update(zip(name.split(), (int(n.replace(',', '')) for n in hits[-1].groups())))
    counts.update(mod_ids=len(mods), sorted_mod_packs=len(order), harness=HARNESS in mods,
                  parse_errors=latest.count('Error parsing recipe'), tag_errors=latest.count("Couldn't load tag"),
                  kube_fallbacks=server.count('Falling back to vanilla'),
                  repair_logged=REPAIR in server)
    return mods, order, counts


# Record the values passed by this pack, including loops, arrays, aliases and regexes.
# Only trusted checkout code goes into the VM. This isn't an isolation boundary.
RECORDER = r"""
const calls = [], known = new Set(itemIds)
function emit(op, ...args) { calls.push({src: file, op, args}) }
const list = v => Array.isArray(v) ? v : [v]
const clean = v => typeof v === 'string' ? v.replace(/^\d+x\s+/, '') : v
const jsonValue = v => Object.defineProperty(v, 'toJson', {value: () => v, configurable: true})
const stack = v => typeof v === 'string' ? {id: clean(v)} : v
const ing = v => Array.isArray(v) ? v.map(ing) : typeof v !== 'string' ? v :
    clean(v).startsWith('#') ? {tag:clean(v).slice(1)} : {item:clean(v)}
const Item = {of:v=>jsonValue(stack(v))}, CreateItem = Item, Text = {of:v=>v}
const Ingredient = {of:v=>jsonValue(ing(v))}
const fluid = (v, amount=1000) => jsonValue(typeof v === 'string' ? {id:v,amount} : v)
const Fluid = {of:fluid, water:a=>fluid('minecraft:water',a), lava:a=>fluid('minecraft:lava',a)}
const TFC = {ingredient:{and:(...children)=>({type:'tfc:and',children:children.map(ing)}),
                         notRotten:()=>({type:'tfc:not_rotten'})}}
const Registry = {of:()=>({contains:v=>known.has(v)})}
function add(data) {
    let entry = {data}
    emit('add',entry)
    let chain = {
        entry,
        id(id){entry.id=id;return this},
        transitionalItem(v){data.transitional_item=stack(v);return this},
        resultFluid(v){data.result_fluid=v;return this},
        resultItem(v){data.result_item=stack(v);return this},
    }
    for(let name of ['tier','applyBonus','superheated','heated','damageIngredient','keepHeldItem',
                     'xp','cookingTime','placement','biomeWhitelist','loops'])
        chain[name]=function(v=true){data[name]=v;return this}
    return chain
}
function make(ns,k) {
    const type=ns+':'+k
    return (a,b,c,d,e)=>{
        if(k==='shaped'||k==='advanced_shaped_crafting'||k==='mechanical_crafting')
            return add({type,key:c,pattern:b,result:stack(a)})
        if(k==='shapeless')return add({type,ingredients:list(b),result:stack(a)})
        if(k==='sequenced_assembly')return add({type,results:list(a),ingredient:b,loops:e,
            sequence:c.map(s=>{s.entry.step=true;return s.entry.data}),transitional_item:stack(d)})
        if(ns==='create')return add({type,results:list(a),ingredients:list(b)})
        if(k==='heating')return add({type,ingredient:a})
        if(['anvil','quern','smoking'].includes(k))return add({type,ingredient:b,result:stack(a)})
        if(k==='vein')return add({type})
        if(k==='drilling')return add({type,output:a,drill:{tag:'createoreexcavation:drills'}})
        throw new Error('unsupported builder '+type)
    }
}
const recipeEvent = {
    recipes:new Proxy({}, {get:(_,ns)=>new Proxy({}, {get:(_,k)=>make(ns,k)})}),
    custom:add, shaped:make('kubejs','shaped'), shapeless:make('kubejs','shapeless'),
    smoking:make('minecraft','smoking'),
    remove:f=>emit('remove',f), replaceInput:(...args)=>emit('in',...args),
    replaceOutput:(...args)=>emit('out',...args),
    forEachRecipe:(f,cb)=>cb({id:id=>emit('rename',f,id)})
}
const noop=()=>{}, RecipeViewerEvents={removeEntries:noop}, BlockEvents={drops:noop}
const ServerEvents = {recipes:cb=>cb(recipeEvent), generateData:noop,
    tags:(reg,cb)=>{if(['item','fluid'].includes(reg))cb({
        add:(...args)=>emit('tag+',reg,...args),remove:(...args)=>emit('tag-',reg,...args)})}}
"""
NODE = r"""
const vm = require('node:vm')
const ctx = vm.createContext({itemIds:bundle.items}, {codeGeneration:{strings:false,wasm:false}})
vm.runInContext(bundle.stubs,ctx)
for(const [name,code] of bundle.sources){
    ctx.file = name
    vm.runInContext(name.startsWith('const/') ? code : '{\n'+code+'\n}',ctx,{timeout:4000,filename:name})
}
process.stdout.write(vm.runInContext(`JSON.stringify(calls, (k,v)=>v instanceof RegExp ? {regex:v.source} : v)`,ctx))
"""


def record_js(items):
    sources = []
    base = KJS / 'server_scripts'
    for path in sorted(base.rglob('*.js'), key=lambda p: p.as_posix()):
        name, code = path.relative_to(base).as_posix(), text(path)
        if (name.startswith('const/') and name != 'const/import.js' or
                re.search(r'''ServerEvents\.(?:recipes\(|tags\(['"](?:item|fluid)['"])''', code)):
            sources.append([name, code])
    payload = json.dumps(dict(items=sorted(items), stubs=RECORDER, sources=sources))
    result = subprocess.run([shutil.which('node') or 'node', '-'],
                            input='const bundle = ' + payload + ';' + NODE, text=True, encoding='utf-8',
                            stdout=subprocess.PIPE, timeout=45, check=True)
    return json.loads(result.stdout)


# The allowed directory has no Minecraft/NeoForge jar. These are *inputs* to the
# merger, not seeds. Higher packs can still disable, replace or remove them.
def vanilla_recipes():
    base = {
        'stonecutter': 'iron_ingot stone', 'note_block': '#minecraft:planks redstone',
        'redstone_torch': 'redstone stick', 'redstone_block': 'redstone',
        'redstone_lamp': 'redstone glowstone', 'glowstone': 'glowstone_dust',
        'hopper': 'iron_ingot chest', 'sticky_piston': 'piston slime_ball',
        'cartography_table': 'paper #minecraft:planks', 'stone_bricks': 'stone',
        'stone_brick_slab': 'stone_bricks', 'chiseled_stone_bricks': 'stone_brick_slab',
        'bamboo_block': 'bamboo', 'quartz_block': 'quartz', 'white_carpet': 'white_wool',
        'honeycomb_block': 'honeycomb', 'shulker_box': 'chest shulker_shell',
        'clay': 'clay_ball', 'brick_slab': 'bricks', 'item_frame': 'stick leather',
        'book': 'paper leather', 'writable_book': 'book ink_sac feather',
        'map': 'paper compass', 'stick': '#minecraft:planks', 'stone_slab': 'stone',
        'iron_nugget': 'iron_ingot', 'gold_nugget': 'gold_ingot',
        'iron_ingot_from_nuggets': 'iron_nugget', 'gold_ingot_from_nuggets': 'gold_nugget',
        'iron_block': 'iron_ingot', 'copper_block': 'copper_ingot', 'gold_block': 'gold_ingot',
        'iron_bars': 'iron_ingot', 'iron_door': 'iron_ingot', 'iron_trapdoor': 'iron_ingot',
        'shears': 'iron_ingot', 'chain': 'iron_nugget iron_ingot', 'ender_eye': 'blaze_powder ender_pearl',
        'ender_chest': 'obsidian ender_eye', 'glass_bottle': 'glass', 'bowl': '#minecraft:planks',
        'blaze_powder': 'blaze_rod', 'fermented_spider_eye': 'spider_eye sugar brown_mushroom',
        'magma_cream': 'slime_ball blaze_powder', 'sugar': 'sugar_cane',
        'cyan_dye': 'blue_dye green_dye', 'lime_dye': 'green_dye white_dye',
        'gray_dye': 'black_dye white_dye', 'light_gray_dye': 'white_dye gray_dye',
        'magenta_dye': 'purple_dye pink_dye', 'light_blue_dye': 'blue_dye white_dye',
        'purple_dye': 'blue_dye red_dye', 'pink_dye': 'red_dye white_dye',
        'orange_dye': 'yellow_dye red_dye', 'white_dye': 'bone_meal', 'black_dye': 'ink_sac',
        'blue_dye': 'lapis_lazuli', 'brown_dye': 'cocoa_beans',
    }
    for item, ingredients in base.items():
        output = item.split('_from_')[0]
        yield rl(item), {'type': 'minecraft:crafting_shaped', 'ingredients': ingredients.split(),
                         'result': {'id': rl(output)}}


def base_tags():
    defaults = {
        'c:barrels/wooden': 'barrel', 'c:barrels': '#c:barrels/wooden',
        'c:ingots/netherite': 'netherite_ingot', 'c:feathers': 'feather',
        'c:bricks': 'brick nether_brick', 'c:slime_balls': 'slime_ball',
        'c:fences/wooden': '#minecraft:wooden_fences', 'c:buckets/empty': 'bucket',
        'c:sands/colorless': 'sand', 'c:sands/red': 'red_sand',
        'c:glass_blocks/cheap': 'glass', 'c:nuggets/iron': 'iron_nugget', 'c:nuggets/gold': 'gold_nugget',
        'c:ingots/iron': 'iron_ingot', 'c:ingots/copper': 'copper_ingot', 'c:ingots/gold': 'gold_ingot',
        'c:strings': 'string', 'c:leathers': 'leather', 'c:rods/wooden': 'stick', 'c:charcoal': 'charcoal',
        'c:dusts/redstone': 'redstone', 'c:dusts/glowstone': 'glowstone_dust', 'c:slimeballs': 'slime_ball',
        'c:gems/diamond': 'diamond', 'c:gems/emerald': 'emerald', 'c:gems/lapis': 'lapis_lazuli',
        'c:gems/amethyst': 'amethyst_shard', 'c:gems/quartz': 'quartz', 'c:ender_pearls': 'ender_pearl',
        'c:glass_blocks/colorless': 'glass', 'c:glass_panes/colorless': 'glass_pane',
        'c:glass_blocks': '#c:glass_blocks/colorless', 'c:glass_panes': '#c:glass_panes/colorless',
        'c:cobblestones': '#c:cobblestones/normal', 'c:cobblestones/normal': 'cobblestone',
        'c:sands': 'sand red_sand', 'c:gravels': 'gravel', 'c:stones': 'stone',
        'c:chests/wooden': 'chest trapped_chest', 'c:chests': '#c:chests/wooden ender_chest',
        'c:eggs': 'egg', 'c:bones': 'bone', 'c:gunpowders': 'gunpowder', 'c:obsidians': 'obsidian',
        'minecraft:coals': 'charcoal coal', 'minecraft:logs': '#minecraft:logs_that_burn',
        'minecraft:stone_crafting_materials': 'cobblestone blackstone cobbled_deepslate',
        'minecraft:sand': 'sand red_sand', 'minecraft:dirt': 'dirt grass_block podzol',
        'minecraft:fishes': 'cod salmon tropical_fish pufferfish', 'minecraft:bookshelf_books': 'book',
        'c:mushrooms': 'brown_mushroom red_mushroom', 'c:seeds': 'wheat_seeds',
        '@minecraft:water': 'water flowing_water', '@minecraft:lava': 'lava flowing_lava',
        '@c:water': 'water', '@c:milk': 'milk',
    }
    for metal in ('iron', 'copper', 'gold', 'diamond', 'emerald', 'redstone', 'coal', 'lapis', 'quartz'):
        defaults['c:storage_blocks/' + metal] = metal + '_block'
    for color in COLORS:
        defaults['c:dyes/' + color] = color + '_dye'
    defaults['c:dyes'] = ' '.join('#c:dyes/' + c for c in COLORS)
    for kind in ('wool', 'terracotta', 'beds', 'banners', 'wool_carpets'):
        part = {'beds': 'bed', 'banners': 'banner', 'wool_carpets': 'carpet'}.get(kind, kind)
        defaults['minecraft:' + kind] = ' '.join(c + '_' + part for c in COLORS)
    defaults['minecraft:terracotta'] += ' terracotta'
    return defaults


def harness_edges():
    # tfcr211 predates the migration. Use *only* the documented material groups
    # (RESULT-PACK-MODS-HARNESS.md, line 21); not a claim to have seen the new jar.
    wood, log, rod = '#minecraft:planks', '#minecraft:logs', 'minecraft:stick'
    ns = HARNESS + ':'
    inputs = {'hitch': [wood, log], 'cart_axle': [wood, log, rod],
              'wooden_wheel': [wood, rod], 'large_wooden_wheel': [wood, ns + 'wooden_wheel']}
    for prefix in ('', 'large_'):
        inputs['tfc/' + prefix + 'iron_rim_wheel'] = [ns + prefix + 'wooden_wheel', '#c:rods/wrought_iron']
        inputs[prefix + 'wide_wheel'] = [ns + prefix + 'iron_rim_wheel']
    for name, groups in inputs.items():
        yield ns + name, {'type': 'minecraft:crafting_shaped', 'ingredients': groups,
                          'result': {'id': ns + name.split('/')[-1]}}


def later_version(i):
    return bool(re.match(r'minecraft:(pale_oak_|pale_moss|pale_hanging_moss|resin_|resin$|creaking_|'
                         r'(?:open|closed)_eyeblossom|wildflowers$|leaf_litter|dried_ghast|happy_ghast)', i))


def expand_tags(graph):
    """Monotone expansion also handles a cycle with an exit (no poisoned DFS cache)."""
    values = {k: {v for v in row if not v.startswith('#')} for k, row in graph.items()}
    links = [(k, v) for k, row in graph.items() for v in row if v.startswith('#')]
    while True:
        changed = False
        for k, v in links:
            before = len(values[k])
            values[k].update(values.get(v, ()))
            changed |= before != len(values[k])
        if not changed:
            return values


class Pack:
    def __init__(self, mods, logs):
        logged, order, self.runtime = log_info(logs)
        self.order = {name: n for n, name in enumerate(order, 1)}
        self.mods = (logged | {'minecraft', 'neoforge', HARNESS}) - RETIRED
        self.raw, self.loot, self.knapping = {}, {}, {}
        self.models, self.lang, self.startup, self.legacy = set(), set(), set(), {}
        self.extra = Counter()
        self.stat = Counter()
        self.layers = []
        self.graph = defaultdict(set)
        self.tags = {}
        self.alias = {i: row['resultItems'] for p in (KJS / 'data/oei/replacements').glob('*.json')
                      for row in json.loads(text(p)) for i in row['matchItems']}
        self.config = {}
        for mod in ('copycats', 'create_connected', 'eclipticseasons', 'sophisticatedcore', 'farmersdelight'):
            self.config[mod] = text(ROOT / 'config' / (mod + '-common.toml'))
        self.unknown_conditions = Counter()
        for key, raw in vanilla_recipes():
            self.raw[key] = ('vanilla-supplement', raw)
        for key, s in base_tags().items():
            fluid = '@' if key.startswith('@') else ''
            for v in s.split():
                self.graph['#' + key].add(('#' if v.startswith('#') else '') + fluid + rl(v.lstrip('#')))
        jar_sig = hashlib.sha256()
        for p in sorted(mods.glob('*.jar'), key=lambda p: p.name.lower()):
            if re.search(r'[-_.]sources?([-_.]|$)', p.name, re.I):
                continue
            self.stat['top_jars'] += 1
            with ZipFile(p) as z:
                self.archive(z, p.name, jar_sig)
        if not self.stat['top_jars']:
            raise SystemExit(f'No jars in {mods}')
        self.jar_digest = jar_sig.hexdigest()
        self.lang_ids(json.loads(text(DOC / 'context/pack-harness-and-new-mods/animal-harness-en_us.json')))
        for p in sorted((KJS / 'startup_scripts').rglob('*.js')):
            for key in re.findall(r'''^\s*event\.create\(['"]([^'"]+)''', text(p), re.M):
                self.startup.add(rl(key, 'kubejs'))
        self.items = self.models | self.lang | self.startup
        for p in sorted((KJS / 'data').rglob('*.json')):
            self.resource(p.relative_to(KJS).as_posix(), 'kubejs/data', 100000, p.read_bytes)
        self.rules = record_js(self.items)
        for _, src, kind, key, d in sorted(self.layers, key=lambda x: x[0]):
            if kind == 'recipe':
                if key in self.raw:
                    self.stat['overlaid_paths'] += 1
                self.raw[key] = src, d
            elif kind == 'loot_table':
                self.loot[key] = d
            elif kind == 'tfc/knapping_type':
                self.knapping[key] = d['input']
            elif kind.startswith('tags/'):
                self.merge_tag(key, d, kind == 'tags/fluid')
        self.layers.clear()
        self.tag_events()
        if not any(k.startswith(HARNESS + ':') for k in self.raw):
            for key, d in harness_edges():
                self.raw[key] = ('harness-doc-model', d)
                self.stat['harness_doc_model'] += 1

    def lang_ids(self, d):
        for loc in d:
            if re.fullmatch(r'(?:item|block)\.[a-z0-9_]+\.[a-z0-9_./-]+', loc):
                _, ns, name = loc.split('.', 2)
                self.lang.add(ns + ':' + name.replace('.', '/'))

    def archive(self, z, name, digest):
        names = z.namelist()
        ids = []
        for meta in ('META-INF/neoforge.mods.toml', 'META-INF/mods.toml'):
            if meta in names:
                raw = z.read(meta).decode('utf-8-sig', errors='replace')
                try:
                    ids = [m['modId'] for m in tomllib.loads(raw).get('mods', [])]
                except tomllib.TOMLDecodeError:
                    ids = re.findall(r'''(?m)^modId\s*=\s*["'](\w+)''', raw)
                break
        digest.update(name.encode())
        for f in z.infolist():
            digest.update(f.CRC.to_bytes(4, 'big'))
        if RETIRED.intersection(ids):
            self.stat['retired_jars'] += 1
            self.stat['retired_recipe_files'] += sum('/recipe/' in p and p.endswith('.json') for p in names)
            return
        self.mods.update(ids)
        priority = max((self.order.get(i, 0) for i in ids), default=0)
        for path in names:
            if path.startswith('META-INF/jarjar/') and path.endswith('.jar'):
                self.stat['embedded_jars_visited'] += 1
                with ZipFile(io.BytesIO(z.read(path))) as child:
                    self.archive(child, path.split('/')[-1], digest)
            if not path.endswith('.json'):
                continue
            if path.startswith('assets/'):
                m = re.fullmatch(r'assets/([^/]+)/models/item/(.+)\.json', path)
                if m:
                    self.models.add(':'.join(m.groups()))
                elif path.endswith('/lang/en_us.json'):
                    try:
                        self.lang_ids(json.loads(z.read(path)))
                    except (ValueError, UnicodeError):
                        self.stat['unreadable_en_us'] += 1
                continue
            if path.startswith('data/'):
                self.resource(path, name, priority, lambda: z.read(path))
            elif '/data/' in path:
                # Active built-in compat packs have their own resource roots.
                prefix, sub = path.split('/data/', 1)
                key = next((i + ':' + prefix for i in ids if i + ':' + prefix in self.order), None)
                if key or (not self.order and prefix in ('firmalife_compat_data', 'afc_compat_data')):
                    self.resource('data/' + sub, name + '!' + prefix, self.order.get(key, 99000), lambda: z.read(path))

    def resource(self, path, src, priority, read):
        m = re.fullmatch(r'data/([^/]+)/(recipes?|loot_table|tags/(?:item|fluid)|tfc/knapping_type)/(.+)\.json', path)
        if not m:
            return
        ns, kind, rel = m.groups()
        key = ns + ':' + rel
        if kind == 'recipes':
            self.legacy[key] = src
            return
        data = json.loads(read())
        if kind == 'recipe':
            self.stat['local_recipes' if src == 'kubejs/data' else 'jar_recipes'] += 1
            if '!' in src:
                self.extra[src] += 1
        elif kind == 'loot_table':
            self.stat['loot_files'] += 1
        # Fallback when the debug log is unavailable: compatibility add-ons last.
        if not self.order and re.match(r'(?i)(?:tfcorewashing|tfcsbu|ktfcc|tfc-|jammies|farmerstfc|firmalifehardcore|kaleidoscopetfc)', src):
            priority += 1
        self.layers.append((priority, src, kind, key, data))

    def merge_tag(self, key, data, fluid):
        prefix = '@' if fluid else ''
        row = self.graph['#' + prefix + key]
        if data.get('replace'):
            row.clear()
        for op in ('values', 'remove'):
            for val in data.get(op, []):
                i = val if isinstance(val, str) else val['id']
                opt = isinstance(val, dict) and not val.get('required', True)
                if not i.startswith('#') and (later_version(i) or (opt and not self.exists(i, fluid))):
                    self.stat['unverified_optional_tag_entries'] += 1
                    continue
                ref = ('#' if i.startswith('#') else '') + prefix + rl(i.lstrip('#'))
                if op == 'values':
                    row.add(ref)
                else:
                    row.discard(ref)

    def exists(self, i, fluid=False):
        return i in self.items or (i.startswith('minecraft:') and not later_version(i)) or (
            fluid and i.split(':')[0] in self.mods)

    def tag_events(self):
        for call in self.rules:
            if not call['op'].startswith('tag'):
                continue
            reg, name, *groups = call['args']
            prefix = '@' if reg == 'fluid' else ''
            dest = self.graph['#' + prefix + name]
            for group in groups:
                for i in many(group):
                    if isinstance(i, dict):
                        pattern = re.compile(i['regex'])
                        values = [s for s in self.items if pattern.search(s)]
                    else:
                        values = [('#' if i.startswith('#') else '') + prefix + i.lstrip('#')]
                    if call['op'] == 'tag+':
                        dest.update(values)
                    else:
                        dest.difference_update(values)
        self.tags = expand_tags(self.graph)
        for k, members in self.tags.items():
            self.tags[k] = {self.alias.get(i, i) for i in members}

    def condition(self, c):
        t = c['type']
        if t == 'neoforge:false':
            return False
        if t == 'neoforge:true':
            return True
        if t == 'neoforge:mod_loaded':
            return c['modid'] in self.mods
        if t == 'neoforge:not':
            return not self.condition(c['value'])
        if t in ('neoforge:and', 'neoforge:or'):
            return (all if t.endswith(':and') else any)(self.condition(v) for v in c['values'])
        if t == 'neoforge:tag_empty':
            return not self.tags.get('#' + c['tag'])
        if t == 'neoforge:item_exists':
            return self.exists(c['item'])
        if t == 'sophisticatedcore:item_enabled':
            return c['itemRegistryName'] + '|false' not in self.config['sophisticatedcore']
        if t == 'farmersdelight:vanilla_crates_enabled':
            return 'enableVanillaCropCrates = false' not in self.config['farmersdelight']
        if t == 'eclipticseasons:seasonal_simulation_level':
            levels = ['environment', 'ecology', 'agriculture', 'survival']
            level = re.search(r'SeasonalSimulationLevel\s*=\s*"(\w+)"', self.config['eclipticseasons'])
            if level and level[1].lower() in levels:
                return levels.index(level[1].lower()) >= levels.index(c['level'])
        if t.startswith(('copycats:feature_enabled', 'create_connected:feature_enabled')):
            mod, name = (c.get('feature') or c['tag']).split(':')
            on = mod in self.mods and not re.search(r'(?m)^\s*' + re.escape(name) + r'\s*=\s*false', self.config.get(mod, ''))
            return on != c.get('invert', False)
        self.unknown_conditions[t] += 1
        return True

    def enabled(self, data):
        return all(self.condition(c) for c in data.get('neoforge:conditions', []))

    def choices(self, tokens):
        values = set()
        for i in tokens:
            if i.startswith('#'):
                values.update(self.tags.get(i, ()))
            else:
                values.add(self.alias.get(i, i))
        return values


# AND of groups; each group is an OR of ids / #item tags / @fluids / #@fluid tags.
# An explicit empty ingredient is unsatisfiable, not a free input. Quantities,
# temperatures, state predicates and components are not proofs of feasibility.
@dataclass(frozen=True)
class Recipe:
    key: str
    src: str
    kind: str
    inputs: tuple[tuple[str, ...], ...]
    outputs: tuple[str, ...]
    step_inputs: tuple[tuple[str, ...], ...] = ()


def token(s, fluid=False):
    s = re.sub(r'^\d+x\s+', '', s)
    return ('#' if s.startswith('#') else '') + ('@' if fluid else '') + rl(s.lstrip('#'))


def either(options):
    # OR of conjunctions, distributed into conjunctive normal form. E.g. a filled
    # jug OR a bucket must not make *both* containers mandatory.
    groups = [()]
    for option in options:
        groups = [tuple(dict.fromkeys(a + b)) for a in groups for b in option]
    return groups


ABILITIES = {'knife_dig': '#c:tools/knife', 'axe_strip': '#minecraft:axes', 'axe_dig': '#minecraft:axes',
             'pickaxe_dig': '#minecraft:pickaxes', 'shovel_dig': '#minecraft:shovels',
             'shears_dig': '#c:tools/shear', 'hoe_dig': '#minecraft:hoes'}
CONTAINERS = ['tfc:wooden_bucket', 'tfc:ceramic/jug', 'tfc:metal/bucket/blue_steel', 'tfc:metal/bucket/red_steel']


def ingredient(p, v, fluid=False):
    if isinstance(v, str):
        return [(token(v, fluid),)]
    if isinstance(v, list):
        return either(ingredient(p, x, fluid) for x in v)
    if not isinstance(v, dict) or not v:
        return [()]
    t = v.get('type', '')
    if 'basePredicate' in v:
        return ingredient(p, v['basePredicate'], fluid)
    if t == 'neoforge:compound':
        return ingredient(p, v.get('ingredients', v.get('children', [])), fluid)
    if t in ('neoforge:intersection', 'tfc:and'):
        # Restrictions on the SAME stack, not just two reachable tag members.
        parts = [g for child in v['children'] for g in ingredient(p, child, fluid)]
        if len(parts) > 1 and not any('@' in i for g in parts for i in g):
            return [tuple(sorted(set.intersection(*(p.choices(g) for g in parts))))]
        return parts
    if t == 'neoforge:difference':
        base = ingredient(p, v['base'], fluid)
        sub = v['subtracted']
        if isinstance(sub, dict) and sub.get('components'):
            return base  # excludes only some components, not every stack of this item
        excluded = set().union(*(p.choices(g) for g in ingredient(p, sub, fluid)))
        return [tuple(sorted(p.choices(g) - excluded)) for g in base]
    if t in ('tfc:not_rotten', 'tfc:heat', 'tfc:has_trait', 'tfc:lacks_trait'):
        return []
    if t == 'farmersdelight:item_ability':
        return [(ABILITIES.get(v['action'], '?' + v['action']),)]
    if t in ('tfc:fluid_content', 'immersiveengineering:fluid_stack'):
        liquid = v.get('fluid') or {'tag': v['tag']}
        return [tuple(CONTAINERS)] + ingredient(p, liquid, True)
    if 'fluid' in v or 'fluids' in v:
        return ingredient(p, v.get('fluid', v.get('fluids')), True)
    if 'fluid_tag' in v:
        return [(token('#' + v['fluid_tag'], True),)]
    fluid |= 'amount' in v and not v.get('item')
    if 'tag' in v:
        return [(token('#' + v['tag'], fluid),)]
    for field in ('item', 'items', 'id', 'ingredient'):
        if field in v:
            groups = ingredient(p, v[field], fluid)
            content = v.get('components', {}).get('tfc:fluid')
            if content:
                groups += ingredient(p, content, True)
            return groups
    return [('?' + (t or '+'.join(sorted(v))),)]


def product(p, v, fluid=False):
    if isinstance(v, list):
        return [o for x in v for o in product(p, x, fluid)]
    if isinstance(v, str):
        return [token(v, fluid)] if v and v not in ('minecraft:air', 'minecraft:empty') else []
    if not isinstance(v, dict) or v.get('chance', 1) <= 0:
        return []
    if not all(p.condition(c) for c in v.get('conditions', [])):
        return []
    for field in ('item', 'id', 'stack', 'basePredicate', 'output', 'fluid'):
        if field in v:
            return product(p, v[field], fluid or 'amount' in v or field == 'fluid')
    if 'tag' in v:
        # IE preferredOres. Don't turn a single chosen output into every member.
        options = p.tags.get('#' + v['tag'], ())
        if options:
            return [min(options, key=lambda i: (not i.startswith('immersiveengineering:'),
                                                not i.startswith('minecraft:'), i))]
    return []


def loot_items(data):
    """Names of actual item entries only (not conditions, table IDs, features or icons)."""
    if isinstance(data, list):
        for x in data:
            yield from loot_items(x)
    elif isinstance(data, dict):
        if data.get('type') in ('minecraft:item', 'item') and 'name' in data:
            yield rl(data['name'])
        for sub in ('pools', 'entries', 'children', 'value'):
            if sub in data:
                yield from loot_items(data[sub])


GLASS = {'pinch': 'tfc:jacks', 'flatten': 'tfc:paddle', 'saw': 'tfc:gem_saw',
         'copper': '#tfc:glassdusts/copper', 'iron': '#tfc:glassdusts/iron',
         'gold': 'tfc:powder/native_gold', 'silver': 'tfc:powder/native_silver',
         'nickel': 'tfc:powder/garnierite', 'tin': 'tfc:powder/cassiterite',
         'lead': 'tfc_ie_addon:powder/galena', 'uranium': 'tfc_ie_addon:powder/uraninite'}
IGNORE_KINDS = {'tfc:collapse', 'tfc:landslide', 'computercraft:impostor_shaped',
                'computercraft:impostor_shapeless', 'cuisinedelight:plate_cuisine'}
SINGLE = ('ingredient input input_item secondary_input first_input second_input mold batch '
          'template base addition soil catalyst drill tool container carrier jar lid input_block').split()
MULTI = 'ingredients inputs additives item_ingredients'.split()
LIQUIDS = 'fluid_ingredient fluid_ingredients primary_fluid added_fluid input_fluid soup_base'.split()
RESULTS = ('result results output output_item result_item item_output jar_output sealed_result '
           'unsealed_result secondary_output secondaries secondaryOutputs stripped strippingSecondaries slag').split()


def decode(p, key, src, data):
    kind = rl(data['type'])
    d = data.get('baseRecipe', data)
    groups, steps, out = [], [], []
    if kind in IGNORE_KINDS:
        return Recipe(key, src, kind, (), ())
    for v in d.get('key', {}).values():
        groups.extend(ingredient(p, v))
    for name in SINGLE:
        if name == 'mold' and kind.startswith('createdieselgenerators:'):
            continue  # shape enum (lines/chain/bar/bowl), not item IDs
        if name in d and d[name] not in ([], None, 'minecraft:air'):
            groups.extend(ingredient(p, d[name]))
    for name in MULTI:
        for v in many(d.get(name)):
            groups.extend(ingredient(p, v))
    for name in LIQUIDS:
        for v in many(d.get(name)):
            groups.extend(ingredient(p, v, True))
    for name in ('input0', 'input1'):
        if name in d:
            groups.extend(ingredient(p, d[name], kind.endswith(':refinery')))
    for name in RESULTS:
        if name in d:
            out.extend(product(p, d[name], kind == 'tfc:alloy'))
    for name in ('result_fluid', 'output_fluid', 'fluid_output'):
        out.extend(product(p, d.get(name), True))
    if 'fluid' in d:
        if kind in ('immersiveengineering:squeezer', 'immersiveengineering:fermenter',
                    'kaleidoscope_tavern:pressing_tub'):
            out.extend(product(p, d['fluid'], True))
        else:
            groups.extend(ingredient(p, d['fluid'], True))
    if kind == 'immersiveengineering:coke_oven' and d.get('creosote'):
        out.append('@immersiveengineering:creosote')
    if kind == 'tfc:alloy':
        for part in d['contents']:
            if part['min'] > 0:
                groups.extend(ingredient(p, part, True))
    if kind == 'tfc:knapping' and 'ingredient' not in d:
        groups.extend(ingredient(p, p.knapping.get(d['knapping_type'])))
    if kind == 'tfc:sewing':
        groups += [('#tfc:sewing_needles',), ('#c:strings',)]
        for sym, tag in [('W', 'light'), ('B', 'dark')]:
            if sym in ''.join(d['squares']):
                groups.append(('#tfc:sewing_' + tag + '_cloth',))
    if 'jar_output' in d or 'sealed_result' in d:
        groups.append(('tfc:empty_jar_with_lid', 'tfc:empty_jar'))
    for m in d.get('remainder', {}).get('modifiers', []):
        if m['type'] == 'tfc:extra_products':
            out.extend(product(p, m['stack']))
    if kind == 'tfc:glassworking':
        groups.append(('tfc:ceramic_blowpipe', 'tfc:blowpipe'))
        if 'tfc:table_pour' in d['operations']:
            # Placed block, NOT an inventory item. Follow its actual harvest.
            out = [i for block in out for i in loot_items(p.loot.get(block.replace(':', ':blocks/')))]
    for op in d.get('operations', []) + d.get('powders', []):
        op = op.split(':')[-1]
        if op not in ('table_pour', 'basin_pour', 'blow', 'roll', 'stretch'):
            groups.append((GLASS.get(op, 'tfc:powder/' + op),))
    intermediate = set(product(p, d.get('transitional_item')))
    for stage in d.get('sequence', []):
        for v in stage.get('ingredients', []):
            for g in ingredient(p, v):
                if not intermediate.intersection(g):
                    steps.append(g)
    return Recipe(key, src, kind, tuple(dict.fromkeys(groups)), tuple(dict.fromkeys(out)),
                  tuple(dict.fromkeys(steps)))


def matches(recipe, f):
    fields = {'id': [recipe.key], 'mod': [recipe.key.partition(':')[0]], 'type': [recipe.kind],
              'input': [i for g in recipe.inputs for i in g], 'output': recipe.outputs}
    for k, v in f.items():
        if isinstance(v, dict):
            if not any(re.search(v['regex'], s) for s in fields[k]):
                return False
        elif (rl(v) if k == 'type' else v) not in fields[k]:
            return False
    return True


def recipes(p):
    pool, added = {}, {}
    p.changed, p.removed, p.skipped = defaultdict(set), {}, {}
    for key, (src, data) in p.raw.items():
        if not data.get('type'):
            p.skipped[key] = 'no_type'
        elif not p.enabled(data):
            p.skipped[key] = 'conditions'
        else:
            pool[key] = decode(p, key, src, data)
    p.stat['before_js'] = len(pool)
    # RecipesKubeEvent.recipeStream reads originalRecipes, not addedRecipes.
    for call in p.rules:
        src, op, args = call['src'], call['op'], call['args']
        if op.startswith('tag'):
            continue
        if op == 'add':
            rec = args[0]
            if rec.get('step') or not p.enabled(rec['data']):
                continue
            key = rec.get('id') or f'audit:auto/{len(added)}'
            if key in added:
                raise ValueError('Duplicate JS id: ' + key)
            added[key] = decode(p, key, src, rec['data'])
            continue
        for f in many(args[0]):
            keys = [f['id']] if isinstance(f.get('id'), str) else list(pool)
            for k in keys:
                r = pool.get(k)
                if not r or not matches(r, f):
                    continue
                if op == 'remove':
                    del pool[k]
                    p.removed[k] = src
                elif op == 'rename':
                    pool[args[1]] = replace(pool.pop(k), key=args[1])
                else:
                    old, new = args[1:]
                    if op == 'in':
                        # Outer replaceInput does not rewrite Create's nested steps.
                        if not any(old in g for g in r.inputs):
                            continue
                        values = ingredient(p, new)
                        groups = tuple(tuple(dict.fromkeys(x for i in g for x in (v if old == i else [i])))
                                       for g in r.inputs for v in values)
                        pool[k] = replace(r, inputs=groups)
                    else:
                        pool[k] = replace(r, outputs=tuple(new if i == old else i for i in r.outputs))
                    if r != pool[k]:
                        p.changed[src].add(k)
    p.stat.update(js_added=len(added), js_removed=len(p.removed), js_replaced=len(set().union(*p.changed.values())),
                  js_shadowed=len(added.keys() & pool.keys()))
    pool.update(added)
    p.stat['post_js_all_types'] = len(pool)
    p.stat['without_fixed_output'] = sum(not r.outputs for r in pool.values())
    p.stat['without_decoded_input'] = sum(bool(r.outputs) and not (r.inputs or r.step_inputs) for r in pool.values())
    return {k: replace(r, outputs=tuple(dict.fromkeys(p.alias.get(o, o) for o in r.outputs)))
            for k, r in pool.items() if r.outputs and (r.inputs or r.step_inputs)}


class Network:
    def __init__(self, p, pool):
        self.pool = pool
        self.tags = p.tags
        self.inputs = {k: [(g, p.choices(g)) for g in r.inputs + r.step_inputs] for k, r in pool.items()}
        self.makers = defaultdict(set)
        self.items = set()
        self.nodes = set()
        for k, r in pool.items():
            for o in r.outputs:
                self.makers[o].add(k)
                if not o.startswith('@'):
                    self.nodes.add(k)
        for row in self.inputs.values():
            for _, options in row:
                self.items.update(options)
        self.items.update(self.makers)
        self.items = {i for i in self.items if not i.startswith(('@', '?'))}

    def solve(self, seeds):
        # Level-synchronous rounds; one repeatable witness for each derived ID.
        seen, pending, levels = dict(seeds), set(self.pool), []
        for _ in range(100):
            newly = {}
            now = set(seen)
            ready = {k for k in pending if all(not opts.isdisjoint(now) for _, opts in self.inputs[k])}
            for k in sorted(ready):
                for o in self.pool[k].outputs:
                    if o not in seen:
                        newly.setdefault(o, k)
            pending -= ready
            if not newly:
                return seen, pending, levels
            seen.update(newly)
            levels.append(len(newly))
        raise RuntimeError('Reachability did not converge in 100 rounds')

    def missing(self, key, seen):
        return [' | '.join(g) or '<empty intersection>' for g, opts in self.inputs[key] if not any(i in seen for i in opts)]


NATURAL = re.compile(
    r'^(?:tfc|afc|beneath|firmalife|tfc_ie_addon|rocketnautics|tfcorewashing|coralstfc):(?:'
    r'rock/(?:raw|loose|hardened|cobble|gravel|mossy_loose)/[^/]+$|wood/(?:log|wood|leaves|twig|sapling)/|'
    r'(?:ore|deposit|plant|crop|dead_crop|wild_crop|groundcover|grass|dirt|rooted_dirt|coarse_dirt|duff|mud|'
    r'clay|clay_grass|clay_duff|sand|raw_sandstone|coral|mushroom|fruit_tree|berry_bush)/|'
    r'.*(?:_ore|_bush|_sapling|_leaves|_mushroom|_branch|_gravel)$|lunar_regolith|sea_ice|peat|kaolin_clay)')
ADMIN = {'minecraft:' + i for i in 'barrier bedrock command_block chain_command_block repeating_command_block structure_void structure_block jigsaw light'.split()}


def seeds(p):
    """Keep a second, deliberately optimistic all-loot bound. Machines dropping
    themselves are not independent sources in the main pass."""
    initial, all_loot = {}, {}
    for k, d in sorted(p.loot.items()):
        if not p.enabled(d):
            continue
        block = ':blocks/' in k
        name = k.replace(':blocks/', ':')
        for i in loot_items(d):
            if i in ADMIN or later_version(i) or i == 'minecraft:air':
                continue
            i = p.alias.get(i, i)
            all_loot.setdefault(i, 'loot/' + k)
            if not block or name == "firmalife:wild_beehive" or name.startswith("kaleidoscopetfctavern:wild_grapevine") or (NATURAL.match(name) and not name.endswith(('_stairs', '_slab', '_wall'))):
                initial.setdefault(i, 'loot/' + k)
    p.stat['all_loot_ids'] = len(all_loot)
    p.stat['filtered_loot_ids'] = len(initial)
    # No base-game jar here. No blanket seed of vanilla items or all mod blocks.
    # These are assumptions of access to a non-peaceful world, TFC field actions,
    # passive mobs, etc., NOT recipe proofs or unconditional quest rewards.
    for origin, names in {
        'vanilla/world-or-mobs': '''stick clay_ball flint gravel feather bone string ink_sac leather egg
            rabbit_hide rabbit_foot rotten_flesh spider_eye gunpowder slime_ball
            obsidian ice snowball sand brown_mushroom red_mushroom pumpkin vine lily_pad seagrass
            cod salmon pufferfish tropical_fish nautilus_shell glow_ink_sac''',
        'vanilla/nether-assumed': '''ghast_tear blaze_rod nether_wart soul_sand soul_soil quartz magma_cream
            glowstone_dust glowstone netherrack blackstone basalt magma_block crimson_fungus warped_fungus
            crimson_nylium warped_nylium ancient_debris crying_obsidian gold_nugget gilded_blackstone''',
        'TFC/field-action': '''charcoal tfc:straw tfc:wool tfc:powder/wood_ash
            tfc:compost tfc:rotted_compost
            firmalife:filled_beehive_frame''',
        'world/fluid': '''@minecraft:water @minecraft:lava @tfc:salt_water @minecraft:milk
            @firmalife:goat_milk @firmalife:yak_milk @createdieselgenerators:crude_oil''',
    }.items():
        for raw in names.split():
            i = rl(raw)
            if i.startswith('@') or p.exists(i):
                initial.setdefault(p.alias.get(i, i), origin)
    return initial, all_loot


def quests(p):
    # Reuse the checked-in FTB SNBT parser. Icons, checkmarks and prizes are
    # not task requirements. Record filters we cannot interpret separately.
    parse = runpy.run_path(str(DOC / 'tools/check-pack-harness.py'))['snbt']
    book = {}
    unknown = Counter()
    for file in sorted((ROOT / 'config/ftbquests/quests/chapters').glob('*.snbt')):
        for q in parse(file).get('quests', []):
            needs = []
            for task in q.get('tasks', []):
                if task.get('type') != 'item':
                    continue
                stack = task.get('item', {})
                i = stack.get('id')
                f = stack.get('components', {}).get('ftbfiltersystem:filter', '')
                if f or i == 'ftbfiltersystem:smart_filter':
                    match = re.fullmatch(r'item_tag\((' + RID + r')\)', f)
                    if not match:
                        unknown['other_filters'] += 1
                        continue
                    i = '#' + match[1]
                if i:
                    needs.append(p.alias.get(i, i))
                else:
                    unknown['no_id'] += 1
            book[q['id']] = needs
    return book, unknown


# Manual triage candidates, NOT extra seeds. Re-test the trigger (still required,
# not reached) on every run. In particular, mere absence of a model is not grade A.
REVIEW = {
    'minecraft:crafting_table': 'TFC disables vanilla crafting table; blueprint_table uses the exact item',
    'minecraft:ender_eye': 'ender_purge explicitly removes it; two cooking recipes still consume it',
    'minecraft:dried_kelp': 'vanilla kelp line retired; wheel style conversion',
    'minecraft:lantern': 'vanilla recipe disabled; check generated structures',
    'minecraft:chorus_flower': 'no End; IE cloche needs both flower and end stone',
    'minecraft:end_stone': 'no End; lunar dust is not this block',
    'minecraft:shulker_shell': 'no End; first box, not a recolouring loop',
}


def grade(g, seen, blocked):
    direct = defaultdict(set)
    for k in blocked & g.nodes:
        for group, opts in g.inputs[k]:
            if opts and all(i in ADMIN or later_version(i) for i in opts):
                for i in opts:
                    direct[i].add(k)
            elif len(group) == 1 and group[0] in REVIEW and group[0] not in seen:
                direct[group[0]].add(k)
    rows = []
    for i, keys in sorted(direct.items()):
        # Counterfactuals count unlocked recipes, not all possible downstream
        # consumers. A second blocker may keep even a direct consumer blocked.
        _, left, _ = g.solve({**seen, i: 'what-if'})
        rows.append(dict(input=i, grade='B' if i in REVIEW else 'A', direct=sorted(keys),
                         reason=REVIEW.get(i, 'admin only or post-1.21.1'),
                         unlocked_if_supplied=len((blocked - left) & g.nodes)))
    return rows


FOCUS_TAGS = '''tfc:lamps c:stones/smooth c:ingots/brass c:ingots/zinc c:strings
kubejs:tfcr/industrial_plates/copper kubejs:tfcr/industrial_plates/iron
c:nuggets/iron c:nuggets/copper tfc:workbenches c:rods/wrought_iron c:plates/gold
c:glass_panes/colorless simulated:handle_variants aeronautics_harness:timbers c:barrels/wooden'''.split()
FOCUS_IDS = '''create:crafting/kinetics/goggles tfc:glassworking/lens tfc:glassworking/lamp_glass
create:sequenced_assembly/precision_mechanism kubejs:sequenced_assembly/precision_mechanism
create:crafting/materials/andesite_alloy create:pressing/brass_ingot tfc:barrel/cyan_terracotta
minecraft:lead simulated:physics_assembler firmalife:crafting/unjarring_food/raw_honey
firmalife:crafting/jarring_food/raw_honey tfc_cloche_compat:cloche/afc_tree_mpingo_blackwood
kaleidoscopetfctavern:crafting/shapless/kaleidoscope_tavern_sandwich_board_rose
woodencog:milling/quartz woodencog:welding/red_steel_diving_boots woodencog:welding/red_steel_diving_helmet
woodencog:welding/redsteel_backtank create:framed_glass_pane_from_glass_panes_colorless_stonecutting
kubejs:crafting/iron_nugget_from_wrought_iron create:crafting/materials/copper_nugget
westernpump:fuel_pump maptablesable:markerblock maptablesable:mapblock'''.split()


def trace(g, seen, k):
    if k not in g.pool:
        return {'not_in_graph': True}
    r = g.pool[k]
    return dict(source=r.src, type=r.kind, requires=[' | '.join(a) for a, _ in g.inputs[k]],
                makes=r.outputs, missing=g.missing(k, seen))


def tag_info(p, seen, key):
    values = p.tags.get(key, set())
    return dict(total=len(values), reached=len(values & seen.keys()),
                sample=sorted(values & seen.keys())[:12],
                supplement=base_tags().get(key[1:]))


def summarize(p, g, initial, all_loot, seen, pending, levels):
    blocked = pending & g.nodes
    unreachable = g.items - seen.keys()
    missing_out = unreachable & g.makers.keys()
    book, other = quests(p)
    needs = Counter(i for row in book.values() for i in row)
    failed = {q: [i for i in row if not p.choices([i]).intersection(seen.keys())] for q, row in book.items()}
    focus_q = {k for k in book if k.startswith('6A11B1000000000') or k in (
        '1F67CB96F0EF37A2', '0E9454F2656BBB89', '7DA4ADB609684513', '7176EDDBC906BB72',
        '44379162B8287336', '0E74A7D143728B96', '2412FAF6C2780535', '2D68D0EECF694474')}
    focus = set(FOCUS_IDS)
    focus.update(k for k in g.pool if k.startswith(('sable_schematic_api:', HARNESS + ':'))
                 or k.startswith('simulated:') and 'handle' in k)
    focus.update('tfc:crafting/metal/lamp/' + i.split('/')[-1] for i in p.tags.get('#tfc:lamps', ()))
    changed = {}
    for script, keys in sorted(p.changed.items()):
        if re.search(r'diesel|pack_c3|animal_harness|westernpump|handson_fishing|ender_purge', script):
            changed[script] = dict(matched=len(keys), not_modeled=sorted(keys - g.pool.keys()),
                                   blocked=sorted(keys & blocked))
    # Sensitivity bounds. A self-dropping machine should not erase its own blockers.
    _, permissive, _ = g.solve({**all_loot, **initial})
    _, no_tears, _ = g.solve({k: v for k, v in initial.items() if k != 'minecraft:ghast_tear'})
    _, no_boxes, _ = g.solve({k: v for k, v in initial.items() if not re.match(
        r'loot/[^:]+:(chest|box/|inject/|gifts/)', v)})
    _, chorus = g.solve({**seen, 'minecraft:chorus_flower': 'what-if', 'minecraft:end_stone': 'what-if'})[:2]
    local = {}
    for ns in ('tfcbutchery', 'tfcscraping', 'tfcblacksmithsblueprint', 'untamedwilds', 'create_horns', 'woodencog'):
        keys = {k for k, (source, _) in p.raw.items() if source == 'kubejs/data' and k.startswith(ns + ':')}
        local[ns] = dict(effective=sorted(keys & g.nodes), excluded=sorted(keys - g.nodes),
                         blocked={k: g.missing(k, seen) for k in sorted(keys & blocked)})
    rows = grade(g, seen, blocked)
    graded = {key for row in rows for key in row['direct']}
    labels, reasons, empty, unverified = Counter(), Counter(), Counter(), Counter()
    later = set()
    for key in g.nodes:
        for group, opts in g.inputs[key]:
            later.update(i for i in group if later_version(i))
            if key not in blocked or any(i in seen for i in opts):
                continue
            label = ' | '.join(group) if group else '<empty intersection>'
            labels[label] += 1
            if not opts:
                reasons['empty_or_unknown_tag_or_intersection'] += 1
                empty.update(group)
            elif any(i.startswith('@') for i in opts):
                reasons['fluid'] += 1
            elif not any(i in g.makers for i in opts):
                reasons['no_scanned_producer'] += 1
            else:
                reasons['upstream_or_cycle'] += 1
            for i in group:
                if not i.startswith(('#', '@', '?')) and not p.exists(i):
                    unverified[i] += 1
    return {
        'scope': '1.21.1 static potential, no live registry; @fluid, #tag, alternatives separated by |',
        'jar_names_and_entry_crcs_sha256': p.jar_digest,
        'log_reference_only': p.runtime,
        'inventory': dict(p.stat, model_ids=len(p.models), lang_candidates=len(p.lang),
                          startup_ids=len(p.startup), mod_ids=len(p.mods), effective_loot_tables=len(p.loot),
                          item_tags=sum(not k.startswith('#@') for k in p.tags),
                          empty_item_tags=sum(not k.startswith('#@') and not v for k, v in p.tags.items()),
                          skip_reason=Counter(p.skipped.values()), unknown_conditions=p.unknown_conditions,
                          active_pack_extras=p.extra, ignored_legacy_recipes=p.legacy),
        'graph': dict(seed_ids_including_fluids=len(initial), additions_per_round=levels,
                      item_recipes=len(g.nodes), fluid_auxiliary=len(g.pool)-len(g.nodes),
                      observed_recipe_item_ids=len(g.items), blocked_item_recipes=len(blocked),
                      unreached_recipe_item_ids=len(unreachable), unreached_distinct_outputs=len(missing_out),
                      unreached_inputs_without_producer=len(unreachable - missing_out),
                      blocked_by_serializer=Counter(g.pool[k].kind for k in blocked),
                      blocked_ungraded=len(blocked - graded), missing_group_counts=reasons,
                      top_blocking_groups=sorted(labels.items(), key=lambda t: (-t[1], t[0]))[:30],
                      empty_tag_references=empty, input_without_asset_evidence=unverified,
                      post_1211_direct_inputs=sorted(later)),
        'sensitivity': dict(blocked_if_all_block_loot_seeded=len(permissive & g.nodes),
                            unlocked_with_both_end_inputs=len(blocked - chorus),
                            also_blocked_if_no_ghast_drop=sorted((no_tears - blocked) & g.nodes),
                            focus_blocked_without_chest_seeds=sorted(focus & no_boxes)),
        'manual_review': rows,
        'quest_tasks': dict(quests=len(book), parsed_item_checks=needs.total(), distinct=len(needs),
                            other=other, unresolved={q: v for q, v in failed.items() if v},
                            focus={q: book[q] for q in sorted(focus_q)}),
        'js_replacements': changed, 'selected_local_overlays': local,
        'focus_tags': {k: tag_info(p, seen, '#' + k) for k in FOCUS_TAGS + ['jammies:lids']},
        'focus_recipes': {k: trace(g, seen, k) for k in sorted(focus)},
    }


def self_test():
    p = Pack.__new__(Pack)
    p.alias, p.mods = {}, {'tfc'}
    p.graph = defaultdict(set)
    p.items = {'x:a'}
    p.stat = Counter()
    p.merge_tag('x:base', {'values': ['x:old']}, False)
    p.merge_tag('x:base', {'values': ['x:a', '#x:nested'], 'replace': True}, False)
    p.merge_tag('x:nested', {'values': ['#x:base', {'id': 'x:absent', 'required': False}]}, False)
    p.tags = expand_tags(p.graph)
    assert p.tags['#x:nested'] == {'x:a'} == p.tags['#x:base']
    assert not p.enabled({'neoforge:conditions': [{'type': 'neoforge:false'}]})
    assert not p.condition({'type': 'neoforge:not', 'value': {'type': 'neoforge:mod_loaded', 'modid': 'tfc'}})
    seq = decode(p, 'x:step', 'fixture', {
        'type': 'create:sequenced_assembly', 'ingredient': [{'tag': 'x:base'}, {'item': 'x:b'}],
        'transitional_item': {'id': 'x:unfinished'}, 'results': [{'id': 'x:c'}],
        'sequence': [{'type': 'create:deploying', 'keep_held_item': True,
                      'ingredients': [{'item': 'x:unfinished'}, {'item': 'x:tool'}]}]})
    smith = decode(p, 'x:smith', 'fixture', {
        'type': 'minecraft:smithing_transform', 'base': {'item': 'x:c'}, 'template': {'item': 'x:t'},
        'addition': {'item': 'x:a'}, 'result': {'id': 'x:d'}})
    assert matches(seq, {'id': {'regex': '^x:st'}, 'output': 'x:c'})
    loop = Recipe('x:loop', 'fixture', 'test', (('x:z',),), ('x:z',))
    g = Network(p, {r.key: r for r in (seq, smith, loop)})
    assert g.solve({'x:a': 1})[1] == set(g.pool)
    s, b, _ = g.solve({'x:a': 1, 'x:tool': 1})
    assert 'x:c' in s and g.missing('x:smith', s) == ['x:t']
    assert g.solve(dict(s, **{'x:t': 1}))[1] == {'x:loop'}
    assert later_version('minecraft:pale_oak_boat') and not later_version('minecraft:oak_boat')
    print('Self-test OK: merge/replace/optional/cycle, conditions, filters, OR, catalyst, template, loop, version')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mods', type=Path, default=MODS)
    parser.add_argument('--logs', type=Path, default=LOGS, help='sandbox logs folder; missing logs use fallback order')
    parser.add_argument('--no-write', action='store_true', help='do not replace the concise summary')
    parser.add_argument('--explain', action='append', default=[], metavar='ID', help='recipe, item, #tag or @fluid; repeatable')
    parser.add_argument('--blocked', metavar='REGEX', help='print matching blocked recipes and unmet groups')
    parser.add_argument('--self-test', action='store_true', help='run small graph fixtures only')
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    p = Pack(args.mods, args.logs)
    g = Network(p, recipes(p))
    initial, all_loot = seeds(p)
    seen, pending, levels = g.solve(initial)
    d = summarize(p, g, initial, all_loot, seen, pending, levels)
    data = (json.dumps(d, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()
    if not args.no_write:
        if len(data) >= 2_000_000:
            raise ValueError('Summary too large')
        SUMMARY.write_bytes(data)
    print('summary bytes:', len(data), 'sha256:', hashlib.sha256(data).hexdigest())
    print('inventory:', d['inventory'])
    print('graph:', {k: v for k, v in d['graph'].items() if not isinstance(v, dict) and k != 'top_blocking_groups'})
    for i in args.explain:
        if i.startswith('#'):
            print(i, tag_info(p, seen, i))
            continue
        node = p.alias.get(i, i)
        print(i, 'witness:', seen.get(node), 'excluded original:', p.removed.get(i) or p.skipped.get(i))
        for k in sorted(g.makers.get(node, set()) | ({i} if i in g.pool else set())):
            print(k, trace(g, seen, k))
    if args.blocked:
        pattern = re.compile(args.blocked)
        for k in sorted(pending & g.nodes):
            missing = g.missing(k, seen)
            if pattern.search(' '.join([k, *missing])):
                print(k, missing)


if __name__ == '__main__':
    main()
