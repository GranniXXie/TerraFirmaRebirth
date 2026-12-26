// EMI 先收集所有 remove 规则，进存档时再逐条套到物品栏上。
// 一次交给 KubeJS 一组完整 ID。不要按每件半成品注册一个过滤器。
RecipeViewerEvents.removeEntries('item', event => {
    const entries = [
        'minecraft:water_bucket',
        'minecraft:milk_bucket',
        'minecraft:lava_bucket',
        'minecraft:powder_snow_bucket',
        'electroenergetics:transformer_oil_bucket'
    ]
    const items = Java.loadClass('net.minecraft.core.registries.BuiltInRegistries').ITEM
    const before = entries.length
    items.forEach(item => {
        const id = String(items.getKey(item))
        if (id.indexOf('woodencog:') === 0 && id.indexOf('unfinished') !== -1) {
            entries.push(id)
        }
    })
    event.remove(entries)
    console.log('[TFCR] woodencog unfinished entries hidden: ' + (entries.length - before))
})
