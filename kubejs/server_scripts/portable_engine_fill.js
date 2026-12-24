// Fill only. PELF validates via its fluid data maps (super first). Its tick,
// guarded by tfcr-fixes 1.7.14, is the sole consumer of this 1000 mB tank.
// No delayed ignition, coordinate polling, or second table of fuel values.
BlockEvents.rightClicked(event => {
    const { block, item, player, hand, level } = event
    if (level.isClientSide() || !/^simulated:[a-z_]+_portable_engine$/.test(block.id)) return
    if (item.getCount() !== 1 || !['tfc:wooden_bucket', 'tfc:metal/bucket/red_steel', 'tfc:metal/bucket/blue_steel'].includes(String(item.id))) return

    // Only TFC's single, stack-backed bucket handler. Never reconstruct a
    // container by its ID: a fuel bucket item can itself be the filled variant.
    const cap = Java.loadClass('net.neoforged.neoforge.capabilities.Capabilities$FluidHandler')
    const action = Java.loadClass('net.neoforged.neoforge.fluids.capability.IFluidHandler$FluidAction')
    const bucket = item.copy().getCapability(cap.ITEM)
    const engine = block.entity
    if (!bucket || !engine) return
    const fuel = bucket.drain(1000, action.EXECUTE) // drain the copy, not the player's hand
    const tank = engine.crb_getLavaTank()
    if (fuel.getAmount() !== 1000 || !tank.isFluidValid(fuel)) return

    if (tank.fill(fuel, action.SIMULATE) !== 1000) {
        player.sendSystemMessage(Text.translate('message.kubejs.portable_engine.full'))
    } else if (tank.fill(fuel, action.EXECUTE) === 1000) {
        if (!player.isCreative()) player.setItemInHand(hand, bucket.getContainer())
        engine.notifyUpdate()
        player.sendSystemMessage(Text.translate('message.kubejs.portable_engine.filled'))
    }
    event.cancel()
})
