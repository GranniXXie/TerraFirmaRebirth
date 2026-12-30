// 只清理 JAR 标签中缺失的条目，不覆盖其它模组的贡献。按实际注册表判断，
// 避免日后装上兼容模组时误删已注册的方块或物品。
const st01QuarkFurniture = ['ancient', 'azalea', 'blossom'].flatMap(wood => [
    `kaleidoscope_cookery:kalc/quark/cook_stool_${wood}`,
    `kaleidoscope_cookery:kalc/quark/chair_${wood}`,
    `kaleidoscope_cookery:kalc/quark/table_${wood}`
])

ServerEvents.tags('block', event => {
    const blocks = Registry.of('minecraft:block')
    st01QuarkFurniture.forEach(id => {
        if (!blocks.contains(id)) event.remove('carryon:block_blacklist', id)
    })

    // tracks 1.0.6b2 的履带和驱动轮是物品；实际方块 tracks:track_mount 留在 safe_nbt。
    const parts = ['tracks:suspension_track', 'tracks:track_drive_wheel']
    parts.forEach(id => {
        if (!blocks.contains(id)) event.remove('create:safe_nbt', id)
    })
})

ServerEvents.tags('item', event => {
    const items = Registry.of('minecraft:item')
    st01QuarkFurniture.forEach(id => {
        if (!items.contains(id)) event.remove('kaleidoscope_cookery:cookery_mod_items', id)
    })

    // Wooden Cog 的 unburnable 是物品标签。当前版本直接使用 TFC 坩埚。
    if (!items.contains('woodencog:fireclay_crucible')) {
        event.remove('woodencog:unburnable', 'woodencog:fireclay_crucible')
        event.add('woodencog:unburnable', 'tfc:crucible')
    }
    // TFC 4.2.16 已把 tfc:ceramic/unfired_crucible 放在 unfired_pottery 中。
    if (!items.contains('woodencog:unfired_fireclay_crucible')) {
        event.remove('tfc:unfired_pottery', 'woodencog:unfired_fireclay_crucible')
    }
    if (!items.contains('touhou_little_maid:smart_slab_has_maid')) {
        event.remove('tfcsbu:forge_tools', 'touhou_little_maid:smart_slab_has_maid')
    }
})

// Ore Processing CE 1.0.1 引用了两个可选附属的流体。缺一个就会连木桶能盛的水一起丢掉。
ServerEvents.tags('fluid', event => {
    const fluids = Registry.of('minecraft:fluid')
    const optional = [
        'artisanal:hydrochloric_acid',
        'artisanal:nitric_acid',
        'artisanal:sulfuric_acid',
        'artisanal:aqua_regia',
        'artisanal:caustic_soda',
        'artisanal:hydrofluoric_acid',
        'artisanal:sulfurous_acid',
        'beneath_purgatory:molten_ancient_debris_gold',
        'beneath_purgatory:molten_netherite',
        'beneath_purgatory:gold_solution',
        'artisanal:ammonia_water',
        'artisanal:carbon_dioxide',
        'artisanal:caustic_potash'
    ]
    optional.forEach(id => {
        if (!fluids.contains(id)) event.remove('tfc:usable_in_barrel', id)
    })
})
