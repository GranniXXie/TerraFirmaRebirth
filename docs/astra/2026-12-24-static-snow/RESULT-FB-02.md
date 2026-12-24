# FB-02 结果：配方、流体、热量与自动化

**在预算检查点收尾，部分完成。** 分支 `astra/static-snow-20261224`，起点 `dba3054d522b81e554d76cf432e59a511799e772`。依据 [tfcr211 清单](context/feedback/current-mod-jar-filenames.txt)、[交接](context/HANDOFF-KIMI-20261223.md)和[玩家复查表](context/feedback/1.1.0-feedback.md)，不用旧 manifest 判版本。

| 层次 | 状态 |
| --- | --- |
| 仓库 | 5 个实现提交，11 个文件；另更新[台账](ledger/feedback-ledger.json)和本报告。20 项有本轮审查记录，不等于 20 项已修。 |
| 本地快照／官服 | 未部署。交接中已有的版本变化和温度显示类重编不是本轮修复。公开发行数据不代替本地定制 JAR。 |
| 重启／加载 | 未运行游戏。需要新日志确认脚本、配方、标签、热数据及查看器加载；旧日志不作为验收。 |
| 实机／隔离服 | 全部待测。下文的数量、分支与阈值是静态依据或测试预期，不是运行记录。 |

**优先复核 F021**：这是防止自动合成吞工具的保护，不是给机器补返还算法；也会影响机械合成器。**未落地**：F023 任务谓词、F030 焦炭块入炉、F033 石台阶兼容、F037 岩浆块水洗。F022 未确认唯一故障路径，F024 有标签替代路径。不重做 FB-01，不改 FB-03 四语、FB-04 Discord、FB-05 稳定性或 ST-01。

## 同步和回退

停服并退出客户端。在 `instance-backups/` 中按时间备份 `tfcr211` 副本、隔离世界及两端目标文件，记录哈希和原不存在路径。按组同步到测试副本及相同模组版本的隔离服，不整包覆盖。若有本地后改，先比较差异。每组完整重启，核查两端 KubeJS、RecipeManager、标签缺项、重复 ID、TFC 数据同步及 JEI／EMI。回退时恢复该组备份，原不存在的新增文件直接删除；重新启动后用对照世界复测。

| 实现提交 | 相对实例根目录的文件 |
| --- | --- |
| `fbc3a08` F016 | `kubejs/data/kaleidoscopetfctavern/recipe/glassworking/kaleidoscope_tavernempty_bottle_1.json` 至 `_4.json`（新增 4 个同 ID 覆盖） |
| `fb93738` F017、F019 | `kubejs/server_scripts/recipes/create/create.js`、`kubejs/server_scripts/tags/fluid.js` |
| `611959f` F019、F059、F062 | `kubejs/server_scripts/recipes/fluid_bucket_fixes.js`（保留 FB-01 制酸） |
| `f51ffd5` F020、F045 | `kubejs/data/immersiveengineering/tfc/item_heat/dust_hop_graphite.json`、`kubejs/data/tfcbetterbf/tfc/item_heat/insulation.json`（新增） |
| `51a8ec9` F021 | `kubejs/data/create/tags/recipe_serializer/automation_ignore.json`（新增）、`kubejs/server_scripts/recipes/tfc/stone_processing.js`（仅说明） |

## F015

**不提高热阻。** [FirmaLifeHardCore 0.3.4-beta](https://modrinth.com/mod/firmalifehardcore/version/XAFuUiiA) 的 `ThermalConductivity.getResistance` 按高、中、低查方块标签；[快照配置](../../../config/firmalifehardcore-server.toml)依次为 **0.75、0.55、0.25**。高档 `#firmalife:cellar_insulation` 是密封砖系列 6 项；中档有 `#tfc:mud_bricks`（8 种 TFC 整砖及原版泥砖）与 `#firmalifehardcore:reinforced_soils`（16 项）。[本包追加](../../../kubejs/data/firmalifehardcore/tags/block/thermal_insulation/medium.json)不替换上游。不能把光滑泥砖、楼梯和温室等级一起推成中档。

任务 `5D2476EFA33AE63A` 四语仍把泥砖、支撑土写成高档，后段还称支撑土顶级；文中 15×5 与配置的水平／竖直检测跨度 24／8 也不同。FB-03 分开核实手册、墙体、门及实际可建尺寸。实测固定朝向、环境、门、内部空间，每次只换一种墙，等扫描后记录热阻及有效温度。

## F016

[TFC 4.2.16](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/recipes/GlassworkingRecipe.java) 同时比较完整步骤和玻璃原料，吹管每步结束即可结算。仅把[森罗移植版](https://github.com/GranniXXie/kaleidoscopetfctavern-TFCR/releases/tag/1.0.0-TFCR)的四条改成 **吹、夹、吹、锯**，各产 1 `kaleidoscope_tavern:empty_bottle`，没有增加工具或原料。逐一测试：

| 尾号／原料 | 原工序「吹、吹、夹、锯」应保留的 FirmaLife 产物 |
| --- | --- |
| 1 `tfc:olivine_glass_batch` | `firmalife:empty_olivine_wine_bottle` ×1 |
| 2 `tfc:volcanic_glass_batch` | `firmalife:empty_volcanic_wine_bottle` ×1 |
| 3 `tfc:silica_glass_batch` | `firmalife:wine_glass` ×6 |
| 4 `tfc:hematitic_glass_batch` | `firmalife:empty_hematitic_wine_bottle` ×1 |

比较 [FirmaLife 3.0.16](https://github.com/eerussianguy/firmalife/tree/v3.0.16/src/generated/resources/data/firmalife/recipe/glassworking)、[TFC+IE 2.2.0](https://modrinth.com/mod/tfc-ie-crossover/version/HvvVI1ak)、TFC 和移植版共 60+5+4+4 条；另查 [Glass Workshop 0.0.3](https://modrinth.com/mod/tfc-glass-workshop/version/W2vRxFfW) 的压制为另一类型。展开玻璃标签后，样本中 159 个原料／步骤组合的重复组从 4 降至 0，也无提前结算的前缀冲突。未取得实例全部模组的最终配方表。进服再查四组新旧工序、TFC「吹、夹、锯」瓶及查看器；不涉及 D11 的任务颜色。

## F017

`create:sequenced_assembly/pulp` 仍用 `#kubejs:latex_logs`，压印后给 `kubejs:unfinished_pulp` 注液一次，仍为 **200 mB**、一轮一份 `create:pulp`。使用 [Create 6.0.10 注液](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/main/java/com/simibubi/create/content/fluids/spout/FillingBySpout.java)支持的 `neoforge:tag` + `tfc:any_fresh_water`。按 [TFC 标签](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/data/java/net/dries007/tfc/data/providers/BuiltinFluidTags.java)只含原版水、流动水和 `tfc:river_water`，不含海水及温泉；`tfc:fresh_water` 只有原版水。[河水方块取水](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/blocks/RiverWaterBlock.java)可以直接给原版水，所以没有认定全部旧河水管线失败。

实测先记录静水、河道、泵出口、管内及注液器实际 ID，再跑 199／200／400 mB，检查中间态、耗量及连续两轮产物；盐水、温泉水应拒绝。不要从木桶取水推断管道内容。

## F018

[上游 3.0.16](https://github.com/eerussianguy/firmalife/releases/tag/v3.0.16) 有喷头修订，仅列版本可能修复。快照 `usePipesForSprinklers=true`；硬核版 `SprinklerBlockEntityMixin` 还介入管网寻路和泵检查，配置每周期 5 mB、`pipeMaxCost=64`。同泵速、满水、短直管和有效温室对照原设施，记录泵存量、朝向、每周期耗水及根部湿度；跳时和喷头动画分开判断。

## F019

两条[浆果配方](../../../kubejs/server_scripts/recipes/tavern_berry.js)共用 `kaleidoscope_tavern:sweet_berries_juice`。移植版向 TFC 两个容器标签加的是 `#kaleidoscopetfctavern:grape_juice`，并不含该源流体。现在仅追加到 `tfc:usable_in_wooden_bucket` 与 `tfc:usable_in_barrel`；不改酒配方、饮用／葡萄汁标签或钢桶。TFC 木桶和大桶用不同白名单，不能由其推断森罗酒桶可交互。

[森罗酒馆 1.2.0](https://modrinth.com/mod/kaleidoscopetavern/version/W9ILsQt7) `PressingTubRecipeSerializer` 默认 125 mB；移植版 `PressingTubBlockEntityMixin` 取液前要求至少 1000 mB 并检查物品流体能力。`BarrelBlockEntity.addIngredient` 有 4000 mB 满量检查。用同台果盆对照甜浆果汁与移植版葡萄汁：先不足量，再满 1000 mB，用空木桶取液，另测 TFC 大桶储存、管道与注液器；向空森罗酒桶先注满再加相应浆果、空瓶，逐段记录液量、容器数量与成品，重登核对。未验证管道是否能直接访问果盆。

## F020

[HeatDefinition](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/component/heat/HeatDefinition.java) 与加热配方是两套数据。[ItemStackHooks](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/component/ItemStackHooks.java) 根据定义附加热组件；木炭炉输入检查 `HeatCapability.has`。按 TFC `powder/flux` 粉料先例取热容 **0.7**，仅匹配 `immersiveengineering:dust_hop_graphite`，不改普通石墨粉。保留 `tfc:heating/hop_graphite_ingot` 1540°C → `immersiveengineering:ingot_hop_graphite`，不授予锻焊温度。0.7 是本包选用的参照值，不是实测物性。

先比较新粉、旧存货和可热粉料的组件，测有风箱木炭炉的入槽、升温、阈值前后和单份成品；坩埚另测。任务 `697A86EBB3FDC50C` 的[电极路线](https://github.com/BluSunrize/ImmersiveEngineering/blob/583a182549d284a35c813b55ac2a0d1fddcf945a/src/generated/resources/data/immersiveengineering/recipe/bottling/graphite_electrode.json)仍用杆模具、4 份 HOP 粉、1000 mB 杂酚油，不要求先制锭。回归破碎机锭转粉、模具返还与任务进度。

## F021

- 工作台：TFC `crafting/brick/andesite`、`crafting/bone_needle`、FirmaLife `crafting/pineapple_fiber` 用主工具和 `tfc:damage_crafting_remainder`。原配方、主输入、耐久和 ID 不变。
- 自动无序合成：[BasinRecipe](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/main/java/com/simibubi/create/content/processing/basin/BasinRecipe.java) 用 [DummyCraftingContainer](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/main/java/com/simibubi/create/foundation/recipe/DummyCraftingContainer.java) 计算余物。其父容器是 0×0，另存的 `inv` 没有改写宽高。核对 Minecraft 1.21.1 官方映射与类：`CraftingContainer.asCraftInput` 经 `asPositionedCraftInput` 调 `CraftingInput.ofPositioned`，任一维为零就返回空输入。[TFC 高级无序配方](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/recipes/AdvancedShapelessRecipe.java) 此时取不到主工具。这是源码路径风险，尚未在整包复现。
- 防护：仅向 `create:automation_ignore` **配方序列化器**标签追加 `tfc:advanced_shapeless_crafting`，不全关 `allowShapelessInMixer`，也不批量改名破坏手册引用。[搅拌器](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/main/java/com/simibubi/create/content/kinetics/mixer/MechanicalMixerBlockEntity.java)与 `RecipeGridHandler` 都查 `shouldIgnoreInAutomation`。这不只影响凿子、小刀：抽查的 508 个高级无序 JSON 中，209 个凿子、34 个刀、190 个其他损耗余物、75 个动态结果；是源数据样本，不是最终加载数。自动使用这类手工配方的旧线可能停机，必须先测。若阻断必要路线，先回退本组并记录配方 ID，不要把全局工具改成无损。
- 机械手：[BeltDeployerCallbacks](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/main/java/com/simibubi/create/content/kinetics/deployer/BeltDeployerCallbacks.java) 对有耐久的手持物走 `hurtAndBreak(1, …)`；没有加会跳过耐久的 `keep_held_item`。本包现有 20 种岩性、普通／苔藓碎石两路保留。

测试：未附魔新铜凿、锻铁凿分别用普通／苔藓安山岩碎石，工作台与机械手一次应出一砖、工具扣一次耐久；小刀另用骨针与未腐干菠萝验证。搅拌盆误投及机械合成器应不再自动执行上述高级无序配方，不应吞料。检查末次耐久、输出槽、地面和重登。原版普通无序、显式搅拌、序列组装及现有自动线做负回归；未声称修复所有工作台或附属工具问题。

## F022

**保留现有配置，待区分两种判定。** Create `HeatCondition` 普通加热接受 FADING 及以上，超级必须 SEETHING。`create:mixing/kaolinite` 明确要求超级档（3 高岭土 → 1 高岭石粉）。[Wooden Cog 1.2.18 TFCR](https://github.com/GranniXXie/woodencog-TFCR/blob/1043ac4232a4650d2739c46db3dc9156bac74233/src/main/java/net/chauvedev/woodencog/mixin/heat/MixinBasinBlockEntity.java) 对普通 Create 配方用木炭炉方块 `HEAT` 档位；`CogUtil` 按 `(档位−1)/6×2000` 映射，[配置](../../../config/woodencog-common.toml)的 FADING／KINDLED／SEETHING 为 750／1350／2000。按 TFC `CharcoalForgeBlockEntity` 的 1600°C 可视满刻度换算，第 7 档才到超级；这不是要求木炭炉的实温达到 2000°C。Wooden Cog 自己的 `HeatedBasinRecipe` 另读热源温度。

[Create Liquid Fuel 3.0.0](https://modrinth.com/mod/create-liquid-fuel/version/rLn2bDVE) 的 `LiquidFuels.get` 优先查 `data_maps/fluid/liquid_fuel.json`，仍有 `compat/` 旧加载器与回退。现有三份兼容文件的生物柴油／杂酚油／高能生物柴油为 24／12／36、每次 1，仅高能为 `superHeat:true`。不能由旧格式推断全部失效，亦不能用便携引擎或另一目录的 `biodiesol.json` 证明工作盆超级加热。

隔离测同盆同转速空载、烈焰蛋糕、普通与高能生物柴油（分别从冷机开始）、木炭炉 6／7 档；固定高岭土配方，另跑普通加热对照。记录输入数、液量、燃烧室方块状态、温度、结构通风、转速及成品，检查旧配置告警和实际映射，勿只看动画。尚未迁移数据映射或改热档。

## F023

**任务条件未改。** [章节](../../../config/ftbquests/quests/chapters/4F8BDDA81B610A6E.snbt) `426E11D4D6257FD2` 三个必做子项，并非整个任务只收一路。`5D2E03F3790B1001` 标为任意石砖，实际只认 `rnr:brick_road`、其台阶与楼梯。另两项 `231920BF7ED9DCE8`、`6A8B851E088706C9` 的 `flagstone_road_items` 和 `cobble_road_items` 是 **材料**，不是成路。[RnR 1.0.4](https://modrinth.com/mod/roads-and-roofs-tfc/version/xbtrNvLp) `#rnr:sett_road_items` 有 21 种 `tfc:brick/*`；`block_mod/rock/sett_road/andesite` 用石砖在 `rnr:base_course` 上铺路，红砖路则用 `minecraft:brick`。后续应核准按材料收集并保留旧判定，勿把方块标签当物品标签。用旧进度与新角色分别测红砖路、安山岩砖、石砖成路、石子和石板，逐子项记录；核查 JEI 方块交互及 EMI 展示，不能由任务图标推断缺配方。

## F024

**不解禁 9 锭压块或模具。** 读取 [Advanced TFC Tech 3.3](https://www.curseforge.com/minecraft/mc-mods/advanced-tfc-tech-unofficial/files/8479012)、TFC+IE 2.2.0 的电弧炉覆盖及 IE 12.4.2-194 结构 NBT，按调色板及方块索引计数：

| 结构 | `storage_steel` | `sheetmetal_steel`（整块，不含半砖） |
| --- | ---: | ---: |
| 谷物磨粉机 `grist_mill` | 1 | 3 |
| 电弧炉 `arcfurnace` | 6 | 8 |
| 挖掘机本体 `excavator` | 0 | 16 |
| 斗轮 `bucket_wheel` | 9 | 0 |

完整挖掘机合计 9／16，不再重复加斗轮。电弧炉覆盖另有 27 `tfc:fire_bricks`。磨粉机也走 `IETemplateMultiblock`。[IE 匹配器](https://github.com/BluSunrize/ImmersiveEngineering/blob/583a182549d284a35c813b55ac2a0d1fddcf945a/src/main/java/blusunrize/immersiveengineering/common/blocks/multiblocks/IEMultiblocks.java) 注册金属 storage 和 sheetmetal 两类方块标签，共同标签的 allow(2) 优先于普通方块不同的 deny(1)。IE `storage_steel` 与 TFC `metal/block/steel` 共有 **方块** `#c:storage_blocks/steel`，并不能拿它们替代 sheetmetal 槽。

生存先按 `tfc:crafting/metal/block/steel` 用 4 钢薄板、1 木板、锤制 8 块；回熔标签每块 100 mB。TFC+IE 禁掉 IE 直接压缩／解压，本包另删压块与模具。先核实际方块标签，用镀钢块替换上述 storage 位逐台成型、拆解并清点回收，另以 IE 原块作隔离对照；失败记录槽位、朝向、实际 ID。B18 另需缺件的高炉分支和部件名，不能用电弧炉模板代推。

## 相关 P1 核对

### F028

硬核版 `CellarInventoryHelper.tierFromTemperature` 先判 ≤0、再 ≤8、再 ≤16°C，0°C 也进第三档。不能排除有效温度、刷新或显示差异。用同批食物在 1、0、−1°C 比较实际剩余寿命、特质与重登结果；不改阈值。

### F030

TFC 木炭炉先查 `#tfc:forge_fuel`，再查燃料数据。烟煤在 `#minecraft:coals`；TFC+IE 有 `immersiveengineering:coal_coke` 和 `immersiveengineering:coke` 两份 1550°C 数据，但其入炉标签只追加前者，所查合并源未见块。后续先核最终标签；本轮未补。用木炭、烟煤、焦炭和压制块分别测入槽、时间、温度。Create 燃烧室走独立的燃料映射／物品燃烧时间，另测，不改高炉燃料。

### F033

原版 `minecraft:grindstone` 直接写 `minecraft:stone_slab`，Create `sequenced_assembly/track` 用 `#create:sleepers`（上游为原版石、平滑石、安山岩台阶）。TFC `#c:stones/smooth_slabs` 有 21 项。未改配方；先核实例是否移除了原版配方及最终标签，用原版、TFC 安山岩及另一岩性平滑半砖分测两个入口。

### F037

Create `splashing/magma_block` 单收 `minecraft:magma_block` 产 1 黑曜石。TFC 有 7 种岩浆块物品（含流纹岩）；包内烹饪用的方块标签不等于水洗物品输入。未新增配方。用同风扇比对原版和七种 `tfc:rock/magma/*`，先查最终冲突和输出。

### F045

[定制高炉 2.0.0](https://github.com/GranniXXie/tfcbetterbf-TFCR/releases/tag/1.21.1-2.0.0-TFCR) 的保温板由 3 锻铁薄板和助焊剂合成，物品构造未附热组件。仅补 `tfcbetterbf:insulation` 热容 **17.142857**，参照 TFC `wrought_iron/parts_600`，不添加锻焊能力。保留现有删除和 `tfc:heating/insulation` 的 1535°C → 600 mB 铸铁。对照篝火、风箱木炭炉、坩埚，记录入槽、实温、容器容量与金属回收量；另测冷板用于耐火砖和任务识别。不是降低熔点。

### F058

`dough_mixing.js` 仍有六谷物各两条显式混合：面粉加 100 mB 水产 1 粗面团，面粉加 100 mB 酵种液和 `#tfc:foods/sweeteners` 产 2 面包面团。F021 会排除手工高级无序回退，未改显式配方。查最终甜味剂标签，分别用糖、原蜜、漏甜味剂和错液跑小麦，记录实际配方 ID、液量、产物及显示。

### F059

水、岩浆拦截、变压器油、植物油四个显式注液输入原来只查物品，存在覆盖已装内容的风险。按 [NeoForge 21.1.268](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.268/) `DataComponentIngredient` 的严格比较，改成匹配只有默认组件的木桶，非默认桶仍须测 Create 通用能力路径。变压器、稳压器、六氟化硫断路器仍要求木桶中 1000 mB 变压器油。分别测空桶、半桶、满果汁桶、错油、改名和钢桶，记录注排液、合成及余桶；不据此断言原有显示问题已修。

### F062

仅保护木桶显式注液入口，不开放铁桶、熔岩或钢桶白名单。木桶容量 1000 mB，手取和注液器分开测，分别记录静水、流动河水、海水所得组件，检查原液不被覆盖、FB-01 制酸仍只消耗标准水木桶。纸浆规则见 F017。

### F104

[实际熏制配方](https://github.com/eerussianguy/firmalife/blob/v3.0.16/src/generated/resources/data/firmalife/recipe/smoking/smoke_meats.json) 要求 `#c:foods/raw_meat`、未腐、未熏和 `tfc:brined`，仅撒盐不等于卤制。配置 `smokingFirepitRange=6`；同批生肉、盐腌肉、带卤制特质的肉从正下方近距离篝火开始，再测距离边界。不改配方或手册。

### F111

当前 `tfc_stone_types` 仅列 20 种，`stone_processing.js` 未循环到 TFC 4.2.16 的凝灰岩 `tuff`。不能据此认定就是玩家所指机器。补机器和配方 ID，安山岩、凝灰岩和另一岩性分别比对沙砾粉碎与原石压实，查重复配方后再判断。未扩全局石材标签。

## 静态验证记录

- Python 严格解析 7 份变更 JSON，`tomllib` 读取 7 份相关配置；4 个改动脚本 `node --check`。检查玻璃完整步骤、标签展开与前缀；抽查公开版本及包内既有 506 份 `item_heat` 定义和相关物品标签，未找到覆盖新增两物的定义。公开源码、发行数据、类及结构均只读分析，不提交归档。
- Node 模拟事件收集显式定义，对照起点：纸浆只有液体谓词变化，果汁仅加两个容器标签，11 种浆果与两条酒馆配方保留。桶脚本 29 条注册、30 条移除，除四个空桶条件外不变；另核对 40 条部署与 13 条原生搅拌（含蓝冰）声明。模拟不代表 KubeJS 或模组实际加载。
- 核对 `ServerEvents.recipes` 的通用、Create、TFC、IE 删除及相关 ID／输出过滤：`create:mixing/cardboard_pulp` 不是本次纸浆序列；未发现删除四条森罗吹制或两条目标加热 ID 的规则。保留保温板原 ID 去重、原版熔炼／金属拆压限制、FB-01 板材输入与制酸包装。最终有效配方、脚本顺序与标签成员仍须冷启动核查。
- 台账按原 159 个唯一 ID、枚举、证据和实现提交核查；无实机通过标记。`git diff --check` 与文件范围检查；未改任务文件、文案、JAR、服务器、存档或其它批次结果。
