# KIMI 接手笔记 · TFCR2 1.1（2026-12-23 23:15）

> 本文件由 Kimi 只读排查后整理，存放于用户指定的临时/工作目录 `E:\TFCR2 1.1\KIMI`。
> 本轮未调用 GPT API，未修改任何模组、配置、KubeJS 脚本或存档。

## 0. 用户给定的工作规则

- 项目工作目录：`E:\TFCR2 1.1`
- 临时文件目录：`E:\TFCR2 1.1\KIMI`
- 未经用户允许，**不要调用 GPT API**；根目录 `gptapi key for tfcr.txt` 不要读取/外泄。
- 改动实例前必须先在 `instance-backups/` 做带时间戳的备份（沿用 Codex 习惯），并写哈希清单。
- 不要改动原 1.0 发行 ZIP、服务端 ZIP 和官服环境，除非用户明确要求出包/更新服务端。
- 本地修正过的 JAR（后续替换同名模组时必须复查保留）：
  - `woodencog-1.2.18-1.21.1-TFCR-tfc4.2.16-fix.jar`（本地重编 JEI 温度类）
  - `CastIronGrill-NeoForge-1.21.1-3.1-tfc4.2.16-fix.jar`
  - `firmalifehardcore-neoforge-0.3.4-beta-tfc4.2.16-fix.jar`
  - `CreateSableOptimization-0.1.3-tfcr.1.jar`（针对 Sable 2.0.7 / Simulated 1.3.3 / Create 6.0.10 本地重编）
- 三个本地 fix JAR 内部版本号未改，来源与校验见 `instance-backups/before-temperature-fix-20261223-1015/changes.json`。

## 1. Codex 做了什么（时间线）

### 12-22：调研与反馈整理（产物在 `research/` 与 `outputs/TFCR2-110-20261222/`）
- 汇总反馈表、B 站、QQ 为 **F001–F130**（`1.1.0-feedback.md` / `1.1.0-feedback.html`，含截图）。
- 汇总 Discord 英文反馈 **D01–D29**（`1.1.0-discord-astra.md`，9 月 7–11 日原始对话未完整取得）。
- 汇总官服 335 份崩溃/超时报告，按同次运行合并为 **244 组**（`1.1.0-crash-index.md`、`1.1.0-triage.md`）：
  - IE 末影珍珠路径检查等区块（12 月超时高频）；
  - 官服额外模组竹叶清 `WorldTrashData.save` + L2Serial `CodecAdaptor` 编码异常（59 份）；
  - TFC 融雪补算读 POI 卡顿；蒸笼同步（18 份）、料理锅编码（9 份）、Sable 结构拆分（9 份）。
- 输出模组升级审计 `TFCR2-1.1.0-ModAudit.xlsx`。
- 做了 3 个独立测试包和 GitHub patch（**只应用了 CarryOn 到实例**，其余仍为试验包）：
  - `CarryOn.zip`：已应用，`carryon-common.toml` 的 `forbiddenTiles` 已从 223 增至 **313**（F130 森罗酒馆酒桶等搬起无法放下）。
  - `Atmosphere-TEST.zip`：F123 限制常规航空升限（Y=1800 气压降为 0），**未应用**。
  - `Plates-TEST.zip`：F032 工业板材料兼容（只允许 Create/IE 铁板、铜板），**未应用**。

### 12-23：实例升级（工作实例为 `tfcr211`，不要改错成旧实例 `TerraFirma Rebirth 2`）
1. 首轮 29 项升级 + 4 个新增（柴油动力 1.3.16、模拟铁道 Simurail 0.1.11 Beta、Advanced TFC Info、TFC Scales）：
   - TFC 4.2.9→4.2.16、FirmaLife 3.0.16、Sable 2.0.7、Create Aeronautics 1.3.3、宇航学 26.12.310、Carry On 2.2.8、森罗厨房 1.7.0、KubeJS TFC 2.1.0 等。
   - 移出 `simulatedcoasters` 0.1.5、`jei_swift_copy`、`chatanimation`（旧存档过山车方块迁移未做）。
   - NeoForge 一路升到 **21.1.268**。
2. 10:15 首次进游戏在 JEI 工作盆配方界面崩溃：TFC 4.2.16 拆分 `TemperatureDisplayStyle`。
   - 本地修正上述 3 个 `-tfc4.2.16-fix.jar`，升级 Beneath 2.0.5、TFC SBU 0.4.1，静态扫描旧类引用清零，用户后续确认可进游戏。
3. 可选模组批次：选装 29 项保留 28 项（移出 Advanced TFC Info 1.2.0）。
   - `sable-drydock` 4.288 在 13:17 触发碰撞 `VerifyError`，已移出（`Synaxis` 因载具传动仍需要而保留）。
4. 14:38 批次 60 项模组更新 + 3 个前置，达到 259 个顶层 JAR（详见 `1.1.0-tfcr211-60.md`）。
   - 注意：**`Sable_Cleanup_0.4.0.jar` 与官服旧协议不兼容**，目前只装了客户端实例，官服不能直接用。
5. 17:37：**Voxy 默认开启**（`config/voxy-config.json` `enabled=true`），`roxy-compat.json` 的 `tfc=true`。
6. 17:55：为解决 Roxy“远景积雪不刷新”，安装了 3 个模组（当前共 **262 个顶层 JAR**）：
   - `EclipticSeasons` 0.15.6.2（`eclipticseasons`）
   - `estfc-0.1.6-beta.jar`（即 Ecliptic Seasons TFC Repair，显示名 Ecliptic Seasons TFC Compat，modid `estfc`）
   - `EclipticSeasons-VoxyCompact` 0.2.14-alpha-v3-2（`eclipticseasons_voxycompact`）
   - 备份在 `instance-backups/before-ecliptic-seasons-20261223-175519/`。

### Codex 未完成的最后一步（交接 ZIP）
- 22:39:35 用户要求“把在这里的工作成果都整理成一个交接 zip 文件，要移交给其他 agent 了”。
- Codex 只执行了第一条 `Get-ChildItem`（22:39:36）就因 Pro 额度耗尽中断，**交接 ZIP 未生成**。
- Kimi 已直接读取现场文件与 Codex 会话日志完成接手，无需补做 ZIP（除非用户之后要拷给别的机器/agent）。

## 2. 17:55 之后的实机情况（Codex 文档未记录，Kimi 从日志补查）

`logs/latest.log`（18:02:12–18:54:19，53 MB）及前一段 `2026-12-23-7.log.gz`（17:56–18:02）：

- 两次客户端启动均成功加载 Ecliptic Seasons、Voxy Compact、`estfc`；KubeJS startup/client/server 脚本均 **0 errors**。
- 单人世界 `新的世界` 进入过两次：18:04:37–18:14:16、18:14:57–18:21:03，退出到主菜单后于 **18:54:17 正常关闭游戏**。
- `crash-reports` 没有新增报告（目录里只有 13:17 干船坞那次服务端崩溃）。说明**新装季节模组能进单人世界、不崩溃**，但远景雪线/融雪边界、雪地玩法、旧档兼容性仍未系统验收。
- 当前 `tfcr211` 的 `saves` 里只有 `新的世界`；1.0 旧实例（`TerraFirma Rebirth 2`）里的旧 `新的世界` 没有拿来测这批新改动。

## 3. 总清单中已确认“决定做但还没实施”的项目

1. **铁把手解禁（`simulated:iron_handle`）**：状态仍是待实施。
   - `kubejs/server_scripts/recipes/aerospace.js:191` 仍 `event.remove({ output: /simulated:.*handle.*/ })`。
   - `jei_cleanup.js:78` 仍隐藏 `simulated` 所有含 `handle` 的物品。
   - 配方还引用 `#c:nuggets/iron`，需核对群峦铁粒是否在该标签里，避免解开合成后缺材料；只解禁铁把手，不动铜/染色把手。
2. **气压限制升限（F123）**：`kubejs/data/sable/dimension_physics/overworld.json` 仍是原曲线（Y=1000 为 0.88），未应用 `Atmosphere-TEST.zip`。
3. **工业板材兼容（F032）**：`Plates-TEST.zip` 未应用。
4. **模拟过山车残留清理**：
   - 模组已移出，但任务章节 `config/ftbquests/quests/chapters/770b76471f7f0e60.snbt` 以及三个任务 ID（`7C0A57E11B3D9A24`、`3F9D2B44C6E87A15`、`5E1C8A072D4F6B93`）仍在；相关 `recipes/misc.js`、中文资源和四语文案未清。
   - 新物理铁路（Simurail）任务还没建（注意新铁路任务要用新 ID，避免旧进度误判）。
5. 任务条件/四语本地化/手册错误大批未改（玻璃颜色、派克大衣、风箱可见性、铺路、坩埚引导、F108 手册错误等，见 `1.1.0-update-checklist.md`）。
6. 官服/服务端包完全未动（Carry On 同版配置、`Sable_Cleanup` 协议、柴油/新模组服务端取舍都要单独处理）。

## 4. 本次新发现的具体问题（按优先级）

### A. 日志爆炸 + 区域气候预取负载（新装 Ecliptic 组合放大）
- 日志打印源不是 `estfc` 自己，而是 **TFC Eratosthenes 4.0.1**（`tfc_eratosthenes` 的 `net/trygve55/eratosthenes/mixins/PointMixin.class`）。
- 它用 TFC 的 logger `net.dries007.tfc.world.region.Region$Point` 以 **INFO** 级别打印 ` canceled land at point...` / `canceled mountain/island at point...`。
- 15:34（未装 Ecliptic）的日志里已有 **12,587 条**此类记录。
- 装上 `estfc` 后，它默认配置 `dhTempPrefetchRadius = 8192`、`dhTempServerThreads = 24`、`dhTempServerSubmitPerTick = 1024`、`dhTempRequestsPerTick = 512`，开启 `estfc-region-climate` 异步线程池高频查询 TFC `Region.Point`，在 18:04:37–18:05:01 等时段触发约 **35 万条** `Region$Point` 日志，把 `latest.log` 刷到 53 MB。
- 注意：`estfc-common.toml` 的 `debugLogs = false` **关不掉**它（logger 属于 TFC Region.Point）。
- 同时默认 24 个服务端计算线程 + 每 tick 1024 个提交任务，对 CPU/TPS 和跨线程访问 TFC 区域缓存都偏重。
- 候选处理（待用户确认后再做）：用 log4j2 配置把 `net.dries007.tfc.world.region.Region$Point` 的该消息过滤或等级调到 WARN，并下调 `dhTempPrefetchRadius` / `dhTempServerThreads` / 提交上限（也要考虑独立服务端配置）。

### B. 15 个唯一配方实际加载失败（另有约 46 个 KubeJS 报错后回退 vanilla 成功）
`latest.log` 中 `RecipeManager Error parsing recipe` 共 30 行，去重后 **15 个配方**真正失败：
- **12 个 `woodencog`**（3 个红钢/下界合金潜水装备焊接 `welding/red_steel_diving_boots`、`red_steel_diving_helmet`、`redsteel_backtank`；1 个 `milling/quartz`；8 个泥砖楼梯/台阶 `cutting/...`）
  - 原因：JAR 内配方 JSON 字段是旧格式，Create 6.0.10 要求 `results: [{"id": ..., "count": ...}]` 和 `processing_time`（模组写了 `"item"` 和 `processingTime`）；TFC 4.2.16 welding 的 `result` 要求 `{"id": ..., "count": ...}`（模组写了 `"item"`）。
  - 这些在装 Ecliptic 之前的 15:34 日志里就已存在，**不是本地 JAR 修正引入的**。
- 另外 3 个：`tfc_cloche_compat:cloche/afc_tree_mpingo_blackwood`、`kaleidoscopetfctavern:crafting/shapless/kaleidoscope_tavern_sandwich_board_rose`、`firmalife:crafting/unjarring_food/raw_honey`（开蜂蜜罐！）。
- 可用 KubeJS `ServerEvents.recipes` 移除坏的并按正确 schema 重新注册（不拆改上游 JAR），重启后核对日志 0 失败并在 JEI/实机检查。

### C. 多个标签因少量无效 ID 导致**整个标签加载失败被丢弃**（影响玩法！）
日志 `Couldn't load tag ... as it is missing following references` 涉及的标签：
1. `create:block/non_movable` ← KubeJS 文件 `kubejs/data/create/tags/block/non_movable.json`（79 项，未开 optional），里面 `tfc:sluice`、`#tfc:barrels`、`immersiveengineering:alloy_kiln` 未命中。
   - **严重度较高**：标签整体加载失败后，Create 机械结构“不可移动方块”限制可能失效。应先核对这三个是 ID 变了、标签类型写错还是空标签，再修并实机测机械搬运。
2. `create:non_movable` / `create:safe_nbt`（KubeJS data 来源）引用已不存在的 `tracks:suspension_track`、`tracks:track_drive_wheel`（`tracks` 模组不在包内）。
3. `kubejs:item/heavy_vehicles`（307 项）引用 `minecraft:pale_oak_boat`、`pale_oak_chest_boat`（1.21.2+ 苍白木船，本包是 **1.21.1**，不存在）→ 整个重载具标签失效！
4. `carryon:block_blacklist` 被 `kaleidoscope_cookery` **JAR 内自带标签**里的 `kaleidoscope_cookery:kalc/quark/...`（未装 Quark 的兼容占位项）搞挂 → 标签丢弃（TOML 313 条仍在，但标签黑名单没了）。
5. `woodencog:unburnable`（缺 `woodencog:fireclay_crucible`）、`tfc:unfired_pottery`（缺 `woodencog:unfired_fireclay_crucible`）——woodencog 1.2.18 JAR 里根本没有这两个路径，需查真实的坩埚注册名（或与 15 个失败配方一起查坩埚改名）。
6. `tfcsbu:forge_tools` 引用未安装的 `touhou_little_maid:smart_slab_has_maid`；`kaleidoscope_cookery:cookery_mod_items` 引用不存在的 `kalc/quark/...`。
- 处理思路：KubeJS `ServerEvents.tags` 在加载校验前移除无效值（或改 KubeJS JSON 中本包自己写的标签文件为 `{"id": ..., "optional": true}`/删除失效项），修后验证日志 0 个 `Couldn't load tag`。

### D. 新装 Ecliptic Seasons 本体带来的玩法重叠（需用户拍板的设计问题）
- 用户/Codex 引入 Ecliptic 的初衷主要是解决**远景积雪显示**，但它的本体默认开启了整套季节模拟：
  - `estfc-common.toml` 默认 `tfcPhysicalSnow = false`：TFC 实体雪层被拦截，改用 ES 视觉雪（Codex 笔记也提醒雪球获取、雪层减速待验证）。
  - `eclipticseasons-common.toml` 默认：`Crop.EnableSeasonalCrop = true`、`RestrictBoneMeal = true`（骨粉可能失败且仍消耗）、`HeatStroke = true`、`DynamicDaylightDuration = true`、`UseSolarWeather = true`。
  - 这与 TFC 自带的日历/季节/作物/温室机制以及包内 **Cold Sweat（体温）**、SeasonHUD、TFC 农田逻辑高度重叠，可能引入大量非预期平衡变化，且加长游戏内“高温/季节/降雨”规则。
  - 备选方向：a) 保留并细调配置，关掉与 TFC/Cold Sweat 冲突的玩法项只留雪景/远景；b) 只用更轻量的远景雪方案或退回 Roxy 方案（移除 Ecliptic 三件套，恢复 `before-ecliptic-seasons` 备份中的对应项）。

### E. 其他次要日志线索（先记录，暂不急改）
- `Received synced attachments from unknown chunk` 2,020 次 WARN（NeoForge 附件同步）。
- Sable：`Failed to apply tag physics properties. Unknown block: copycats:copycat_catwalk`（copycats 3.0.8→3.0.11 后方块 ID 变动或标签残留）。
- `Tips` 模组 `Failed to load tip tips:tip1..30`。
- Ecliptic：`eclipticseasons:rain/arid` 生物群系标签未定义、`screen_fog` shader uniform 缺失警告、`eclipticseasons*.refmap.json` refmap 警告（一般可忽略）、ByePregen 提示因 Ecliptic 的 `onChunkDataSaveEvent` 监听禁用了 ByePregen 原始区块保存优化。
- `AllTheLeaks` 在 18:25 报告 +1360MB 及 IntegratedServer/ClientLevel 残留计数（ATL 自身统计也可能在下次 force_refresh 前显示，需复测确认）。
- `AmbienceMini` 退出时 `AL error 40964` 后自动重载恢复（非致命）。
- 战利品表少量报错：`create_connected` 染料催化剂方块、`tfc_ie_addon` 石英芽引用 mekanism 物品、`aquaculture:box/neptunes_bounty_junk`（部分疑似与 One Enough Item / 标签隐藏有关，待查）。

## 5. 建议的下一步顺序（等用户确认）

1. **先做低风险静态修复批次（不启动游戏也能大部分验证，改前备份 config/kubejs）**：
   - 修 C 组坏标签（尤其 `create:non_movable`、`heavy_vehicles`、CarryOn 黑名单）；
   - 修 B 组 15 个失败配方（KubeJS 重注册，不碰上游 JAR）；
   - 用 log4j2 过滤 `Region$Point` 的 `canceled ... at point` 刷屏，并把 `estfc` 预取线程/半径调保守。
2. **落实已拍板的铁把手解禁**（补查铁粒标签与上游配方，清理对应 handle 隐藏，用新测试世界验证 JEI/EMI 可见和合成）。
3. **请用户拍板 Ecliptic Seasons 去留/定位**：只要“远景雪”还是要“完整季节玩法”（决定 A/D 的配置与去留），并在单人旧档副本测一次。
4. 再按清单推进气压试验（F123）、板材统一（F032）、过山车任务与 Simurail 新任务、四语文案/手册修正，最后讨论服务端/官服同步与出包。
