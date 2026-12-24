# ST-01 子任务：修复静态配方／标签／刷屏问题，并将 Ecliptic 调成“只留雪景”

> 这是总任务中的 ST-01 子任务。玩家反馈批次优先；只有启动者明确要求执行 ST-01 时才独立执行本文件。若它与玩家反馈批次同轮执行，必须合并重复的标签／配方修改。

你是 TFCR2 整合包的高级 NeoForge、TFC、KubeJS 修复工程师。请直接修改本 Git 仓库、运行静态验证、提交并推送结果，不要只给建议。

## 0. Git 工作规则

- 只在分支 `astra/static-snow-20261224` 工作。开始和结束前执行 `git status`、`git fetch origin`，确认不覆盖远端新提交。
- 不得修改、合并或推送 `main`，不得 force-push。
- 提交使用清晰的中文或英文 commit message，推送到 `origin/astra/static-snow-20261224`。
- 不要调用其他 AI API。不要读取或打印任何凭据、token、API Key 或认证配置文件。
- 不提交 JAR、存档、完整日志或机器个人配置。

## 1. 工作环境和证据位置

本任务只在本仓库内工作，不假设能访问用户电脑的 `E:\TFCR2 1.1`。当前分支已经同步：

- `kubejs/`：本地 `tfcr211` 实例当前 KubeJS 开发层快照；
- `config/`：本任务所需的 Ecliptic、estfc、Carry On、Cold Sweat、Voxy、Roxy 相关配置；
- `docs/astra/2026-12-24-static-snow/context/`：Kimi 接手记录和 Codex 相关清单；
- `evidence/`：从 `latest.log` 提取的完整报错和计数；
- `reference/original-recipes/`：15 个失败配方在对应 JAR 中的原始 JSON，15 个均已找到；
- `reference/schema-examples/`：从当前版本 JAR 提取的正常 schema 参考；
- `reference/mod-tag-sources/`：部分模组 JAR 内嵌标签的原始 JSON；
- `reference/reference-manifest.json`：以上参考的来源 JAR 与 ZIP 内部路径清单。

先阅读根目录 `AGENTS.md`、本文件和 `context/HANDOFF-KIMI-20261223.md`，再核对证据文件。仓库 `main` 和 `manifest.json` 仍代表 1.0.0 开发状态，不要把它们当成本次模组的准确版本清单。

当前版本基准：Minecraft 1.21.1、NeoForge 21.1.268、TFC 4.2.16、Create 6.0.10、KubeJS TFC 2.1.0、Wooden Cog 的本地 TFCR 修正版 1.2.18。当前模组 JAR 共 262 个顶层文件。

## 2. Ecliptic Seasons：只留雪景

用户已经拍板：**只保留远景及世界中的积雪、雪线等视觉效果，不要第二套季节生存玩法。** TFC 本体的日历、作物、温室以及 Cold Sweat 的体温机制保持权威。

逐项研究并关闭 Ecliptic 与之重叠的玩法，包括季节性作物和农业限制、骨粉限制、中暑等体温机制、动态昼夜长度、太阳天气，以及你查源码后确认会影响这些系统的其他配置。当前重点文件：

- `config/eclipticseasons-common.toml`
- `config/eclipticseasons-client.toml`
- `config/estfc-common.toml`
- `config/eclipticseasons_voxycompact-common.toml`
- `config/voxy-config.json`
- `config/roxy-compat.json`

当前已知默认或现状包括：

```toml
# eclipticseasons-common.toml（注意嵌套配置节，不要只看扁平键名）
EnableSeasonalCrop = true
RestrictBoneMeal = true
HeatStroke = true
DynamicDaylightDuration = true
UseSolarWeather = true
SeasonalSimulationLevel = "AGRICULTURE"

# estfc-common.toml
tfcPhysicalSnow = false
dhTempPrefetchRadius = 8192
dhTempRequestsPerTick = 512
dhTempServerThreads = 24
dhTempServerSubmitPerTick = 1024
debugLogs = false
```

必须查当前精确版本的配置注释、公开源码或上游文档，确认：

1. 每个字段实际作用域和合法取值，特别是 `SeasonalSimulationLevel`；
2. 关闭季节玩法后，远景雪和视觉积雪是否仍工作；
3. `tfcPhysicalSnow=false` 与 Ecliptic 视觉雪、TFC 实体雪层的关系，不要盲目翻转；
4. 关闭项是否会影响 Ecliptic 的融雪／积雪视觉更新；
5. 是否还有未列出的玩法重叠项。

直接按“只留雪景”修改配置，不要再询问用户选择。保留 Ecliptic 三件套，不要退回 Roxy。只有证实无法分离时才停止该项修改并给出证据。

## 3. 修复 15 个最终加载失败的配方

唯一列表见 `evidence/recipe-errors.txt`。共 30 行 `Error parsing recipe`，去重为 15 个 ID：

- 12 个 `woodencog`：3 个 welding、1 个 milling、8 个泥砖楼梯／台阶 cutting；
- `tfc_cloche_compat:cloche/afc_tree_mpingo_blackwood`；
- `kaleidoscopetfctavern:crafting/shapless/kaleidoscope_tavern_sandwich_board_rose`；
- `firmalife:crafting/unjarring_food/raw_honey`。

规则：

1. 同时检查 JAR 原 JSON、`kubejs/data/` 中已有的同 ID 覆盖、日志完整错误，以及 `schema-examples`。
2. 不要机械地做 `item → id` 替换。cutting 的输入还暴露 `tfc:mud_bricks/...` 未知物品 ID 和 ingredient／fluid 解析问题；必须找当前真实方块／物品 ID 和 Create 6.0.10 cutting 格式。
3. cloche 配方报错涉及 `afc:wood/wood/mpingo_blackwood` 及输出 schema，不能只看表面字段。查明当前 ArborFirmaCraft 真实物品 ID 和当前 cloche recipe schema。
4. `rose_sandwich_board` 报错为未知物品 ID，查明 kaleidoscope tavern 当前真实物品名，不能简单删除整条配方来消日志。
5. 开蜂蜜罐配方是实际玩法，必须保留。
6. 优先使用同 ID 的 `kubejs/data/<namespace>/recipe/<path>.json` 覆盖。若现有覆盖已损坏，直接修它。不要提交或拆改 JAR。
7. 保留整合包故意的配方删除规则；修复前搜索 `ServerEvents.recipes` 中相关 `event.remove`，避免修出一个随后又被脚本删掉的配方。
8. 若选择 KubeJS 脚本重建，需保证配方 ID 和原玩法意图明确，并检查与 data 覆盖不会重复冲突。

## 4. 修复失效标签，不能只为了消日志删除保护

完整日志和 `from ...` 来源标签在 `evidence/tag-errors.txt`。包括：

- `create:non_movable`：KubeJS `non_movable.json` 中 `tfc:sluice`、`#tfc:barrels`、`immersiveengineering:alloy_kiln`；该标签整体失败会影响机械结构搬运保护；
- `create:safe_nbt`：`tracks:suspension_track`、`tracks:track_drive_wheel`，日志来源标为 `mod/tracks`，而本地模组文件名是 `tracks_plus-1.0.6b2.jar`；不要把来源简单当成 KubeJS；
- `kubejs:heavy_vehicles`：`minecraft:pale_oak_boat`、`minecraft:pale_oak_chest_boat`，1.21.1 不存在，可考虑单条 `optional:true`；
- `carryon:block_blacklist` 和 `kaleidoscope_cookery:cookery_mod_items`：来自 `kaleidoscope_cookery` JAR 的 `kalc/quark/...` 引用；
- `woodencog:unburnable` 与 `tfc:unfired_pottery`：缺 `woodencog:fireclay_crucible`、`woodencog:unfired_fireclay_crucible`，需要查真实坩埚名／ID；
- `tfcsbu:forge_tools`：未安装的 `touhou_little_maid:smart_slab_has_maid`。

规则：

- 先查正确替代 ID、标签类型和来源。不要为了消日志直接删掉 sluice／桶／合金窑应有的保护，或删掉整个标签。
- 对自己维护的 KubeJS JSON 可直接编辑；未来版本物品可用单条 `optional:true`。
- 对模组 JAR 内嵌标签，优先用当前 KubeJS 支持的 `ServerEvents.tags('<type>', event => ...)` 删除无效 entry，保留其它有效 entry。参考 `kubejs/server_scripts/tags/` 现有写法。
- 正确区分 block 与 item 标签，例如 `non_movable`、`safe_nbt`、`unburnable` 的 registry 类型必须先核实。
- Carry On 的 TOML `blacklist.forbiddenTiles` 313 条目前有效，不要覆盖或误删；标签黑名单也应恢复。
- 目标：重启后不再出现这些标签的 `Couldn't load tag`，同时功能仍有效。

## 5. 处理 `Region$Point` 刷屏和 estfc 预取

日志源是 TFC Eratosthenes 4.0.1 的 `PointMixin`，logger 为 `net.dries007.tfc.world.region.Region$Point`，INFO 打印 `canceled land/island/mountain at point`。`estfc` 的 `debugLogs=false` 不能关闭它。当前 `latest.log` 中该类记录约 36.8 万行。

处理要求：

- 不移除 Eratosthenes；它可能参与世界生成。
- 当前版本 JSON 的 `logging.client.argument` 是 `-Dlog4j.configurationFile=${path}`，使用 Mojang 共享 log 配置。不要随便放一个仓库根目录 `log4j2.xml` 就声称会生效。
- 查清楚 PCL／Minecraft 启动时如何让自定义 log4j2 XML 生效。若仓库文件本身不能自动生效，应提供一个带完整默认配置和精确 RegexFilter 的版本化配置文件，并写清用户／实例的部署步骤；不要建议修改会被所有实例共享的 Mojang 原文件。
- 过滤器只针对 `net.dries007.tfc.world.region.Region$Point` 的 `canceled ... at point` 消息，不全局屏蔽 INFO/WARN/ERROR。
- 审查 `estfc` 预取配置，选择保守的初始测试值降低线程与提交压力，同时说明远景气候预热会变慢。可参考但不要盲抄：`radius=2048`、`threads=4`、`submit=256/tick`、`requests=128/tick`。说明它们只是待实测起点，不是最佳值，也不是 TPS 提升证明。

## 6. 验证、提交和交付

在本仓库环境中完成：

- `git diff --check`；
- 所有新增／修改 JSON 用 Python 或 Node 严格解析；
- 检查同 ID 覆盖路径、namespace、文件路径一致；
- 搜索确认 15 个目标配方没有遗漏、拼写错误或重复冲突的自定义注册；
- 搜索标签脚本，确认 tag 类型和 `event.remove` 语法与仓库当前 KubeJS 写法一致；
- TOML 用 Python 3.11+ `tomllib` 解析；
- 确认没有 JAR、日志、密钥、凭据或无关个人配置进入提交。

本仓库不能代替游戏运行时。不要声称已进游戏验证。若具备运行环境可额外测试，否则在报告中明确写“静态验证通过，重启日志／实机待验证”。

创建报告 `docs/astra/2026-12-24-static-snow/RESULT.md`，包括：

1. 修改文件与关键配置值；
2. 15 个配方各自根因和处理方式；
3. 每个标签的处理方式与功能依据；
4. 雪景保留／季节玩法关闭的依据；
5. log4j 配置如何真正生效，以及用户需要做的部署动作；
6. 已执行的静态验证命令和结果；
7. 用户下一次在本机测试的步骤：备份实例文件、同步哪些仓库文件、重启后检查哪些日志关键字、JEI／JEI 替代界面及实机测试项目；
8. 未完成的运行时验证。

最后 commit 并执行：

```bash
git push origin astra/static-snow-20261224
```

确认远端分支包含你的提交，再结束任务。
