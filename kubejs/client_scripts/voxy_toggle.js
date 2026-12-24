// KubeJS build.381 blocks java.lang.Runtime. AllTheLeaks exposes the same
// Runtime.getRuntime().maxMemory() / 1024 / 1024 through its public read-only API.
function tfcrVoxyMemoryHint(player) {
    var mib = 0
    try {
        var stats = Java.loadClass('dev.uncandango.alltheleaks.feature.common.mods.minecraft.MemoryMonitor$Statistics')
        mib = Number(stats.getMaxMemoryInMb())
    } catch (err) {
        console.warn('[tfcr_voxy] Heap size unavailable: ' + err)
    }

    if (mib > 0) {
        var gb = String(Math.floor(mib * 10 / 1024) / 10)
        if (mib < 6 * 1024) {
            player.tell(Text.red(Text.translate('message.kubejs.voxy.heap_low', gb)))
        } else {
            player.tell(Text.yellow(Text.translate('message.kubejs.voxy.heap', gb)))
        }
    } else {
        player.tell(Text.yellow(Text.translate('message.kubejs.voxy.heap_unknown')))
    }
    player.tell(Text.translate('message.kubejs.voxy.advice'))
}

function tfcrVoxyStart(common, config) {
    // Match VoxyConfigMenu: never create an instance between client sessions.
    if (!Client.level || !Java.loadClass('me.cortex.voxy.client.ClientSessionEvents').inSession) return false
    if (common.getInstance() == null) common.createInstance()
    if (common.getInstance() == null || !config.isRenderingEnabled()) return false

    // A shader reload may itself create the renderer. Neither factory permits duplicates.
    Java.loadClass('me.cortex.voxy.client.core.util.IrisUtil').reload()
    const renderer = Client.levelRenderer
    if (!renderer) return false
    if (renderer.voxy$getRenderSystem() == null) renderer.voxy$createRenderer()
    return renderer.voxy$getRenderSystem() != null
}

// SendDataFromServerPayload already uses enqueueWork on the client thread.
NetworkEvents.dataReceived('tfcr_voxy', event => {
    try {
        // Rhino callback scope already exposes 'player'; naming a local const 'player' throws redeclaration.
        var vp = event.getPlayer()
        if (!vp) return
        var action = String(event.getData().getString('action'))
        if (action !== 'on' && action !== 'off' && action !== 'toggle') return

        var common = Java.loadClass('me.cortex.voxy.commonImpl.VoxyCommon')
        if (!common.isAvailable()) {
            vp.tell(Text.red(Text.translate('message.kubejs.voxy.unavailable')))
            return
        }
        var config = Java.loadClass('me.cortex.voxy.client.config.VoxyConfig').CONFIG
        var wasEnabled = config.enabled
        var enable = action === 'on' || (action === 'toggle' && !wasEnabled)
        if (enable && wasEnabled) {
            vp.tell(Text.translate('message.kubejs.voxy.already_on'))
            return
        }

        if (enable) {
            tfcrVoxyMemoryHint(vp)
            config.enabled = true
            config.enableRendering = true
            config.save()
            if (tfcrVoxyStart(common, config)) {
                vp.tell(Text.green(Text.translate('message.kubejs.voxy.on')))
            } else {
                vp.tell(Text.yellow(Text.translate('message.kubejs.voxy.pending')))
            }
        } else {
            config.enabled = false
            config.save()
            // Release the renderer before its world engine, as in Voxy's settings menu.
            if (Client.levelRenderer) Client.levelRenderer.voxy$shutdownRenderer()
            common.shutdownInstance()
            if (wasEnabled) Java.loadClass('me.cortex.voxy.client.core.util.IrisUtil').reload()
            vp.tell(Text.translate('message.kubejs.voxy.off'))
        }
    } catch (err) {
        console.warn('[tfcr_voxy] Toggle failed: ' + err)
        try {
            if (Client.player) Client.player.tell(Text.red(Text.translate('message.kubejs.voxy.failed')))
        } catch (chatError) {
            console.warn('[tfcr_voxy] Could not display feedback: ' + chatError)
        }
    }
})
