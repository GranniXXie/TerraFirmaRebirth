// Rocketnautics 26.12.310 uses four literals in SputnikBlock.appendHoverText.
// Only dispatch the dynamic handler for this block, not every hovered stack.
ItemEvents.modifyTooltips(event => {
    event.modify('rocketnautics:sputnik', tooltip => tooltip.dynamic('tfcr_sputnik'))
})

ItemEvents.dynamicTooltips('tfcr_sputnik', event => {
    const lines = event.lines
    for (let i = 0; i < lines.size(); i++) {
        // No fixed indices: keep the item name, Ponder, extra mod info and advanced lines.
        switch (String(lines.get(i).getString())) {
            case 'The brain of your spacecraft.':
                lines.set(i, Text.gray(Text.translate('tooltip.tfcr.sputnik.brain')))
                break
            case 'Runs a Lua node graph every tick — read sensors,':
                lines.set(i, Text.darkGray(Text.translate('tooltip.tfcr.sputnik.graph')))
                break
            case 'control thrusters, send radio packets and more.':
                lines.set(i, Text.darkGray(Text.translate('tooltip.tfcr.sputnik.controls')))
                break
            case 'Right-click to open the node editor.':
                lines.set(i, Text.aqua(Text.translate('tooltip.tfcr.sputnik.editor')))
                break
        }
    }
})
