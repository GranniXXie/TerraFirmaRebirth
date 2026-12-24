// TFCR log4j 过滤落地：只屏蔽 TFC Region$Point 的 canceled (land|island|mountain) at point 刷屏。
// 背景：FML 4.0.45 在生产环境客户端 preLaunch 阶段会 overwriteLoggingConfiguration()，
// 从 fml_loader 内置 log4j2.xml 重新 Configurator.reconfigure，导致 JVM 参数 -Dlog4j.configurationFile 被覆盖。
// KubeJS 客户端脚本执行时 preLaunch 早已结束，这里用 Log4j 自带 ConfigurationFactory 重新加载
// <实例根>/config/tfcr/log4j2-tfcr.xml（模板与 FML 原版一致，仅多一条 Region$Point RegexFilter）。
// 单人存档的集成服务端与客户端共用同一个 LoggerContext，因此两端日志同时生效。

function tfcrReloadLog4jFilter() {
    try {
        var LogManager = Java.loadClass('org.apache.logging.log4j.LogManager')
        var ctx = LogManager.getContext(false)
        var mcDir = String(Java.loadClass('net.minecraft.client.Minecraft').getInstance().gameDirectory.toString()).replace(/\\/g, '/')
        var fileUri = 'file:///' + (mcDir + '/config/tfcr/log4j2-tfcr.xml').replace(/ /g, '%20')
        var uri = null
        try {
            uri = Java.loadClass('java.net.URI').create(fileUri)
        } catch (e1) {
            var cur = ctx.getConfigLocation()
            if (cur !== null) uri = cur.resolve(fileUri)
        }
        if (uri === null) {
            console.warn('[TFCR] log4j filter: cannot build file URI')
            return false
        }
        var factory = Java.loadClass('org.apache.logging.log4j.core.config.ConfigurationFactory').getInstance()
        var cfg = factory.getConfiguration(ctx, 'tfcr-log4j2', uri)
        if (cfg === null) {
            console.warn('[TFCR] log4j filter: ConfigurationFactory returned null for ' + fileUri)
            return false
        }
        ctx.reconfigure(cfg)
        console.info('[TFCR] log4j2-tfcr.xml reloaded (Region$Point spam filter active): ' + fileUri)
        return true
    } catch (e) {
        console.error('[TFCR] log4j filter reload failed: ' + e)
        return false
    }
}

tfcrReloadLog4jFilter()

var tfcrLog4jTick = 0
ClientEvents.tick(event => {
    if (tfcrLog4jTick < 60) {
        tfcrLog4jTick++
        if (tfcrLog4jTick === 40) tfcrReloadLog4jFilter()
    }
})
