"""Install the opt-in Voxy quest after merging quest translations (Python 3.10+).

Run from the repository, or use --quests-dir PATH to patch a copy of ftbquests.
Only the new quest and its own translation values are spliced into the sources.
"""
import argparse
import json
from pathlib import Path
import re

DEFAULT_DIR = Path(__file__).resolve().parents[4] / 'config/ftbquests'
QUEST_ID = '6A11B10000000C01'
TASK_ID = '6A11B11000000C01'
TITLE = f'quest.{QUEST_ID}.title'
DESC = f'quest.{QUEST_ID}.quest_desc'
CHECK = f'task.{TASK_ID}.title'


def button(label, enable):
    return json.dumps({
        'text': f'[{label}]',
        'clickEvent': {'action': 'run_command', 'value': '/tfcrvoxy' if enable else '/tfcrvoxy off'},
        'underlined': True, 'bold': True, 'color': 'green' if enable else 'red',
    }, ensure_ascii=False, separators=(',', ':'))


# FTB decodes the SNBT string first; TextUtils.parseRawText then reads the component JSON.
COPY = {
    'zh_cn': {
        TITLE: 'Voxy 性能与远景 · 一键开关',
        CHECK: '我已阅读（勾选不切换 Voxy）',
        DESC: [
            'Voxy 远景默认关闭，只影响本机。开启前请检查显卡驱动，建议在启动器为整合包分配至少 8 GB 堆内存。',
            '远景会额外占用较多堆内存和显存，增加 CPU/GPU 负担，可能掉帧。整机只有 16 GB 内存？建议先不开，调整分配后重启观察。',
            button('点击开启 Voxy', True),
            button('点击关闭 Voxy', False),
            '若卡顿，回来点关闭，或先关光影、在视频设置 → Voxy → Rendering 调低渲染距离（Render distance）。',
            '提示“未知命令”或没有回应？服务器可能尚未同步脚本。也可手动切换：Esc → 选项 → 视频设置 → Voxy → General → Enable Voxy，然后应用。',
        ],
    },
    'en_us': {
        TITLE: 'Voxy: performance and distant terrain',
        CHECK: 'Read (this box does not toggle Voxy)',
        DESC: [
            'Voxy is off by default and only affects your client. Check your graphics driver first. We recommend allocating at least 8 GB of Java heap to this pack in the launcher.',
            'Distant terrain needs more heap, VRAM, CPU and GPU time. FPS may drop. With 16 GB of system RAM, leave it off at first. Restart after changing the allocation and check performance.',
            button('Enable Voxy', True),
            button('Disable Voxy', False),
            'If the game stutters, come back here to disable Voxy, turn off shaders or lower Render distance under Video Settings → Voxy → Rendering.',
            'Unknown command or no response? The server may not have the script yet. You can also use Esc → Options → Video Settings → Voxy → General → Enable Voxy, then apply the change.',
        ],
    },
    'ru_ru': {
        TITLE: 'Voxy: производительность и дальний ландшафт',
        CHECK: 'Прочитано (галочка не переключает Voxy)',
        DESC: [
            'Voxy по умолчанию выключен. Настройка действует только на вашем ПК. Проверьте драйвер видеокарты. Рекомендуем выделить сборке в лаунчере не менее 8 ГБ памяти Java.',
            'Дальний ландшафт требует больше памяти Java и видеопамяти, нагружает процессор и видеокарту. FPS может упасть. Если на ПК 16 ГБ ОЗУ, сначала оставьте Voxy выключенным. После изменения лимита перезапустите игру и оцените нагрузку.',
            button('Включить Voxy', True),
            button('Выключить Voxy', False),
            'Если игра тормозит, выключите Voxy здесь, отключите шейдеры или уменьшите Render distance в разделе Настройки графики → Voxy → Rendering.',
            'Неизвестная команда или нет ответа? Возможно, на сервере ещё нет скрипта. Можно переключить вручную: Esc → Настройки → Настройки графики → Voxy → General → Enable Voxy. Примените изменения.',
        ],
    },
    'es_es': {
        TITLE: 'Voxy: rendimiento y terreno lejano',
        CHECK: 'Leído (la casilla no cambia el estado de Voxy)',
        DESC: [
            'Voxy está desactivado por defecto y solo afecta a tu cliente. Comprueba el controlador gráfico. Recomendamos asignar al pack al menos 8 GB de memoria de Java en el lanzador.',
            'El terreno lejano consume más memoria de Java y de vídeo, exige más a la CPU y la GPU y puede reducir los FPS. Si tu equipo tiene 16 GB de RAM, déjalo desactivado al principio. Tras ajustar la memoria, reinicia el juego y comprueba el rendimiento.',
            button('Activar Voxy', True),
            button('Desactivar Voxy', False),
            'Si hay tirones, vuelve aquí para desactivar Voxy, desactiva los shaders o reduce Render distance en Ajustes de vídeo → Voxy → Rendering.',
            '¿Comando desconocido o sin respuesta? Puede que el servidor aún no tenga el script. También puedes usar Esc → Opciones → Ajustes de vídeo → Voxy → General → Enable Voxy y aplicar los cambios.',
        ],
    },
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


# This book uses the FTB subset in check-pack-harness.py: newline or comma separators,
# double-quoted strings, compounds, lists and bare scalars. Keep top-level value spans.
TOKEN = re.compile(r'"(?:\\.|[^"\\\r\n])*"|[^\s"{}\[\],:]+|\S')


def parse(path, text):
    tokens = list(TOKEN.finditer(text, int(text.startswith('\ufeff'))))
    spans = {}
    pos = 0

    def take():
        nonlocal pos
        word = tokens[pos].group()
        pos += 1
        return word

    def scalar(word):
        require(word not in ('"', '{', '}', '[', ']', ',', ':'), f'invalid token {word!r}')
        return json.loads(word) if word.startswith('"') else word

    def read(top=False):
        opener = take()
        if opener not in ('{', '['):
            return scalar(opener)
        result, closer = ({}, '}') if opener == '{' else ([], ']')
        while tokens[pos].group() != closer:
            if opener == '{':
                key = scalar(take())
                require(take() == ':' and key not in result, f'invalid or duplicate key {key}')
                start = tokens[pos].start()
                result[key] = read()
                if top:
                    spans[key] = (start, tokens[pos - 1].end())
            else:
                result.append(read())
            if tokens[pos].group() == ',':
                take()
        take()
        return result

    try:
        doc = read(top=True)
        require(isinstance(doc, dict) and pos == len(tokens), 'expected one compound')
        return doc, spans
    except (ValueError, IndexError) as exc:
        raise ValueError(f'{path}: SNBT token {pos}: {exc}') from exc


def choose_chapter(book):
    # FTB checks the unnamed default group before the groups from chapter_groups.snbt.
    groups = [''] + [g['id'] for g in book[Path('chapter_groups.snbt')]['chapter_groups']]
    chapters = [p for p in book if p.parent == Path('chapters')]
    chapters.sort(key=lambda p: (groups.index(book[p]['group']), int(book[p]['order_index'])))
    first = next(p for p in chapters if book[p].get('always_invisible') != 'true' and book[p]['quests'])
    chapter = book[first]
    title = book[Path('lang/zh_cn.snbt')][f"chapter.{chapter['id']}.title"]
    require('玩前须知' in title and chapter['filename'].lower() == first.stem.lower(),
            f'Unexpected first chapter: {first} {title}. Check the sidebar before installing.')
    require(any(not q.get('dependencies') and q.get('invisible') != 'true' and
                any(t['type'] == 'checkmark' for t in q['tasks']) for q in chapter['quests']),
            f'{first}: no visible introductory checkmark')
    return first, title


def free_slot(chapter, x, y):
    # Both sizes are diameters in quest grid units. Leave a half-unit gap, too.
    for q in chapter['quests'] + chapter.get('quest_links', []):
        if q['id'] == QUEST_ID:
            continue
        dx = abs(x - float(q['x'].rstrip('dD')))
        dy = abs(y - float(q['y'].rstrip('dD')))
        if max(dx, dy) < (2 + float(q.get('size', '1').rstrip('dD'))) / 2 + 0.5:
            return False
    return True


def quest_block(chapter):
    # Prefer the open row directly above the initial view at (0, 0).
    for x, y in [(0, -3), (4, 3), (4, -3), (-4, -3), (2, -3), (-2, -3)]:
        if free_slot(chapter, x, y):
            return f'''\t\t{{
\t\t\ticon: {{
\t\t\t\tid: "minecraft:spyglass"
\t\t\t}}
\t\t\tid: "{QUEST_ID}"
\t\t\toptional: true
\t\t\tquest_enhance_disable_scroll_paging: false
\t\t\tsize: 2.0d
\t\t\ttasks: [{{
\t\t\t\tid: "{TASK_ID}"
\t\t\t\ttype: "checkmark"
\t\t\t}}]
\t\t\tx: {x:.1f}d
\t\t\ty: {y:.1f}d
\t\t}}'''
    raise ValueError('No free spyglass slot in the introductory viewport')


def line_endings(text, block):
    return block.replace('\n', '\r\n') if '\r\n' in text else block


def insert(text, closer, block):
    line = text.rfind('\n', 0, closer) + 1
    require(not text[line:closer].strip(), 'Expected closing bracket on its own line')
    return text[:line] + line_endings(text, block + '\n') + text[line:]


def patch_lang(text, spans, copy):
    def quote(value):
        return json.dumps(value, ensure_ascii=False)

    edits, missing = [], []
    for key, value in copy.items():
        if key == DESC:
            encoded = '[\n' + ''.join('\t\t' + quote(s) + '\n' for s in value) + '\t]'
        else:
            encoded = quote(value)
        if key in spans:
            edits.append((*spans[key], encoded))
        else:
            missing.append(f'\t{key}: {encoded}')
    for start, end, value in sorted(edits, reverse=True):
        text = text[:start] + line_endings(text, value) + text[end:]
    if missing:
        text = insert(text, text.rindex('}'), '\n'.join(missing))
    return text


def objects(value):
    if isinstance(value, dict):
        yield value
        value = value.values()
    elif not isinstance(value, list):
        return
    for item in value:
        yield from objects(item)


def verify(book, target, expected):
    ids, quests, deps = set(), set(), []
    for path, doc in book.items():
        quests.update(q['id'] for q in doc.get('quests', []))
        for obj in objects(doc):
            key = obj.get('id', '')
            if re.fullmatch('[0-9A-Fa-f]{16}', key):
                require(key.upper() not in ids, f'{path}: duplicate ID {key}')
                ids.add(key.upper())
            deps.extend(obj.get('dependencies', []))
    require(not set(deps) - quests, f'Dangling dependencies: {set(deps) - quests}')
    require(QUEST_ID not in deps, 'Another quest already depends on the reserved ID')
    chapter = book[target]
    require([q for q in chapter['quests'] if q['id'] == QUEST_ID] == [expected],
            f'{target}: reserved quest ID collision or unexpected quest contents')
    require('dependencies' not in expected and 'rewards' not in expected and
            free_slot(chapter, float(expected['x'][:-1]), float(expected['y'][:-1])), 'Invalid quest slot or links')
    keys = book[Path('lang/zh_cn.snbt')].keys()
    for locale, copy in COPY.items():
        lang = book[Path(f'lang/{locale}.snbt')]
        require(lang.keys() == keys, f'{locale}: language keys differ: {lang.keys() ^ keys}')
        require(all(lang.get(k) == v for k, v in copy.items()), f'{locale}: quest text mismatch')
        clicks = [json.loads(s)['clickEvent'] for s in lang[DESC] if s.startswith('{')]
        require(clicks == [{'action': 'run_command', 'value': cmd} for cmd in ('/tfcrvoxy', '/tfcrvoxy off')],
                f'{locale}: invalid buttons')
    return (f'{len(book)} SNBT, {len(ids)} unique IDs, {len(quests)} quests, {len(deps)} dependencies '
            f'(0 dangling), 4 x {len(keys)} matching keys, buttons and slot OK')


def install(root):
    if (root / 'quests').is_dir():
        root = root / 'quests'
    require((root / 'chapters').is_dir(), f'No chapters under {root}')
    texts = {p.relative_to(root): p.read_bytes().decode('utf-8') for p in root.rglob('*.snbt')}
    book, spans = {}, {}
    for p, text in texts.items():
        book[p], spans[p] = parse(p, text)
    target, title = choose_chapter(book)
    chapter = book[target]
    block = quest_block(chapter)
    expected, _ = parse(target, block)
    updates = {}
    if not any(q['id'] == QUEST_ID for q in chapter['quests']):
        updates[target] = insert(texts[target], spans[target]['quests'][1] - 1, block)
    for locale, copy in COPY.items():
        p = Path(f'lang/{locale}.snbt')
        updates[p] = patch_lang(texts[p], spans[p], copy)

    # Validate the merged book before touching any file, then read back and recheck.
    changed = {p: text for p, text in updates.items() if text != texts[p]}
    for p, text in changed.items():
        book[p], _ = parse(p, text)
    verify(book, target, expected)
    for p in changed:
        require((root / p).read_bytes() == texts[p].encode('utf-8'), f'{p} changed during installation')
    for p, text in changed.items():
        (root / p).write_bytes(text.encode('utf-8'))
    saved = {p: parse(p, (root / p).read_bytes().decode('utf-8'))[0] for p in book}
    result = verify(saved, target, expected)
    print(f"{title} {target} (id={chapter['id']}, group={chapter['group']!r}, order={chapter['order_index']})")
    print(f"{QUEST_ID} checkmark {TASK_ID} at ({expected['x']}, {expected['y']}); {len(changed)} files changed")
    print(result)

    # Other quests belong to the translation batch: report outdated defaults, don't overwrite them.
    stale = re.compile(r'默认开启|\benabled by default|\bвключ[её]н по умолчанию|\bactivado por defecto', re.I)
    for locale in COPY:
        lang = saved[Path(f'lang/{locale}.snbt')]
        old = [k for k, v in lang.items() if 'voxy' in str(v).lower() and stale.search(str(v))]
        if old:
            print(f'WARNING {locale}: review old Voxy defaults (not modified): {", ".join(old)}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quests-dir', type=Path, default=DEFAULT_DIR, help='ftbquests or ftbquests/quests directory')
    install(parser.parse_args().quests_dir)
