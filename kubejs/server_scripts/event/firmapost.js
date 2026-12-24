// FirmaPost 1.0.0 validates each occupied cargo slot before charging stationery
// or clearing the container. Only veto; never override the mod's own bans.
FirmaPostEvents.itemCheck(event => {
    if (!event.isAllowed()) return
    const stack = event.getItem()
    const documents = ['minecraft:paper', 'minecraft:writable_book', 'minecraft:written_book', 'minecraft:filled_map']
    if (stack.getCount() !== 1 || !documents.includes(String(stack.id))) {
        event.setAllowed(false)
    }
})
