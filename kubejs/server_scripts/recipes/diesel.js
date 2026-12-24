ServerEvents.recipes(event => {
    // EE's existing press recipe supplies IE plant oil; keep the IE refinery and
    // its saltpeter catalyst. The c: fluid tags still accept old CDG stocks.
    event.remove({ id: 'createdieselgenerators:compacting/plant_oil' })
    event.remove({ id: 'createdieselgenerators:mixing/biodiesel' })
    // IE already burns #c:biodiesel (including CDG) for the same 250 ticks.
    event.remove({ id: 'immersiveengineering:generator_fuel/createdieselgenerators_biodiesel' })
    // One CDG cutter input, one result: 3 EE wires per plate, as for 9 nuggets.
    // The IE cutter and Create saw still make 2 IE wires. See recipes/ie/ie.js.
    event.remove({ id: 'createdieselgenerators:compat/immersiveengineering/copper_wire' })

    // TFC supplies the clock, flint & steel and brass block. Use a local dressed
    // stone base and the same seals as Create; don't reopen vanilla bucket recipes.
    const cdg = { mod: 'createdieselgenerators' }
    event.replaceInput(cdg, 'minecraft:polished_blackstone_slab', 'tfc:rock/smooth/basalt_slab')
    event.replaceInput(cdg, 'minecraft:dried_kelp', 'afc:rubber_bar')

    // F032: industrial plates, NOT the double-ingot forged sheets.
    const iron = '#kubejs:tfcr/industrial_plates/iron'
    event.replaceInput({ mod: 'createdieselgenerators', type: 'minecraft:crafting_shaped' }, '#c:plates/iron', iron)
    event.replaceInput({ id: 'createdieselgenerators:mechanical_crafting/pumpjack_crank' }, '#c:plates/iron', iron)
    event.replaceInput({ mod: 'aeronautical_diesel' }, 'create:iron_sheet', iron)
})
