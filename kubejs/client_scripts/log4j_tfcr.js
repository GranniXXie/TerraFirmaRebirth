// TFCR log4j 过滤落地：只屏蔽 TFC Region.Point 的 canceled (land|island|mountain) at point 刷屏。
// FML 4.0.45 生产启动会覆盖 log4j 配置，JVM 参数 -Dlog4j.configurationFile 在 preLaunch 被内置配置覆盖。
// 这里直接通过 Region$Point 自己的 Logger.getContext() 拿到它真正绑定的 LoggerContext，
// 再用 Log4j 自带 ConfigurationFactory 重载包内 config/tfcr/log4j2-tfcr.xml（全局 RegexFilter，additivity 也绕不过）。
// 单人存档的集成服务端与客户端共用同一个 LoggerContext；该上下文也是客户端/模组日志所在上下文。

function tfcrReloadLog4jFilter() {
    try {
        var LogManager = Java.loadClass('org.apache.logging.log4j.LogManager')
        var tfcLogger = LogManager.getLogger('net.dries007.tfc.world.region.Region$Point')
        var ctx = tfcLogger.getContext()
        if (ctx === null) {
            console.warn('[TFCR] log4j filter: Region.Point logger context is null')
            return false
        }
        var baseDir = Java.loadClass('net.minecraft.client.Minecraft').getInstance().gameDirectory
        var uri = baseDir.toURI().resolve('config/tfcr/log4j2-tfcr.xml')
        var factory = Java.loadClass('org.apache.logging.log4j.core.config.ConfigurationFactory').getInstance()
        var cfg = factory.getConfiguration(ctx, 'tfcr-log4j2', uri)
        if (cfg === null) {
            console.warn('[TFCR] log4j filter: ConfigurationFactory returned null for ' + uri)
            return false
        }
        ctx.reconfigure(cfg)
        var f = ctx.getConfiguration().getFilter()
        console.info('[TFCR] log4j2-tfcr.xml reloaded on Region.Point context; globalFilter=' + String(f))
        return f !== null
    } catch (e) {
        console.error('[TFCR] log4j filter reload failed: ' + e)
        return false
    }
}

tfcrReloadLog4jFilter()

var tfcrLog4jTick = 0
ClientEvents.tick(event => {
    if (tfcrLog4jTick < 30) {
        tfcrLog4jTick++
        if (tfcrLog4jTick === 30) tfcrReloadLog4jFilter()
    }
})
