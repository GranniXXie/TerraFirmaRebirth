// #minecraft:logs also includes TFC fuel (stick bundles and dried cactus).
// Load-bearing cart parts need real timber; leave fuel tags and other recipes alone.
ServerEvents.tags('item', event => {
    event.add('aeronautics_harness:timbers', /^(tfc|afc|beneath):wood\/(stripped_)?(log|wood)\/.+/)
})

ServerEvents.recipes(event => {
    // misc.js already maps sticks to #c:rods/wooden. Keep the supplied TFC rim recipes.
    for (const part of ['cart_axle', 'hitch']) {
        event.replaceInput({ id: `aeronautics_harness:${part}` }, '#minecraft:logs', '#aeronautics_harness:timbers')
    }
})
