# FB-02R：铺路、燃料、石台阶、岩浆块水洗

分支 `astra/static-snow-20261224`，起点 `f9d301972f6c564f37c912daca7c85f1a91a4b86`。只收尾 [FB-02](RESULT-FB-02.md) 留下的四项，依据[反馈原表](context/feedback/1.1.0-feedback.md)和用 Python 查询的[实例清单](context/environment/CURRENT-ENVIRONMENT.json)：MC 1.21.1、NeoForge 21.1.268、TFC 4.2.16、Create 6.0.10、KubeJS 2101.7.2-build.381、KubeJS Create 2101.3.1-build.18、KubeJS TFC 2.1.0。不从旧 manifest 推断版本。

**仓库已改，未部署到 tfcr211 或官服。** 已做静态检查和隔离 JVM 对照；没有启动整包、进入世界、打开查看器或做联机验收。四项均 `test_queued`。F023 的任务与四语指引已改，未修补 EMI 桥接代码。未动把手、F131、已定试验或其它批次。

## 同步与回退

退出客户端、停止隔离服，先将两端目标文件和测试世界按时间备份到 `instance-backups/`，记录哈希及原来不存在的路径。按下表同步到**同版本测试副本**，不要覆盖其它文件。每组完整重启，核查 `logs/latest.log`、`logs/kubejs/server.log` 中的任务解析、标签缺项、数据映射、配方加载与重复 ID，再做下列测试。回退按组还原备份，原不存在的新增文件删除后重启。

| 提交 | 相对实例根目录的测试文件 |
| --- | --- |
| `eef62aa` F023 | `config/ftbquests/quests/chapters/4F8BDDA81B610A6E.snbt` 以及 `config/ftbquests/quests/lang/` 下 `zh_cn.snbt`、`en_us.snbt`、`ru_ru.snbt`、`es_es.snbt` |
| `f7ae672` F030 | `kubejs/data/tfc/tags/item/forge_fuel.json`、`kubejs/data/create/data_maps/item/regular_blaze_burner_fuels.json`（新增） |
| `88fea3e` F033 | `kubejs/data/minecraft/recipe/grindstone.json`、`kubejs/data/create/tags/item/sleepers.json`（新增） |
| `eaa7b00` F037 | `kubejs/data/kubejs/tags/item/tfc_magma.json`、`kubejs/data/kubejs/recipe/splashing/tfc_magma.json`（新增） |

## F023

P100、P137、P138。[石头路任务](../../../config/ftbquests/quests/chapters/4F8BDDA81B610A6E.snbt) `426E11D4D6257FD2` 有三个必做物品子项，默认不消耗。首项写着任意石砖，原谓词却只收 `rnr:brick_road`、`_slab`、`_stairs`。后两项检查的是铺路材料。中文里 `tfc:brick/andesite` 单件与 `tfc:rock/bricks/andesite` 方块还都叫“安山岩砖”。因此按**材料收集**修首项，保留旧红砖路三形态，不要求先铺路再拆。任务和子项 ID、依赖、数量、奖励均未变。

| 子项 | 当前判定 | 隔离样本匹配物品数（前 → 后） |
| --- | --- | --- |
| `5D2E03F3790B1001` | `or` 中加入 `item_tag(rnr:sett_road_items)`，即 21 种 `tfc:brick/*`，并保留原三个 `item` 分支 | 3 → 24 |
| `231920BF7ED9DCE8` | 仍是 `#rnr:flagstone_road_items`，RnR 岩石板，不是建筑台阶；砂岩板虽能铺路但不在此标签 | 21 → 21 |
| `6A8B851E088706C9` | 仍是 `#rnr:cobble_road_items`，普通与覆苔石子 | 42 → 42 |

[RnR 1.0.4](https://modrinth.com/mod/roads-and-roofs-tfc/version/xbtrNvLp) 的 `RNREvents.onUseItemOnBlock` → `RNRHelpers.blockModRecipeCompatible` 按 `rnr:block_mod` 改变世界中的方块。例如在 `rnr:base_course` 上，安山岩砖、`rnr:flagstone/andesite`、安山岩石子分别铺成 `rnr:rock/sett_road/andesite`、`rnr:rock/flagstones/andesite`、`rnr:rock/cobbled_road/andesite`。`minecraft:brick` 才铺成红砖路。四语说明与标题同步，给出手工凿制例子：`tfc:crafting/brick/andesite` 用一颗石子，`rnr:crafting/flagstone/andesite` 用两块天然安山岩出 16 石板。三种石路的 35% 取自 RnR `#blockrunner:quick_blocks` 和 [Block Runner 21.1.2](https://modrinth.com/mod/block-runner/version/Cb7KF5iF) 的 `data/blockrunner/data_maps/block/block_speeds.json`。新增的是标签，不是新枚举；[显示池](../../../kubejs/client_scripts/ftbq_filter_display.js)与全章节 200 个显式 `item(...)` 引用仍一致。

**EMI 边界**：RnR 的 `compat/jei/JEIIntegration.type` 把交互类别发布为 **`tfc:block_mod`**，不是配方类型 `rnr:block_mod`。TFC 有自己的 `@EmiEntrypoint`，`EmiIntegration` 不注册这组铺路配方。[EMI 1.1.24](https://github.com/emilyploszaj/emi) 的 `EmiAgnosNeoForge.getPluginsAgnos` 取插件模组 ID，`JemiPlugin.register` 会跳过已处理命名空间的 JEI 类别。因此加载 TFC 插件时存在明确的桥接缺口，不等于成路物品未注册。没有用虚假工作台配方或全局显示开关绕过。若需上游修正，接口是 RnR 的 JEI 类别 UID（改用自身命名空间）或原生 `EmiPlugin.register`，不是任务过滤器。

**本地待测**：新队伍完成前置 `55A61A306BAB68A8`，按上表逐一入包，记录每步进度；另用原红砖路三形态分别测首项。单独拿普通红砖、石砖方块、已铺石砖路及石台阶不应误判。旧进度副本核对已完成项、15 XP 与后续 `33A7DF6877E1156F`，重登不应重复发奖。四语切换看标题和材料轮播。站在路基旁，分别右键上述材料；对照 JEI 单独启用的测试副本与 JEI 19.76.1.484 + EMI 的材料用途、成路配方和物品搜索，记录 `tfc:block_mod` 类别、`[JEMI] Skipping recipe category` 及截图。

## F030

P019、P071。区分烟煤物品 `tfc:ore/bituminous_coal`、煤块 `minecraft:coal_block` 和 IE 焦炭块 `immersiveengineering:coke`。[现有脚本](../../../kubejs/server_scripts/recipes/create/create.js) 删除 `immersiveengineering:crafting/coal_coke_to_coke`，保留 `create:compacting/coke_block` 用 9 个 `immersiveengineering:coal_coke` 压实。烟煤、褐煤压煤块是另两条；不恢复被删的工作台压块、熔炼或高炉配方。

- [木炭炉](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/blockentities/CharcoalForgeBlockEntity.java) 的 `isItemValid` 在燃料槽 0–4 先看 `#tfc:forge_fuel`，`consumeFuel` 才读 `Fuel.get`。[TFC+IE 2.2.0](https://modrinth.com/mod/tfc-ie-crossover/version/HvvVI1ak) 的 `data/tfc_ie_addon/tfc/fuel/{coal_coke,coke}.json` 已给单件和块 1550°C、3200 / 32000 ticks，但入槽标签只加单件。仅向该物品标签追加块，不复制燃料定义。烟煤已走 `#minecraft:coals`，1415°C、2000 ticks。
- [烈焰人燃烧室](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/main/java/com/simibubi/create/content/processing/burner/BlazeBurnerBlockEntity.java) 的 `tryUpdateFuel` 看 Create 数据映射及物品燃烧时间等，不读 TFC 的温度数据。[IE 12.4.2-194](https://modrinth.com/mod/immersiveengineering/version/uNRARSH2) 的 `IEItems` 和 `IEBlocks` 已给两种焦炭 3200 / 32000。NeoForge `furnace_fuels` 给原版煤 1600，不是给整个 `coals` 标签；[OEI 替换表](../../../kubejs/data/oei/replacements/tfc_unification.json)也不是燃料表。只给烟煤加 `create:regular_blaze_burner_fuels`，参照普通煤 **1600 ticks**，不加全局燃料或超级档。[Create Liquid Fuel 3.0.0](https://www.curseforge.com/minecraft/mc-mods/create-liquid-fuel/files/8812977) 的 `BurnerStomachHandler.tryUpdateFuel` 对无流体能力物品直接返回；[Wooden Cog 源码](https://github.com/GranniXXie/woodencog-TFCR/blob/1043ac4232a4650d2739c46db3dc9156bac74233/src/main/java/net/chauvedev/woodencog/mixin/heat/MixinBlazeBurnerBlockEntity.java) 的热传递不等于燃料注册。本机重编包仍要复核。

**隔离对照**：焦炭块入木炭炉 `false → true`，原有燃料时长、温度不变；烟煤在冷燃烧室模拟投料 `false → true`，`getBurnTime(null)` 仍为 0，普通映射 1600，超级映射为空。木炭、单件焦炭两边都接受；煤块仍不能进木炭炉，褐煤未加燃烧室映射。

**本地待测**：确认压实 9 → 1，取新块与旧库存。无雨、不鼓风的有效木炭炉分别手放、快捷移入、从上方输入，清空上一份燃料后点火，记录 `burnTicks`、`burnTemperature` 与实温，不把标称温度当瞬时值。逐样换用无余热、有烈焰人的燃烧室，先手动再用机械臂，记录 `fuelLevel`、`burnTimeRemaining`、消耗和工作盆普通/超级加热配方状态。用木炭、烟煤、单件焦炭、焦炭块和煤块对照，不在已有高档热量时判断拒收。

## F033

P044、P116 的图 22、23 指向**砂轮 `minecraft:grindstone` 与石台阶 `minecraft:stone_slab`**，不是平滑石台阶，也不是轨道同因的证据。分别查了两个入口：

- MC 1.21.1 与 [NeoForge 21.1.268](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.268/) 的 `data/minecraft/recipe/grindstone.json` 均写死 `stone_slab`；NeoForge 已把木棍改为 `#c:rods/wooden`。[misc.js](../../../kubejs/server_scripts/recipes/misc.js) 的 `minecraft:stone` 替换不匹配台阶，不能由此断言原版台阶无法制作。保留 NeoForge 图案、木杆、木板和数量，同 ID 只给 `-` 格增加 `#c:stones/smooth_slabs` 备选。隔离资源优先级为 vanilla → NeoForge → KubeJS，仍一条，匹配 1 → 22 种。
- [轨道序列](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/generated/resources/data/create/recipe/sequenced_assembly/track.json) 使用 `#create:sleepers`，独立缺少群峦平滑台阶。仅追加同一物品标签，保留原版石、平滑石、安山岩台阶，3 → 24 种。未重写序列或扩大到所有半砖。TFC 标签有 21 种，包括凝灰岩；不是天然石、圆石或木台阶。

**本地待测**：三块平滑安山岩横排制 6 台阶；用原版石台阶、`tfc:rock/smooth/andesite_slab`、`tfc:rock/smooth/tuff_slab` 和花岗岩平滑台阶分别放入 `杆 台阶 杆 / 木板 空 木板`，每次应出 1 砂轮。轨道另跑 `create:sequenced_assembly/track`，两次部署铁粒或锌粒再冲压，检查中间品和 1 条轨道。原版平滑石、安山岩台阶只应通过轨道；天然安山岩台阶、木台阶和 RnR 石板两边都不应通过。

## F037

P069、P304。[风扇水洗](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/main/java/com/simibubi/create/content/kinetics/fan/processing/AllFanProcessingTypes.java) 先判气流催化介质，再用 `SingleRecipeInput` 找 `create:splashing`。[SplashingRecipe.matches](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/main/java/com/simibubi/create/content/kinetics/fan/processing/SplashingRecipe.java) 测第一个物品原料；`create:splashing/magma_block` 只收 `minecraft:magma_block`。现有 [tfc_magma 方块标签](../../../kubejs/data/kubejs/tags/block/tfc_magma.json) 和[烹饪方块标签](../../../kubejs/server_scripts/tags/block.js)不能作为该物品输入。

对照 TFC `TFCBlocks.MAGMA_BLOCKS`、实际物品与包内七份掉落表，新建同名**物品**标签 `#kubejs:tfc_magma` 和独立 `kubejs:splashing/tfc_magma`，1 → 1 黑曜石。原配方保留，两条输入无交集。不改掉落、洗矿、流体或方块标签。

**本地待测**：同一动力鼓风机、转速与距离，先用 `minecraft:water` 建立水洗气流，以原版岩浆块为阳性对照，再逐一投 `tfc:rock/magma/` 下的 `andesite`、`basalt`、`dacite`、`diorite`、`gabbro`、`granite`、`rhyolite`。地面和传送带各测单件和一组，记录配方 ID、输入与黑曜石数量；普通玄武岩、无水气流不应成功。河水与 Create Connected 水洗催化块另作介质对照；原版也失败时先查方块/流体 `create:fan_processing_catalysts/splashing`，不要把介质问题误判成缺岩性。

## 验证范围

- 对照清单 SHA-256 抽查 68 个顶层发布包，不是全 262 个。扫描其 `data/*/recipe`，93 份 JSON 提到 `create:splashing`，直接命中岩浆块的只有 Create 原配方。检查 [通用删除](../../../kubejs/server_scripts/recipes/remove.js)、[Create 删除](../../../kubejs/server_scripts/recipes/create/remove.js)、TFC、IE、Wooden Cog 及其它显式规则与 ID：未见重新删除目标的规则；`create:splashing/red_sand` 与矿粉水洗过滤不是本配方。包内静态数据配方 ID 376 个，格式与唯一性通过；核对目标 JS 注册及同名覆盖。未断言所有动态配方无冲突。
- 两组 NeoForge `forgejunitdev` 隔离 JVM 对照，18 个同哈希顶层包，含 [TFC](https://modrinth.com/mod/terrafirmacraft/version/zM6ZmilV)、[Create](https://modrinth.com/mod/create/version/UjX6dr61)、RnR、IE、TFC+IE、FTB Quests 2101.1.42、Filter System 21.1.5、XMod Compat 21.1.15、Library 2101.1.41 和 KubeJS。分别无/有本轮六份数据，使用 `ServerScriptManager.createPackResources`、选定物品标签的 `TagLoader`、`DataMapLoader`；五份燃料用 `Fuel.CODEC` 和缓存、炉槽 `isItemValid` 与冷燃烧室 `tryUpdateFuel(..., simulate=true)` 检查。未实际烧完燃料。
- FTB `SNBT.tryRead` 解析章节和四语，旧/新条件经 `ItemStack.parse`、`ItemMatchingSystem` 和实际过滤器逐个检查样本中 8838 个非空气物品。`Recipe.CODEC` 解码并核对 85 条铺路交互、砂轮 `CraftingInput` 匹配和组装、轨道初始原料、原版及新增水洗匹配与输出。两组断言完成，均有开发环境独立服务端尝试加载客户端 `Button` 的报错。**未加载全包脚本、OEI 或本地重编 JAR，不能当成整包零错误或实机通过**。
- Python 严格解析变更 JSON 和台账，`tomllib` 读取 7 份相关配置，11 个相关 JS 经 `node --check`；台账与起点核对 160 个唯一 ID（含原 159 个及 F131）、枚举、证据和实现 SHA，检查 `git diff --check`。仅更新本轮四条。
