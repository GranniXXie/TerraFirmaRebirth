// Fill gaps in Wooden Cog 1.2.18 from the same TFC items, below mod and player resources.
// Only the 240 registered forms with no packaged model are generated.
ClientEvents.generateAssets('before_mods', event => {
  function metalPart(shape, metal) {
    const id = 'metal/' + shape + '/' + metal
    event.json('woodencog:models/item/' + id + '/unfinished', { parent: 'tfc:item/' + id })
  }
  const tools = 'axe boots chestplate chisel fishing_rod greaves hammer helmet hoe horse_armor javelin knife mace pickaxe propick saw scythe shears shovel sword'.split(' ')
  const grades = 'bismuth_bronze black_bronze black_steel blue_steel bronze copper red_steel steel wrought_iron'.split(' ')
  const sheets = 'bismuth bismuth_bronze black_bronze black_steel blue_steel brass bronze cast_iron copper gold nickel red_steel rose_gold silver steel sterling_silver tin wrought_iron zinc'.split(' ')
  const ingots = 'bismuth bismuth_bronze black_bronze brass bronze cast_iron copper gold high_carbon_black_steel high_carbon_blue_steel high_carbon_red_steel nickel pig_iron rose_gold silver sterling_silver tin unknown weak_blue_steel weak_red_steel weak_steel zinc'.split(' ')

  tools.forEach(shape => grades.forEach(metal => metalPart(shape, metal)))
  sheets.forEach(metal => {
    metalPart('double_ingot', metal)
    metalPart('double_sheet', metal)
  })
  ingots.forEach(metal => metalPart('ingot', metal))

  event.json('create:models/block/belt', { parent: 'create:block/belt/particle' })
  event.json('electroenergetics:models/block/duplex_wire_segment', { parent: 'electroenergetics:block/bundled_wire_segment' })
  event.json('xercamusic:models/item/harp_mc', { parent: 'xercamusic:item/lyre' })

  // Liquid renderers supply the mesh. Every level still needs a particle model.
  function liquid(ns, path, sprite) {
    const particle = 'block/tfcr_particle/' + path
    event.json(ns + ':models/' + particle, { textures: { particle: ns + ':' + sprite } })
    event.json(ns + ':blockstates/' + path, { variants: { '': { model: ns + ':' + particle } } })
  }
  liquid('cold_sweat', 'slush', 'block/slush_still')
  liquid('rnr', 'fluid/concrete', 'block/concrete')
  for (const color of ['purple', 'red', 'white', 'green']) {
    liquid('kaleidoscopetfctavern', color + '_grape_juice', 'block/' + color + '_grape_juice_still')
  }
  for (const metal of ['andesite_alloy', 'magmatite']) {
    liquid('tfc_aeronautics', 'fluid/molten_' + metal, 'fluid/molten_' + metal)
  }
  event.json('tfc_alloy_ext:blockstates/metal/solder', { variants: { '': { model: 'tfc:block/fluid/metal/copper' } } })
})
