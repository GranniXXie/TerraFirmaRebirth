// Node model of the two verified bindings, not a replacement for a Rhino/codec test.
const fs = require('node:fs')
const vm = require('node:vm')
const assert = require('node:assert/strict')
const { before, after, packs } = JSON.parse(fs.readFileSync(0, 'utf8'))
const base = x => typeof x !== 'string' ? x : x.startsWith('#') ? {tag:x.slice(1)} : {item:x}
function capture(scripts) {
    const recipes = {}
    const builder = (result, ingredients) => ({
        damageIngredient() { return this },
        id(id) {
            if (id.endsWith('_style_sashimi')) {
                assert(!recipes[id])
                recipes[id] = {result, ingredients}
            }
        }
    })
    const context = vm.createContext({
        TFC: {ingredient: {
            notRotten: () => ({type:'tfc:not_rotten', and(x) {
                return {type:'neoforge:intersection', children:[this, base(x)]}
            }}),
            and: (...args) => ({type:'tfc:and', children:args.map(base)})
        }},
        ServerEvents: {recipes: fn => fn({recipes:{kubejs:{shaped:builder, shapeless:builder}}, remove(){}, replaceOutput(){}})}
    })
    for (const source of scripts) vm.runInContext(source, context)
    return recipes
}

// Execute the actual data-stage callback. Stand in only for resource access.
function generate() {
    const out = {}
    let open = 0
    const classes = {
        ResourcePackLoader: {getPackFor: mod => ({isPresent: () => mod in packs, get: () => ({openPrimary: () => mod})})},
        PackType: {SERVER_DATA:'data'},
        MultiPackResourceManager: class {
            constructor(type, [mod]) { this.mod = mod; open++ }
            close() { open-- }
        },
        Collectors: {joining: sep => sep},
        FileToIdConverter: {json: dir => ({listMatchingResources: res => ({forEach(fn) {
            for (const [file, text] of Object.entries(packs[res.mod])) {
                const [, namespace, ...path] = file.split('/')
                assert.equal(path[0], dir)
                fn({namespace, path:path.join('/')}, {openAsReader() {
                    open++
                    return {lines: () => ({collect: () => text}), close() { open-- }}
                }})
            }
        }})})}
    }
    vm.runInNewContext(fs.readFileSync('kubejs/server_scripts/recipes/not_rotten_display.js', 'utf8'), {
        Java: {loadClass: name => classes[name.split('.').pop()]},
        JsonIO: {readJson: file => fs.existsSync(file) ? JSON.parse(fs.readFileSync(file, 'utf8')) : null},
        ServerEvents: {generateData(stage, fn) {
            assert.equal(stage, 'last')
            fn({location(){}, json({namespace, path}, value) {
                const key = `data/${namespace}/${path}`
                assert(!out[key], key)
                out[key] = value
            }})
        }}
    })
    assert.equal(open, 0)
    return out
}
const generated = generate()
assert.equal(JSON.stringify(generate()), JSON.stringify(generated))
process.stdout.write(JSON.stringify({old:capture(before), current:capture(after), generated}))
