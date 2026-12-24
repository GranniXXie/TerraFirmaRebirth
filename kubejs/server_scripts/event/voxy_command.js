// Only forward to the command source. Never load Voxy or change a config on the server.
const TfcrVoxyCommands = Java.loadClass('net.minecraft.commands.Commands')
const TfcrVoxyTag = Java.loadClass('net.minecraft.nbt.CompoundTag')

function tfcrVoxyRequest(ctx, action) {
    const player = ctx.getSource().getPlayer()
    if (!player) return 0

    const tag = new TfcrVoxyTag()
    tag.putString('action', action)
    player.sendData('tfcr_voxy', tag)
    player.tell(Text.gray(Text.translate('message.kubejs.voxy.request')))
    return 1
}

ServerEvents.commandRegistry(event => {
    // Literal arguments work with run_command, need no OP and cannot name another player.
    event.dispatcher.register(TfcrVoxyCommands.literal('tfcrvoxy')
        .executes(ctx => tfcrVoxyRequest(ctx, 'on'))
        .then(TfcrVoxyCommands.literal('on').executes(ctx => tfcrVoxyRequest(ctx, 'on')))
        .then(TfcrVoxyCommands.literal('off').executes(ctx => tfcrVoxyRequest(ctx, 'off')))
        .then(TfcrVoxyCommands.literal('toggle').executes(ctx => tfcrVoxyRequest(ctx, 'toggle'))))
})
