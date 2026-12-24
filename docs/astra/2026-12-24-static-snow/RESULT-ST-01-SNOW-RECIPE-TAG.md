# ST-01-EXEC｜仅雪景、配方和标签：预算检查点交付

**已提交并推送：** `9ccb851` 雪景与预取、`6e10df8` 配方、`0c849a2` 标签。分支 `astra/st01-snow-recipes-tags-20261224`，基线 `98c467f`。**静态验证通过，重启日志／实机待验证。** 未启动客户端或服务端，未同步实例、改 JAR 或回填台账。

**未完成：** 按预算检查点指令停止开启新修复，未实施 `config/tfcr/log4j2-tfcr.xml`。仅下调预取并独立测试了指定正则，不能据此认为日志已过滤。其余三项的运行时验收见文末。

依据：本目录 `evidence/`、`reference/`、`context/environment/CURRENT-ENVIRONMENT.{md,json}`；对 tfcr211 当前 262 个顶层 JAR 用 zipfile、JDK 21 javap 只读核对。Minecraft 1.21.1 / NeoForge 21.1.268 / TFC 4.2.16 / Create 6.0.10 / KubeJS 2101.7.2-build.381。

## 1. 雪景保留，日历、农业与体温交还原系统

### 配置差异（按 TOML 实际节分组）

`config/eclipticseasons-common.toml`（26 键）：

| 节 | 键 | 之前 → 之后 | 依据 / 目的 |
|---|---|---|---|
| Core | `SeasonalSimulationLevel` | `AGRICULTURE` → `ENVIRONMENT` | 取最低环境档，不给 ES 农业、生存配方放行 |
| Season | `EnableInform`, `EnableInformIcon`, `DynamicDaylightDuration` | true → false | 不再提示第二本日历或改变日长 |
| Weather | `UseSolarWeather`, `AlternatingWeatherModel` | true → false | 不用 ES 节气天气及其交替模型 |
| Temperature | `HeatStroke`, `WaterFreezesInFrozenBiomes`, `SnowKeepInSnowyBiomes` | true → false | `WeatherManager.tickPlayerSeasonEffect` 的中暑门控、`CustomRandomTickHandler` 实体冰雪特例均关闭 |
| Crop | `EnableSeasonalCrop`, `CropHumidityTransition`, `RestrictBoneMeal`, `BoneMealFailureMessage`, `BoneMealConsumeOnFailure` | true → false | 去掉 ES 季节限制、湿度过渡、骨粉限制及其失败副作用 |
| Crop | `ForceCompatMode`, `ForceCompatCropLeafWithering`, `SaveChunkEnvironmentalHumidity`, `WanderingTraderSellsGreenhouseEssence` | true → false | 不强制接管其它作物、不追加枯萎或持久湿度、不卖温室精华 |
| Crop | `LowLightGreenhouseFailChance` | 2000 → 0 | 取合法下界；真正的隔离靠作物和湿度两道总开关，不把概率下界当总开关 |
| Animal | `SeasonCoreAffectsAnimals` | true → false | 不给动物、蜜蜂、钓鱼提供季节核心干预 |
| Compat | `SereneSeasonsCropTag`, `SereneSeasonCropTagBasedHumidity`, `FixBiomePrecipitation`, `ShowCropGrowthInfoInProbe` | true → false | 不导入季节作物标签或附加湿度，不重映射小群系降水，不提示另一套生长条件 |
| Debug | `DisableIceOrSnowCauldron` | false → **true** | 反向开关，`IceOrSnowCauldronBlock.handleChange` 直接返回 |
| Resource | `VanillaBiomeClimateSettings` | true → false | 不叠加 ES 内置原版群系气候覆写包 |

`config/eclipticseasons-client.toml`（13 键，均 true → false）：

- `[GUI]` `AgriculturalInformation`, `ItemInformation`：不显示 ES 的农业 / 物品引导；原有 `SimpleSeasonHud=false` 不变。
- `[Renderer]` `SeasonalGrassColorChange`, `SeasonalColorChangeExtend`, `SmootherSeasonalGrassColorChange`, `FlowerOnGrass`：关闭 ES 草叶变色和春花，避免和 TFC 的物候混淆。`BiomeColorsHandler` 调色与覆雪判定不同路；没有关闭 `ForceChunkRenderUpdate` 或雪面着色。
- `[Sound]` `NaturalSound`，`[Particle]` `SeasonalParticles`, `Butterfly`, `FallenLeaves`, `Firefly`, `WildGoose`, `GreenHouseParticles`：不加入非雪的季节音效、动物及温室粒子。`ParticleUtil` 另读的 `SnowLeafParticles=true` 保留。

`config/estfc-common.toml` 的 `["Snow Temperature"]`（4 键）：

| 键 | 之前 → 之后 | 单位 / 含义 |
|---|---|---|
| `dhTempPrefetchRadius` | 8192 → 2048 | 格；气候网格间距 128 格，缩小主动预热区 |
| `dhTempRequestsPerTick` | 512 → 128 | 客户端请求上限 / tick |
| `dhTempServerThreads` | 24 → 4 | 服务端异步计算线程 |
| `dhTempServerSubmitPerTick` | 1024 → 256 | 服务端提交上限 / tick |

以上均在注释范围内。代价是新区域、快速飞行和传送后远景气候预热可能更慢；仅是测试起点，不是 TPS 提升证明。未调慢 `["Climate Calculation"]` 的积融雪处理 / 雪深同步（2 / 100 tick）。

### 为何这组开关能分开

- Ecliptic Seasons 0.15.6.2 的 `SeasonalSimulationLevel` 枚举、`zh_cn.json` 的 `seasonal_simulation_level.*.tooltip` 和 `enable()` 表明，按序是 `ENVIRONMENT`（环境氛围）、`ECOLOGY`（生态）、`AGRICULTURE`（农业）、`SURVIVAL`（生存）、`CUSTOM`（自定义）。没有 OFF。`enable` 比较 ordinal；CUSTOM 不是禁用档。`CommonConfig.UpdateConfig` 分别读取布尔值，不能仅改预设。
- `CropGrowthHandler` 分开判断作物、湿度与骨粉；`EnableCropHumidityControl=false` 本就关闭。`AnimalHooks` / `SeasonFishingHooks` 对应的 `EnableSeasonalBreed`, `EnableTimeBreed`, `EnableSeasonalBee`, `EnableSeasonalFishing`, `LessFishInThunder` 均维持 false。`SeasonalSimulationLevelCondition` 令农业档起才可用的四季温室核心、容器和 `seasonal_prayer_scroll` 等条件配方不通过。仪式耗时与奖励衰减是数值而非禁用键，未写非法 0；不声称删除旧档已有物品或所有 ES 内容。未改 TFC、Cold Sweat。
- `SnowBehavior.getSnowBehavior()`：`[Snow] SnowyWinter=true` 且 `[Temperature] IceAndSnow=false, IceAndSnowMelt=false` 对应 **RENDER** 而非 DISABLED。保留 `SnowyTree=true`、`SnowInWorld=false`、`ForceSnowyChunkUpdate=true`、积融雪倍率各 1、主世界有效维度。`SnowInWorld` 是 ES 按坐标跟踪开关，并非视觉总开关。estfc 0.1.6-beta 的 `EclipticUtilMixin` 还会将 `canSnowyBlockInteract` 强制为 true。
- `["Physical Snow"] tfcPhysicalSnow=false` **未翻转**。`WeatherHelpersMixin` 会取消 TFC `onTickChunk`、`tickCatchUp` 的实体积雪与补算，`IceAndSnowFeatureMixin` 拦截生成特性；并非 TFC 仍在按原逻辑铺实体雪层。开启则有实体层和视觉覆盖叠加的风险。视觉雪不能等同可铲雪层，雪球来源、减速、既有实体层及结冰要实测。
- estfc `SolarDataManagerMixin` 从 TFC 日历月份与进度映射节气。`WeatherHelpersMixin` 在 TFC 成功推进天气后调 `WeatherCycleService.tickWeatherCycle`，按温度、降水和雪深更新；`WeatherManagerMixin` 拦截 ES 自有天气推进。客户端 `ClientConMixin` 调 `RegionClimateCache.tick`，`MapCheckerMixin` 调 `DistantSnowService.calcSnowDepthClient`，用温度、海拔和雨量算远景雪深。这些路径未见以 ES 农业档或 `UseSolarWeather` 为前提。保留 estfc 的 0°C 出雪 / 融雪、−4°C 满坡、80/150 mm 雨量阈值，贴图替换开、TFC 连接纹理关。
- `config/eclipticseasons_voxycompact-common.toml` 不改，`[Compat]` 四项均 true；`VoxyClientTool` 检测雪变化后刷新几何。`config/voxy-config.json` 的 `enabled=true`、`config/roxy-compat.json` 的 `tfc=true` 原样保留。未以关闭 Voxy 的沙盒代替正式包雪景验收。

## 2. 15 个同 ID 覆盖：7 个修复、8 个明确维持禁用

按 `evidence/recipe-errors.txt` 去重，核对 `reference/original-recipes`、`schema-examples` 和实际 JAR。下列 `命名空间:路径` 均对应 `kubejs/data/命名空间/recipe/路径.json`，单数 `recipe`。只修改了原有蜂蜜覆盖，另新增 14 份，未引入脚本重注册。已检索允许范围内 `ServerEvents.recipes` 及 ID、类型、模组、输入输出和正则删除规则；按隔离要求未读 C3 文件。未发现命中 7 个保留项的删除规则。

| # | ID | 原因和处理 |
|---|---|---|
| 1 | `woodencog:welding/red_steel_diving_boots` | 旧 `result.item` → `result.id/count`；红钢靴 + 铜潜水靴 → `create:netherite_diving_boots` ×1，tier 5 |
| 2 | `woodencog:welding/red_steel_diving_helmet` | 同一 TFC 焊接修正；红钢头盔 + 铜潜水头盔 → `create:netherite_diving_helmet` ×1，tier 5 |
| 3 | `woodencog:welding/redsteel_backtank` | 同一修正；红钢胸甲 + 铜背罐 → `create:netherite_backtank` ×1，tier 5 |
| 4 | `woodencog:milling/quartz` | `processingTime` → `processing_time: 50`，保留 `tfc:rock/raw/quartzite` 输入，`results[].id` 为 `minecraft:quartz`，×1、概率 0.05 |
| 5 | `woodencog:cutting/slab/loam_brick_slab` | 旧 loam 块 / 半砖不存在；维持禁用 |
| 6 | `woodencog:cutting/stair/loam_brick_stairs` | 旧 loam 块 / 楼梯不存在；维持禁用 |
| 7 | `woodencog:cutting/slab/sandy_loam_brick_slab` | 旧 sandy_loam 块 / 半砖不存在；维持禁用 |
| 8 | `woodencog:cutting/stair/sandy_loam_brick_stairs` | 旧 sandy_loam 块 / 楼梯不存在；维持禁用 |
| 9 | `woodencog:cutting/slab/silt_brick_slab` | 旧 silt 块 / 半砖不存在；维持禁用 |
| 10 | `woodencog:cutting/stair/silt_brick_stairs` | 旧 silt 块 / 楼梯不存在；维持禁用 |
| 11 | `woodencog:cutting/slab/silty_loam_brick_slab` | 旧 silty_loam 块 / 半砖不存在；维持禁用 |
| 12 | `woodencog:cutting/stair/silty_loam_brick_stairs` | 旧 silty_loam 块 / 楼梯不存在；维持禁用 |
| 13 | `tfc_cloche_compat:cloche/afc_tree_mpingo_blackwood` | AFC 注册了树苗，未注册 `afc:wood/wood/mpingo_blackwood`。35 个对应结构 NBT 都包含 `tfc:wood/wood/blackwood` 和 `tfc:wood/log/blackwood`；保留原配方的全树皮木材类型，两个输出均改为前者。保留 `results[].output.{id,count}`、16 + 25%×8、25%×1 树苗、原土壤、渲染、224000 时间与 AFC 条件 |
| 14 | `kaleidoscopetfctavern:crafting/shapless/kaleidoscope_tavern_sandwich_board_rose` | Tavern 1.2.0 没有普通 `rose_sandwich_board`，自带 `poppy_sandwich_board_from_rose_bush` 把玫瑰映射到 `poppy_sandwich_board`，不是凋零玫瑰。沿用原路径拼写，保留底板 + `tfc:plant/rose` |
| 15 | `firmalife:crafting/unjarring_food/raw_honey` | 失败的是包内高级无序覆盖：`result.stack` 没有 modifiers。改成直接 `result:{count:8,id:firmalife:food/raw_honey}`。保留 `firmalife:jar/honey`、主原料、`remainder.stack` 的 `tfc:empty_jar_with_lid` ×1 和 `jammies:copy_lid`。与 Jammies 1.1.0 同路径配方去掉 mod_loaded 条件后逐字段相同，不退为 FirmaLife 原生普通无序 |

- 对照 TFC `welding/metal/boots/red_steel`、`crafting/large_raw_hide`，Create `milling/short_grass`、`cutting/andesite_alloy`，TFC Cloche `afc_tree_gum_arabic`。存档参考 `schema-examples/milling/00-quartz.json` 恰是坏配方，不能当正常模板。
- #5–12：`kubejs/server_scripts/recipes/woodencog_fix.js:42` 已有 `event.remove({ id: /^woodencog:cutting\/.*/ })`，说明同输入楼梯 / 半砖争抢，保留 TFC 原路。Create 的物品输入本就是 `ingredients[].item`，输出用 `results[].id`；报错中的 fluid 是尝试其它解码分支，并非应加流体。TFC `en_us.json`、`models/item/mud_bricks/` 与工作台 / 凿刻配方证实现用 `tfc:mud_bricks/<土型>`、`_slab`、`_stairs`，土型为 entisol、aridisol、oxisol、fluvisol、andisol、podzol、alfisol、mollisol，不是旧四种。**没有猜映射或复活配方**：同路径用 `neoforge:conditions` 的 `neoforge:false` 拦在坏 JSON 解码之前（参照 TFC `data/minecraft/recipe/flower_banner_pattern.json`）。保留 `type:create:cutting` 供 build.381 `RecipesKubeEvent.discoverRecipes` 先检查 type，再走 ConditionalOps 跳过，不交给 Create 解码。

## 3. 七个失效标签和一项复核

仅改 `kubejs/data/create/tags/block/non_movable.json`，新增 `kubejs/server_scripts/tags/pack_st01_tag_fixes.js`。`evidence/tag-errors.txt` 快照列出八个旧标签，实际可见行以标题为主；以下归因按本包 JAR 路径、注册类、资源与仓库 JSON 复核，不把旧标题行当成逐项来源证据。

| 标签 | registry | 根因与处理 |
|---|---|---|
| `create:non_movable` | block | 无单一 `tfc:sluice`；`#tfc:barrels` 和 `#tfc:sluices` 是 item 标签。改为真实 `wood/sluice/<木种>`、`wood/barrel/<木种>`，各 TFC 20 + AFC 14 + Beneath 2；附属用 `required:false` 避免缺附属时拖垮保护。IE 12.4.2-194 没有 alloy_kiln 方块；`IEMultiblockLogic`、blockstates、英文 Alloy Kiln 均指向 `immersiveengineering:alloy_smelter`。仍 `replace:false`，原其它 76 项和已有 IE 动态保护不动 |
| `create:safe_nbt` | block | tracks_plus 1.0.6b2 的 modId 确是 `tracks`。有残留 blockstates，但 `TracksBlocks` 只注册 `track_mount`；`TracksItems` 将 `suspension_track`、`track_drive_wheel` 注册为物品。只清除这两个未注册方块，保留 mount 和物品。扫描含嵌套 JAR 的目标标签，没发现两者在 `non_movable`，不凭空禁移底座 |
| `carryon:block_blacklist` | block | Cookery 1.7.0 写入未注册的 `kalc/quark/` 家具，精确检查 `cook_stool/chair/table` × `ancient/azalea/blossom` 九项，仅移除缺项。Cookery 141 → 132，Tavern、SBU 等其它来源不覆盖；未改 Carry On TOML |
| `kaleidoscope_cookery:cookery_mod_items` | item | 同一组九项，按物品注册表独立检查，228 → 219 |
| `woodencog:unburnable` | **item** | 不是 block。JAR 是 `tags/item/unburnable.json`，`ModTags$Items.UNBURNABLE` 也是 Item。Wooden Cog 1.2.18 无 `fireclay_crucible`，机械臂交互直接识别 TFC `CrucibleBlock`；缺项换为 `tfc:crucible` |
| `tfc:unfired_pottery` | item | 移除 Wooden Cog 的 `unfired_fireclay_crucible` 残留。TFC 本身的 62 项已包含 `tfc:ceramic/unfired_crucible`，不重复添加 |
| `tfcsbu:forge_tools` | item | 不在仓库 JSON，在 tfcsbu 0.4.1 JAR。唯一贡献为未装女仆模组的 `touhou_little_maid:smart_slab_has_maid`，仅在缺失时去掉。允许空标签；`ForgingUpgradeLogicContainer$2.mayPlace` 另有锤子标签判断，不添加无关工具 |
| `kubejs:heavy_vehicles`（旧问题） | item | 先前 `cea3884` 已调整。当前 18 项船 / 竹筏，`pale_oak` 0 项；未改，不计入本次七项 |

已对照 `tags/block.js`、`item.js`、`worldgen.js`。build.381 `TagLoaderMixin` 在 `load` 返回时经 `TagLoaderKJS` 执行标签事件或预录动作，再缓存标签。`TagEventFilter.remove` 直接匹配原始非标签条目 ID，能移除尚未解析的无效引用；`Registry.of('minecraft:block' / 'minecraft:item').contains(id)` 通过 `RegistryWrapper` 查注册表而非看模型。未整表替换或清空其它来源。

## 4. 日志过滤未交付：后续部署条件

原 `evidence/logging-and-counts.md` 为 368,787 行 Region$Point；来源是 Eratosthenes 4.0.1 的 PointMixin，不是 `estfc.debugLogs`。本批未移除模组，`debugLogs=false` 不变。预取下调可减少请求压力，但不会精确过滤消息。

**本次没有 XML，不要直接添加下列参数。** 后续需先交付并用 `xml.etree.ElementTree.parse` 校验 `config/tfcr/log4j2-tfcr.xml`，保留控制台和 `logs/latest.log` 归档，限 `net.dries007.tfc.world.region.Region$Point` 的指定消息。届时备份实例配置，在 PCL 当前实例的版本隔离设置 → 启动设置 → JVM / Java 参数（不是游戏参数）加一个完整参数，例如 `"-Dlog4j.configurationFile=E:/TFCR2 1.1/.minecraft/versions/tfcr211/config/tfcr/log4j2-tfcr.xml"`，沙盒换成本实例绝对路径。版本 JSON 自带 `-Dlog4j.configurationFile=${path}`，需确认最终 JVM 命令以自定义路径为唯一或最后一个同名参数；被启动器覆盖则不生效。不要改共享 Mojang 文件。回滚时去掉实例参数。

## 5. 静态验证与外部 Kimi 检查清单

执行结果（未运行游戏）：

- `git diff --check 98c467f HEAD` 及各批 `git diff --cached --check` 无错误；三批共 20 个运行文件。
- Python 3.12 `json.loads`：16/16；`tomllib.loads` 读取基线和工作树，打印嵌套值、断言节 / 键集合不变，26 + 13 + 4 = 43 键变化，见上表；Voxy / Roxy 默认开关断言通过。
- Python zipfile：日志去重 ID = 参考清单 = 同路径覆盖 15/15；7 条有效意图、8 条恒假条件。28 个不同物品 ID 中 27 个有模组物品模型，原版 `minecraft:quartz` 由 Beneath `enchanting_cost/tier_2` 物品清单和 Create `splashing/soul_sand` 交叉确认；渲染树苗另有 blockstate。无新增配方标签输入、无同 ID 脚本重建。
- `node --check kubejs/server_scripts/tags/pack_st01_tag_fixes.js` 通过；无新配方 JS。Node 模拟两种注册状态，Python 回放到参考 JAR 标签，缺项场景 23 remove / 1 add，若目标全部已注册则 0 操作。回放余项有对应模型 / blockstates。`non_movable` 79 → 149，73 个新 ID 均有 blockstates；现有两个嵌套标签有 block 文件。此模拟不等同实机 TagLoader。
- `re.compile(r'.*canceled (?:land|island|mountain) at point.*')` 单独测试：land（`-6 -237 0.0`）、island、mountain 三例匹配，`Loading 100 blocks`、`canceled city at point: ...` 两例不匹配。**XML 解析未执行，刷屏未验收。**

外部复测：先备份沙盒配置、脚本、数据和存档。用 `git diff --name-only 98c467f 0c849a2 -- config kubejs` 取得这 20 个文件，按相对路径同步，不能覆盖其它批次。完全重启并进入隔离测试世界；在实例目录对本次 `logs/latest.log` 执行（grep 无匹配时退出码 1）：

```bash
grep -Ec 'Error parsing recipe (woodencog:(welding/red_?steel|milling/quartz|cutting/(slab|stair)/)|tfc_cloche_compat:cloche/afc_tree_mpingo_blackwood|kaleidoscopetfctavern:crafting/shapless/kaleidoscope_tavern_sandwich_board_rose|firmalife:crafting/unjarring_food/raw_honey)' logs/latest.log
grep -Fc "Couldn't load tag" logs/latest.log
grep -E 'KubeJS.*ERROR|ERROR.*KubeJS|pack_st01_tag_fixes|IE multiblock parts marked non_movable' logs/latest.log
grep -Ec 'Region\$Point.*canceled (land|island|mountain) at point' logs/latest.log
tail -n 20 logs/latest.log
```

1. 目标配方错误预期 **0**，条件跳过八条不是失败。检查 JEI / EMI 和实机：3 个焊接、石英岩研磨、Mpingo 玻璃罩、玫瑰底板；装罐再开罐须得 8 生蜂蜜，返 1 带盖空罐并继承盖型。八条旧锯切应不可见，现有 TFC 泥砖工作台 / 凿刻可用。
2. `Couldn't load tag` 预期 **0**，KubeJS 相关脚本错误 0。用机械结构试移各材质洗矿槽、桶、成型合金窑应受阻；检查履带底座保留 safe_nbt，Carry On 仍拦有效家具、厨具，核对坩埚与未烧陶器、锻造锤。
3. 远景验收必须另用 **开启 Voxy** 的副本。检查寒冷湿润地带、海拔过渡和暖区，在季节变化、睡眠、移动、重登后近远雪线及融雪刷新；对比预热耗时、线程及 TPS，检查 TFC 作物、骨粉、温室、日历、动物、蜜蜂、钓鱼与 Cold Sweat 无新增 ES 限制。
4. 目前仅记录刷屏基准，不预期过滤归零。后续 XML 部署后，在有新区域生成的相同场景复测 `canceled ... at point` 应为 **0**，同时核对控制台、latest.log 持续写入、其它 INFO / WARN / ERROR 与滚动归档正常。
