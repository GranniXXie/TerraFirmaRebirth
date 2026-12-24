ServerEvents.recipes(event => {
    // Keep the three-rod pole blank and the separate rigging step. Depending on
    // pack order vanilla's ID is either disabled by TFC or wastes two strings.
    event.remove({ id: 'minecraft:fishing_rod' })
    // The addon's two stick recipes already avoid the retired vanilla rod.
    event.remove({ id: 'minecraft:carrot_on_a_stick' })
    event.remove({ id: 'minecraft:warped_fungus_on_a_stick' })
    event.replaceInput({ id: 'handson_tfc_fishing:carrot_on_a_stick' }, 'minecraft:carrot', notRotten('tfc:food/carrot'))
})
