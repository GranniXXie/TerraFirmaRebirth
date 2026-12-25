// Some integrations ship self-drops even when neither the block nor the item was registered.
// Resolve those tables to empty ones only while both registry keys are absent.
ServerEvents.generateData('last', event => {
  const Registry = Java.loadClass('net.minecraft.core.registries.BuiltInRegistries')
  const Location = Java.loadClass('net.minecraft.resources.ResourceLocation')
  function optional(namespace, name) {
    const id = Location.fromNamespaceAndPath(namespace, name)
    if (Registry.BLOCK.containsKey(id) || Registry.ITEM.containsKey(id)) return
    event.json(namespace + ':loot_table/blocks/' + name, { type: 'minecraft:block', pools: [] })
  }

  const colors = 'amber aqua beige coral forest ginger indigo maroon mint navy olive rose slate tan teal verdant'
  colors.split(' ').forEach(color => optional('create_connected', 'dye_depot_' + color + '_fan_dyeing_catalyst'))
  optional('createdieselgenerators', 'andesite_girder_strut')
})
