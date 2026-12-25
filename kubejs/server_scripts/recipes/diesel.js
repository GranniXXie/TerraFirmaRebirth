ServerEvents.recipes(event => {
    // EE's existing press recipe supplies IE plant oil; keep the IE refinery and
    // its saltpeter catalyst. The c: fluid tags still accept old CDG stocks.
    event.remove({ id: 'createdieselgenerators:compacting/plant_oil' })
    event.remove({ id: 'createdieselgenerators:mixing/biodiesel' })
    // IE already burns #c:biodiesel (including CDG) for the same 250 ticks.
    event.remove({ id: 'immersiveengineering:generator_fuel/createdieselgenerators_biodiesel' })
    // Ordinary heat splits the barrel in half. Superheat boosts throughput
    // and biases production towards heavy loads without multiplying oil.
    event.custom({
        type: 'createdieselgenerators:distillation',
        ingredients: [{ type: 'neoforge:tag', tag: 'c:crude_oil', amount: 100 }],
        results: [
            { id: 'createdieselgenerators:diesel', amount: 60 },
            { id: 'createdieselgenerators:gasoline', amount: 40 }
        ],
        processing_time: 40, heat_requirement: 'superheated'
    }).id('createdieselgenerators:distillation/superheated_crude_oil')

    // One CDG cutter input, one result: 3 EE wires per plate, as for 9 nuggets.
    // The IE cutter and Create saw still make 2 IE wires. See recipes/ie/ie.js.
    event.remove({ id: 'createdieselgenerators:compat/immersiveengineering/copper_wire' })

    // TFC supplies the clock, flint & steel and brass block. Use a local dressed
    // stone base and the same seals as Create; don't reopen vanilla bucket recipes.
    const cdg = { mod: 'createdieselgenerators' }
    event.replaceInput(cdg, 'minecraft:polished_blackstone_slab', 'tfc:rock/smooth/basalt_slab')
    event.replaceInput(cdg, 'minecraft:dried_kelp', 'afc:rubber_bar')

    // Both routes accept local aggregate. Pumping into a basin needs no iron bucket.
    const asphalt = { id: 'createdieselgenerators:crafting/asphalt_block' }
    event.replaceInput(asphalt, 'minecraft:sand', '#c:sands')
    event.replaceInput(asphalt, 'minecraft:gravel', '#c:gravels')

    // Use surplus threshed grain for industrial ethanol. Keep food and alcohol
    // recipes separate. Bulk processing is more efficient than a single basin.
    for (const process of ['basin_fermenting', 'bulk_fermenting']) {
        event.custom({
            type: 'createdieselgenerators:' + process,
            ingredients: [{ tag: 'c:foods/grain' }, { item: 'minecraft:bone_meal' }],
            results: [{ id: 'createdieselgenerators:ethanol', amount: process === 'bulk_fermenting' ? 160 : 80 }],
            processing_time: 400
        }).id('kubejs:' + process + '/grain_ethanol')
    }

    // F032: industrial plates, NOT the double-ingot forged sheets.
    const iron = '#kubejs:tfcr/industrial_plates/iron'
    event.replaceInput({ mod: 'createdieselgenerators', type: 'minecraft:crafting_shaped' }, '#c:plates/iron', iron)
    event.replaceInput({ id: 'createdieselgenerators:mechanical_crafting/pumpjack_crank' }, '#c:plates/iron', iron)
    event.replaceInput({ mod: 'aeronautical_diesel' }, 'create:iron_sheet', iron)
})
