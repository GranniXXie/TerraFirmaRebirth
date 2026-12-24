// Patchouli opens the field guide supplied by TFC. Some addons and translations
// still link to entries from before the chapter split. Resolve only those links.
// Macros are local to this book. Exact command boundaries keep other URLs intact.
ClientEvents.loggedIn(() => {
    const Registry = Java.loadClass('vazkii.patchouli.common.book.BookRegistry')
    const Location = Java.loadClass('net.minecraft.resources.ResourceLocation')
    const book = Registry.INSTANCE.books.get(Location.parse('tfc:field_guide'))
    if (book == null) return
    const redirects = {
        "getting_started/size_and_weight": "core_mechanics/size_and_weight",
        "mechanics/advanced_building_materials#alabaster": "mechanics/advanced_building_materials#plaster",
        "mechanics/animal_husbandry": "food/animal_husbandry",
        "mechanics/anvils": "metalworking/anvils",
        "mechanics/aqueducts": "food/aqueducts",
        "mechanics/barrels": "crafting/barrels",
        "mechanics/bellows": "metalworking/bellows",
        "mechanics/blast_furnace": "metalworking/blast_furnace",
        "mechanics/bowls": "food/bowls",
        "mechanics/charcoal_forge": "metalworking/charcoal_forge",
        "mechanics/charcoal_pit": "metalworking/charcoal_pit",
        "mechanics/chisel": "metalworking/chisel",
        "mechanics/composter": "food/composter",
        "mechanics/crops": "food/crops",
        "mechanics/crucible": "metalworking/crucible",
        "mechanics/decay": "food/decay",
        "mechanics/farmland": "food/farmland",
        "mechanics/fertilizers": "food/fertilizers",
        "mechanics/fire_clay": "metalworking/fire_clay",
        "mechanics/firmalife": "firmalife/cheese",
        "mechanics/fishing": "food/fishing",
        "mechanics/flux": "metalworking/flux",
        "mechanics/glassworking": "crafting/glassworking",
        "mechanics/glassworking_applications": "crafting/glassworking_applications",
        "mechanics/grill": "food/grill",
        "mechanics/heating": "core_mechanics/heating",
        "mechanics/hydration": "food/hydration",
        "mechanics/lighting": "core_mechanics/lighting",
        "mechanics/panning": "getting_started/panning",
        "mechanics/pets": "food/pets",
        "mechanics/pot": "food/pot",
        "mechanics/prospecting": "metalworking/prospecting",
        "mechanics/quern": "crafting/quern",
        "mechanics/sandwiches": "food/sandwiches",
        "mechanics/sewing_table": "crafting/sewing_table",
        "mechanics/sluices": "metalworking/sluices",
        "mechanics/steel": "metalworking/steel",
        "mechanics/weaving": "crafting/weaving",
        "the_world/climate": "core_mechanics/climate"
    }
    // This version of Rhino can reuse a block-scoped const across loop iterations.
    // Give every pair its own call frame so the first destination cannot leak.
    function register(prefix, from, to) {
        book.macros.put(prefix + from + ')', prefix + to + ')')
        if (from.indexOf('#') < 0) book.macros.put(prefix + from + '#', prefix + to + '#')
    }
    Object.keys(redirects).forEach(function(from) {
        register('$(l:', from, redirects[from])
        register('$(l:tfc:', from, redirects[from])
    })
})
