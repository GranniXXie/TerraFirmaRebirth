// Farmers TFC 2.1.8 / KTFCC 1.4.1 还自带同类配方。必须在 KJS 解析、校验原料之前修，
// 等到 ServerEvents.recipes 再改，hasNoItems() 就可能已经展开了整个注册表。
ServerEvents.generateData('last', event => {
    const PackLoader = Java.loadClass('net.neoforged.neoforge.resource.ResourcePackLoader')
    const PackType = Java.loadClass('net.minecraft.server.packs.PackType')
    const Resources = Java.loadClass('net.minecraft.server.packs.resources.MultiPackResourceManager')
    const recipes = Java.loadClass('net.minecraft.resources.FileToIdConverter').json('recipe')
    const lines = Java.loadClass('java.util.stream.Collectors').joining('\n')

    function simple(input) {
        return input && Object.keys(input).length === 1 &&
            (typeof input.item === 'string' || typeof input.tag === 'string')
    }

    function patch(recipe) {
        let count = 0
        function fix(input) {
            if (!input || input.type !== 'neoforge:intersection' || Object.keys(input).length !== 2 ||
                !Array.isArray(input.children) || input.children.length !== 2) return

            const index = input.children.findIndex(c => c && c.type === 'tfc:not_rotten')
            if (index < 0 || Object.keys(input.children[index]).length !== 1) return
            const base = input.children[1 - index]
            // 蘑菇饭、混合沙拉的 compound 是 OR；整体保留，不能拆成多个 AND 条件。
            if (!simple(base) && !(base && base.type === 'neoforge:compound' &&
                Array.isArray(base.children) && base.children.length && base.children.every(simple))) return

            input.type = 'tfc:and'
            input.children = [base, input.children[index]]
            count++
        }
        fix(recipe.ingredient)
        if (Array.isArray(recipe.ingredients)) recipe.ingredients.forEach(fix)
        if (recipe.key) Object.values(recipe.key).forEach(fix)
        return count
    }

    const sources = ['farmerstfc', 'ktfcc']
    sources.forEach(mod => {
        const source = PackLoader.getPackFor(mod)
        if (!source.isPresent()) return
        const pack = source.get().openPrimary(event.location())
        const resources = new Resources(PackType.SERVER_DATA, [pack])
        let changed = 0
        let local = 0
        try {
            recipes.listMatchingResources(resources).forEach((path, resource) => {
                const reader = resource.openAsReader()
                let text
                try {
                    text = String(reader.lines().collect(lines))
                } finally {
                    reader.close()
                }
                if (!text.includes('tfc:not_rotten')) return
                const recipe = JSON.parse(text)
                const count = patch(recipe)
                if (!count) return

                // build.381 的 after_mods 可能排在最后一个模组之前。last 同路径覆盖，
                // 优先保留本包 kubejs/data 的整份配方；后续 event.remove 仍然生效。
                const override = JsonIO.readJson(`kubejs/data/${path.namespace}/${path.path}`)
                event.json(path, override || recipe)
                if (override) local++
                else changed += count
            })
        } finally {
            resources.close()
        }
        console.info(`[F131] ${mod}: ${changed} ingredients fixed, ${local} local recipes kept`)
    })
})
