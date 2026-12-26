// TFC sheets cost two ingots. A Create or IE plate costs one.
// A separate cutting recipe keeps tag-based recycling and press outputs unambiguous.
ServerEvents.recipes(event => {
    const metals = [
        ['gold', 'create:golden_sheet', true],
        ['copper', 'create:copper_sheet', true],
        ['brass', 'create:brass_sheet', false],
        ['wrought_iron', 'create:iron_sheet', false],
        ['steel', 'immersiveengineering:plate_steel', false],
        ['silver', 'immersiveengineering:plate_silver', true],
        ['nickel', 'immersiveengineering:plate_nickel', true]
    ]
    metals.forEach(entry => {
        const metal = entry[0]
        const sheet = 'tfc:metal/sheet/' + metal
        let material = { item: sheet }
        if (entry[2]) {
            material = {
                type: 'neoforge:difference',
                base: { item: sheet },
                subtracted: {
                    type: 'neoforge:components', items: sheet,
                    components: { 'tfc_alloy_ext:inferior_origin': { base_metal: metal } }
                }
            }
        }
        event.custom({
            type: 'tfc:advanced_shapeless_crafting',
            ingredients: [
                { item: 'immersiveengineering:wirecutter' },
                { type: 'tfc:and', children: [material, { type: 'tfc:heat', max: 0.001 }] }
            ],
            primary_ingredient: { item: 'immersiveengineering:wirecutter' },
            remainder: { modifiers: [{ type: 'tfc:damage_crafting_remainder' }] },
            result: { id: entry[1], count: 2 }
        }).id(metal === 'brass' || metal === 'copper' ? 'kubejs:' + metal + '_sheet' : 'kubejs:cut_sheet/' + metal)
    })
    // c:plates/iron also accepts a two-ingot sheet as input in this pack.
    // The press must never select that sheet as a one-ingot output.
    event.remove({ id: 'immersiveengineering:metalpress/plate_iron' })
    event.custom({
        type: 'immersiveengineering:metal_press',
        input: { tag: 'c:ingots/iron' },
        mold: 'immersiveengineering:mold_plate',
        energy: 2400,
        result: { id: 'immersiveengineering:plate_iron' }
    }).id('kubejs:metalpress/single_iron_plate')
})
