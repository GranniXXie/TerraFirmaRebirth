ServerEvents.recipes(event => {
    function swap(ids, from, to) {
        ids.forEach(id => event.replaceInput({ id: id }, from, to))
    }

    // 工业密封件沿用滑轮、加油机的橡胶条，不消耗群峦食品。按原格数替换。
    swap([
        'create_horns:crafting/bulb_horn',
        'simulatedhoses:flexible_auger_port',
        'simulatedhoses:fluid_quick_connect',
        'simulatedhoses:hose_coupler',
        'simulatedhoses:pressure_nozzle',
        'createpowertrain:physical_fluid_hose'
    ], 'minecraft:dried_kelp', 'afc:rubber_bar')

    // TFC 关闭了原版灯笼；石头、木棍已有 misc.js 全局适配。
    event.replaceInput({ id: 'maptablesable:markerblock' }, 'minecraft:lantern', '#tfc:lamps')
    // 赭金石切石只能在同族间转换。用凿平的本地岩石，保留黑羊毛和安山合金块。
    swap(['cablecars:rodelbahn', 'cablecars:rodelbahn_classic'], 'create:cut_ochrum', '#c:stones/smooth')

    // 只放宽装配用的同规格材料，不恢复锭块互拆或改冶炼产出。
    swap([
        'create_avionics:radar_mk1',
        'aeronautics_camera:camera',
        'aeronautics_camera:camera_linker'
    ], 'create:brass_ingot', '#c:ingots/brass')
    swap(['createpowertrain:copycat_physical_hose', 'synaxis:camera'], 'create:zinc_ingot', '#c:ingots/zinc')
    event.replaceInput({ id: 'create_avionics:hygrometer' }, 'minecraft:string', '#c:strings')

    // F032：工业板只收 Create / IE。现有 c:plates/copper 已等价，c:plates/iron 还含双锭锻铁薄板。
    const iron = '#kubejs:tfcr/industrial_plates/iron'
    swap(['create_avionics:radar_mk1', 'create_avionics:barometer'], 'create:copper_sheet', '#kubejs:tfcr/industrial_plates/copper')
    swap([
        'createpowertrain:physical_hose_winch',
        'createpowertrain:rope_hook',
        'createpowertrain:starter'
    ], 'create:iron_sheet', iron)
    swap([
        'create_horns:crafting/bike_bell',
        'create_horns:crafting/car_dual_horn',
        'create_horns:crafting/klaxon_horn',
        'create_horns:crafting/scooter_beep',
        'create_horns:mechanical_crafting/diesel_train_horn'
    ], '#c:plates/iron', iron)
    // 只换接头和两种夹具的板材，不重建带颜色组件和模组条件的配方。
    event.replaceInput({ mod: 'simulatedhoses', type: 'minecraft:crafting_shapeless' }, '#c:plates/iron', iron)

    // KubeJS Create 把 sequence 标为 other，外层 replaceInput 不会进入部署步骤。
    // 同 ID 保留原三轮工序，仅将第二步的板材收窄到 F032。
    const truck = 'create_horns:sequenced_assembly/truck_airhorn'
    const part = 'create_horns:incomplete_truck_airhorn'
    event.remove({ id: truck })
    event.custom({
        type: 'create:sequenced_assembly',
        ingredient: { item: 'create:fluid_tank' },
        transitional_item: { id: part },
        loops: 3,
        sequence: [
            { type: 'create:deploying', ingredients: [{ item: part }, { item: 'create:fluid_pipe' }], results: [{ id: part }] },
            { type: 'create:deploying', ingredients: [{ item: part }, { tag: iron.slice(1) }], results: [{ id: part }] },
            { type: 'create:pressing', ingredients: [{ item: part }], results: [{ id: part }] }
        ],
        results: [{ id: 'create_horns:truck_airhorn' }]
    }).id(truck)
})
