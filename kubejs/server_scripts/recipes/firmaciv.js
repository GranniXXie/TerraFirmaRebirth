// Keep salvage recipes for boats from existing worlds. Never remove by a broad /boat/ regex:
// FirmaCiv displays real hull assembly recipes in JEI/EMI.
ServerEvents.recipes(function(event) {
    event.remove({ output: '#tfcr:simple_boats' })
})
