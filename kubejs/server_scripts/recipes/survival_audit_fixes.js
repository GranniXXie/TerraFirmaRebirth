// 1.1.0release 生存可制作配方收尾修补
// 依据 docs/astra/2026-12-24-static-snow/RESULT-SURVIVAL-RECIPE-AUDIT.md 的 B 级断点逐条核查后定点处理。
// 仅做本文件的新增脚本，不改动既有脚本；全部使用运行时 replaceInput / remove（不手写自定义标签 JSON）。
// 不恢复末地物品、不复活原版工作台/原版灯笼/末影之眼配方本体。

ServerEvents.recipes(event => {
    // 1. 蓝图桌（sable_schematic_api:blueprint_table）：原版 crafting_table 已被 TFC 恒假禁用
    //    沿用 computercraft.js / create.js 的既定惯例替换为 #tfc:workbenches（TFC 木工台等）
    event.replaceInput({ id: 'sable_schematic_api:blueprint_table' }, 'minecraft:crafting_table', '#tfc:workbenches')

    // 2. 酸甜末影珍珠（万花筒厨具 锅 / 柔性锅 两条）：仍硬要求已被清除的末影之眼
    //    沿用 ender_purge.js 既定惯例把末影之眼换成恶魂之泪，保留末影珍珠（猪灵以物易物可得）
    event.replaceInput({ id: 'kaleidoscope_cookery:pot/sweet_and_sour_ender_pearls' }, 'minecraft:ender_eye', 'minecraft:ghast_tear')
    event.replaceInput({ id: 'kaleidoscope_cookery:flex_pot/sweet_and_sour_ender_pearls' }, 'minecraft:ender_eye', 'minecraft:ghast_tear')

    // 3. AeroWorks 轮毂样式转换（wheel_module_from_styles）：仍要原版 dried_kelp
    //    原版干海带已被本包隐藏且统一走群峦体系，沿用 aerospace.js 等处的 afc:rubber_bar 橡胶条方案
    event.replaceInput({ id: 'aeroworks:wheel_module_from_styles' }, 'minecraft:dried_kelp', 'afc:rubber_bar')

    // 4. 酒馆黄色吊灯（yellow_pendant_lamp）：仍要原版 lantern（TFC 恒假且无任何战利品来源）
    //    沿用 pack_c3_adapt.js 地图标记块的 #tfc:lamps 灯标签方案
    event.replaceInput({ id: 'kaleidoscope_tavern:yellow_pendant_lamp' }, 'minecraft:lantern', '#tfc:lamps')

    // 5. 原版灵魂灯笼本身无任何获取来源（原版灯笼 0 掉落表、合成被 TFC 禁用，灵魂灯笼也不在包内战利品表中），
    //    移除这条永远点不亮的 haunting 转换残留，不直接放开灵魂灯获取。
    event.remove({ id: 'create:haunting/soul_lantern' })
})
