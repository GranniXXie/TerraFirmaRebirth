// 农作物统一使用 tfc_ie_addon 原配方。tfc_cloche 已为沃土减半耗时。
// 只补原配方没有覆盖沃土的竹子和工业大麻，避免同一输入随机命中另一组时间与产物。
ServerEvents.recipes(event => {
    const rich_soil = 'farmersdelight:rich_soil'
    const preId = 'immersiveengineering:cloche/'

    function cloche(results, input, soil, time, renderBlockId, renderType) {
        return event.custom(cloche_json(results, input, soil, time, renderBlockId, renderType))
    }

    cloche("3x minecraft:bamboo", "minecraft:bamboo", rich_soil, 200, "minecraft:bamboo", "stacking")
    .id(preId + 'bamboo')

    cloche(["2x immersiveengineering:hemp_fiber", "immersiveengineering:seed"], "immersiveengineering:seed", rich_soil, 4000, "immersiveengineering:hemp")
    .id(preId + 'hemp')
})
