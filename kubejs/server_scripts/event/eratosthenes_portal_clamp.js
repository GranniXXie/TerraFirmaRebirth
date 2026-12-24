// 仅保护跨维返回主世界。主世界内的经线绕行和极区回推由 Eratosthenes 处理。
// 保留原有投影保护范围；不要用这个值设置原版或 World Border 的边界。
const portalClampLimit = 19500
const portalClampInFlight = new Set()
const PortalClampPlayer = Java.loadClass('net.minecraft.server.level.ServerPlayer')
const PortalClampPos = Java.loadClass('net.minecraft.core.BlockPos')
const portalClampSurface = Java.loadClass('net.minecraft.world.level.levelgen.Heightmap$Types').WORLD_SURFACE
const portalClampLava = Java.loadClass('net.minecraft.tags.FluidTags').LAVA

function clampPortalReturn(event) {
    const player = event.getEntity()
    if (!(player instanceof PortalClampPlayer) || String(event.getDimension().location()) !== 'minecraft:overworld') return
    const uuid = String(player.getStringUuid())
    if (portalClampInFlight.has(uuid)) return

    // LevelKJS.getDimension() 已是 ResourceLocation，不是 ResourceKey。
    const from = String(player.serverLevel().getDimension())
    if (from === 'minecraft:overworld') return
    const scale = from === 'minecraft:the_nether' ? 8 : 1
    const tx = player.getX() * scale
    const tz = player.getZ() * scale
    if (Math.abs(tx) <= portalClampLimit && Math.abs(tz) <= portalClampLimit) return

    event.setCanceled(true)
    const level = player.getServer().overworld()
    const x = Math.max(-portalClampLimit, Math.min(portalClampLimit, Math.round(tx)))
    const z = Math.max(-portalClampLimit, Math.min(portalClampLimit, Math.round(tz)))
    const column = new PortalClampPos(x, 0, z)
    if (!level.getWorldBorder().isWithinBounds(column)) {
        player.sendSystemMessage(Text.translate('message.kubejs.portal_clamp.blocked'))
        return
    }

    // 未加载列的高度查询可能返回世界底部。只加载目标区块，不从固定 Y 向下猜地面。
    level.getChunkAt(column)
    const feet = level.getHeightmapPos(portalClampSurface, column)
    if (feet.getY() <= level.getMinBuildHeight() || level.isOutsideBuildHeight(feet.above()) ||
        !level.isEmptyBlock(feet) || !level.isEmptyBlock(feet.above()) || level.getFluidState(feet.below()).is(portalClampLava)) {
        player.sendSystemMessage(Text.translate('message.kubejs.portal_clamp.blocked'))
        return
    }

    // teleportToLevel 内部的 changeDimension 会同步再发一次该事件。只放行本次重入。
    portalClampInFlight.add(uuid)
    try {
        player.teleportToLevel(level, x + 0.5, feet.getY(), z + 0.5, player.getYaw(), player.getPitch())
        if (String(player.serverLevel().getDimension()) === 'minecraft:overworld') {
            player.sendSystemMessage(Text.translate('message.kubejs.portal_clamp.redirected'))
        }
    } finally {
        portalClampInFlight.delete(uuid)
    }
}

NativeEvents.onEvent('net.neoforged.neoforge.event.entity.EntityTravelToDimensionEvent', event => {
    try {
        clampPortalReturn(event)
    } catch (e) {
        console.error('[eratosthenes_portal_clamp] ' + e)
    }
})
