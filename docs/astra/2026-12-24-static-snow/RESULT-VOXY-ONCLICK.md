# VOXY-ONCLICK · 首章远景开关与 Region$Point 日志配置

**交付状态：** 基线 `9275494`，分支 `astra/voxy-onclick-20261224`。脚本、四语提示、手册和日志 XML 已做静态验证。未启动 Minecraft，未改实例、官服、真实 `config/ftbquests/` 或 `config/voxy-config.json`。**合并后还需安装任务；日志 XML 也不自动生效，尤其要检查 FML 二次加载。**

## 合并后安装

备份任务书，在其它任务和语言分支合并后，从仓库根目录运行：

```bash
python -X utf8 docs/astra/2026-12-24-static-snow/tools/apply-voxy-quest.py
```

- [安装器](tools/apply-voxy-quest.py) 内含四语补丁，也接受 `--quests-dir` 指向 `ftbquests` 或其 `quests` 子目录。先解析、校验预期结果，再写有差异的文件，最后回读自检。章节或 ID 冲突时不要强行覆盖。
- FTB Quests 2101.1.42 的 `QuestScreen` 在没有恢复旧浏览位置时取 `getFirstVisibleChapter`。默认空组在 `chapter_groups.snbt` 三组之前。按组、`order_index`、中文标题、文件名和可见勾选任务核对，基线首章是 **玩前须知** `67F400134F02AEF7.snbt`（`group: ""`、序号 0），原 9 个勾选节点，x = −4…20，y = 0 或 3。安装器没写死章节 ID。旧玩家可能仍回到上次浏览的章节。
- 在初始原点上方空位 **(0, −3)** 放 `minecraft:spyglass`，尺寸 2，按已有尺寸避让。任务 `6A11B10000000C01`、子项 `6A11B11000000C01`，基线全库未占用。可选、无依赖、无奖励，勾选只标记已读，不触发开关。四语写入 `quest.<ID>.title`、`quest.<ID>.quest_desc` 和 `task.<ID>.title`。其它键不改。
- **交语言批次复核：** 基线四语的 `quest.1DFA57F00DCEED01.quest_desc`（低配指南）和 `quest.4097F05E5EEADD26.quest_desc`（远景演示）还称默认开启。安装器如仍看到此说法会打印 WARNING，不会重写这些键。发布前请语言合并者分别改为“低配建议保持默认关闭”和“Voxy 默认关闭，可从玩前须知的望远镜任务按需开启”，保留演示图。
- 合并结果需同步到提供任务书的服务端和单人实例；两端部署对应 KubeJS 脚本，客户端带上 `kubejs/assets/kubejs/lang/` 及群峦手册四语 `pack_changes.json`。手册只在 `1.1.0release` 首页面增加指路。分发的默认值是 `enabled=false`、`enable_rendering=true`、`section_render_distance=32.125`。不会通过进服覆盖旧玩家的本机选择。

## 调用链与权限

1. `TextUtils.parseRawText` 把 SNBT 字符串解码后的 JSON 交给组件解析器。`QuestDescriptionTextField` 对普通 `run_command` 交给 `Screen.handleComponentClicked` → `sendUnsignedCommand`。绿色文字执行 `/tfcrvoxy`，红色文字执行 `/tfcrvoxy off`，不是 OP 奖励命令。
2. [服务端](../../../kubejs/server_scripts/event/voxy_command.js)用 `ServerEvents.commandRegistry` 和 Brigadier 字面量注册。无参数等于 `on`，另有 `off`、`toggle`，无 OP 门槛、无目标参数。`ctx.getSource().getPlayer()` 为空就返回 0。只向执行者 `sendData('tfcr_voxy', CompoundTag{action})` 和 `tell` 请求反馈；不加载客户端类，不广播，不在服务器写 Voxy 配置。
3. KubeJS 2101.7.2-build.381 实现位于 `ServerPlayerKJS.kjs$sendData(String, CompoundTag)` → `safeSendToPlayer`（需 `serverOnly=false`，本包如此）→ `SendDataFromServerPayload.handle` 的 `enqueueWork` → `KubeJSClient.handleDataFromServerPacket`。在[客户端](../../../kubejs/client_scripts/voxy_toggle.js)由 `NetworkEvents.dataReceived('tfcr_voxy', …)` 读 `NetworkKubeEvent.getData().getString('action')`，只接受三种动作。只有本机读取堆上限，不上传设备信息。该通道信任提供脚本的服务器，不是客户端对点击来源的认证。
4. 复核 Voxy 0.2.16-beta、Roxy 0.4.2.1：`/voxy reload` 在没有实例时拒绝执行。`VoxyCommon.isAvailable()` 表示工厂可用，`createInstance()` 在无工厂时返回、已有实例时抛异常，不自己判断 `enabled`。脚本先检查可用性，已开时只提示；从关到开只设 `CONFIG.enabled` 和 `enableRendering` 为真并调用 `save()`，不改距离或采集。`save()` 内部捕获写盘 IOException，持久化还要检查本机文件及 `Failed to write config file` 日志。
5. `MixinLevelRenderer` 的 `voxy$getRenderSystem()` 只读现有对象，改布尔值不保证自动创建。参照 `VoxyConfigMenu`，仅在有世界且 `ClientSessionEvents.inSession` 时补空实例；检查 `isRenderingEnabled()`，调用 Voxy 自己的 `IrisUtil.reload()`（按光影状态处理），然后仅对仍为空的主渲染器调用 `voxy$createRenderer()`，再检查结果。关闭先设 `enabled=false`、保存，按 `voxy$shutdownRenderer()` → `shutdownInstance()` 顺序释放，再按需刷新光影。不承诺当帧出画面。未就绪提示重进存档、重连或重启；异常有日志与手动路径提示。

**无命令路径：** 若服务器未同步、命令未知或没反应，按 Esc → 选项 → 视频设置 → **Voxy → General → Enable Voxy**，应用更改。Sodium 注册名 `Voxy`，JAR 英文键为 `voxy.config.general` / `voxy.config.general.enabled`；`Rendering` 页有 `Voxy Rendering` 和 `Render distance`。硬件或驱动等使工厂不可用时菜单也可能不注册，先查驱动、模组和日志，勿强制启用。

**性能提醒：** 远景增加堆、显存和 CPU/GPU 负担，建议给整合包至少 8 GB 堆，整机 16 GB 建议先保持关闭，调整后重启观察。先关光影试用，卡顿时可点关闭或降低 Voxy 渲染距离。build.381 的 `kubejs.classfilter.txt` 禁止直接加载 `java.lang.Runtime`，故用包内 AllTheLeaks 1.1.12 的公开 `MemoryMonitor$Statistics.getMaxMemoryInMb()`；`javap` 确认值为 `Runtime.getRuntime().maxMemory()/1024/1024`。每次由关转开给出约值，低于 6144 MiB 红字强警告溢出风险但不拦截，读不到则提示检查启动器。不是物理内存或显存检测。所有聊天提示使用 `Text.translate`。

## ST-01 补项：日志 XML 与实测限制

[config/tfcr/log4j2-tfcr.xml](../../../config/tfcr/log4j2-tfcr.xml) 随 `config/` 同步至 `<版本目录>/config/tfcr/log4j2-tfcr.xml`。本机 libraries 无散装匹配 XML，采用实际 `net/neoforged/fancymodloader/loader/4.0.45/loader-4.0.45.jar!/log4j2.xml`。保留 TerminalConsole 彩色布局、ServerGuiConsole、两个 RollingRandomAccessFile（`logs/latest.log` 按日和启动归档，`logs/debug.log` 按启动和 200 MB 滚动）、标记过滤、原 Logger 和 Root。仅增加 `net.dries007.tfc.world.region.Region$Point` 的 INFO、additivity=true 与指定 RegexFilter，匹配 DENY，其余 NEUTRAL。`$` 原样保留。来源为 Eratosthenes 4.0.1 `PointMixin`，不是关闭全局 INFO。

1. 在 PCL2 **版本设置 → 高级 → 自定义 Java 参数/启动参数**（JVM 参数，不是游戏参数）加 `-Dlog4j.configurationFile=<该文件绝对路径>`，含空格整体加引号，例如 `"-Dlog4j.configurationFile=E:/TFCR2 1.1/.minecraft/versions/tfcr211/config/tfcr/log4j2-tfcr.xml"`，沙盒换为自身路径。不要改共享 Mojang XML。版本 JSON 也传同名参数，核对自定义值是唯一或最后一个；临时 `JAVA_TOOL_OPTIONS` 可能被后续参数覆盖。
2. **不能据此断言游戏阶段生效。** 当前 `forgeclient` 的 FML 4.0.45 `CommonClientLaunchHandler.isProduction()` 返回真；`CommonLaunchHandler.preLaunch()` 在生产分支直接 `overwriteLoggingConfiguration()`，从 `fml_loader` 取内置 XML 并 `Configurator.reconfigure`。即使早期 JVM 参数有效也会被重配，单改为 `log4j2.configurationFile` 也不能阻止此分支。
3. 沙盒可临时加 `-Dlog4j2.debug=true` 查最后使用的配置源，诊断后去掉。若被覆盖，可在主菜单阶段、进档前，**仅在已有本机 JMX 可用时**用 JDK JConsole 本地连接沙盒 JVM，在 `org.apache.logging.log4j2` 下找到实际 LoggerContext，核对 `ConfigLocationUri`，临时改为此 XML 的本地绝对路径再验（2.22.1 `LoggerContextAdmin.setConfigLocationUri` 支持文件）。不开放远程端口。这只是本次进程的验证方式；若需长期在生产启动后重载，须另行部署，未夹带到 Voxy 脚本中。
4. 相同世界副本、路线和气候预取条件做有无过滤的对照，先确认对照会触发。分别统计进档后 `latest.log`、`debug.log` 和控制台该 logger 三种 `canceled … at point`，目标归零；核对普通 INFO/WARN/ERROR、退出和第二次启动的 `.log.gz` 归档正常。回滚删除实例参数、重启。未实测归零。

## 验证与外部验收

- 两个 JS `node --check` 通过。Node 模拟命令和收包：四种调用、非玩家、非法动作、重复开启、顺序、6143/6144 MiB、未知内存、无会话、不可用和渲染异常均通过。非 Rhino / 游戏运行证据。
- 8 个 JSON 解析通过，旧键未覆盖，每语新增 11 个聊天键，参数一致，手册各 16 页。XML 经 ElementTree 解析，移除新增 Logger 后结构与模板相同；Python 正则三种样例命中，普通及近似消息不命中。
- `_tmp_v/` 副本安装两遍：首次只插入 1 章文件和 4 个语言文件，第二遍 0 写入，内容和修改时间相同。45 份 SNBT、2526 个唯一 ID、760 个任务、767 条依赖零悬空、四语各 1995 键一致；组件二次解析、坐标与无依赖检查通过。另用已有 `check-pack-harness.py` 的 `check_book()` 复核副本通过。
- 外部请用新档和旧档副本检查四语按钮、手册排版、无光影和有光影开关、重进后持久化；联机用两个非 OP 客户端验证只有执行者变化。另测未同步命令时的手动路径、重复开关、低内存提醒和 KubeJS / Voxy / Roxy 日志。不要把模拟结果当实机验收。
