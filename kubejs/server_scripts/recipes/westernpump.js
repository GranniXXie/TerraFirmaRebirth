ServerEvents.recipes(event => {
    // Same industrial sheet gauge as the hose pulley (F032), not a forged double-ingot sheet.
    const pump = { id: 'westernpump:fuel_pump' }
    event.replaceInput(pump, 'create:brass_ingot', '#c:ingots/brass')
    event.replaceInput(pump, 'create:copper_sheet', '#kubejs:tfcr/industrial_plates/copper')
    event.replaceInput(pump, 'minecraft:dried_kelp_block', 'afc:rubber_bar')
})
