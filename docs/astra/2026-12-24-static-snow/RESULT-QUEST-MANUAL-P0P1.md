# QUEST-MANUAL-P0P1 · P0 远端检查点

基线 `89d8022`，分支 `astra/quest-manual-p0p1-20261224`。手册及任务提交 `0f4dd70cc75d1285eb89209f6c2795a108b030b6` 已显式推送，`ls-remote` 与本地一致。收到预算检查点后不再开 P1。**本轮未实机进游戏验收，需外部执行者合并后启动客户端验证。** 没有部署实例、改 JAR、配方、热阻数值、章节结构、任务条件或奖励。

## P0-1 · 实际路径与覆盖

以 `assets/tfc/patchouli_books/field_guide/<语言>/entries/` 为相对根，仓库资源前缀 `kubejs/`。按环境快照核对 TFC 4.2.16、Firmalife 3.0.16、`firmalifehardcore-neoforge-0.3.4-beta-tfc4.2.16-fix.jar`，三份 JAR 的 SHA-256 一致。只读 zip 和 JDK 21 javap，不从旧 manifest 推断运行版本。

- Firmalife JAR 中、英、俄、日、繁中各有 `firmalife/` 下 31 项（省略 .json），无西语：`beekeeping`、`beekeeping_reference`、`berry_bushes`、`bread`、`burritos_and_tacos`、`cellar`、`cheese`、`chocolate`、`climate_station`、`differences_from_tfc`、`drying`、`food_shelves`、`fruit_trees`、`greenhouse`、`greenhouse_crops`、`hangers`、`herbs_and_spices`、`irrigation`、`jarbnet`、`mixing_bowl`、`more_fertilizer`、`oven_appliances`、`ovens`、`pasta`、`pie`、`pizza`、`planters`、`smoking`、`stainless_steel`、`wine`、`wine_consumption`。
- HardCore JAR 中英各有 `firmalifehardcore/{climate_station,greenhouse,cellar,irrigation}`。基线仓库已有中文 `firmalife/{climate_station,greenhouse,cellar,irrigation,planters}`，中英俄 `firmalife/fruit_trees`，四语 HardCore 温室及中英 HardCore 地窖、中文钢页。以 `89d8022` 为基础，保留其 24/8、四语蜂箱页内容及 Animal Harness 清单。未改果树。
- 本次四语同路径覆盖上述五个旧页、四个 HardCore 页、`firmalife/greenhouse_crops`、`firmalife/wine`、`metalworking/steel`。新语言沿用 JAR 英文条目 ID，不另建条目。保留配方、原锚点和示意图；旧图标明忽略气象站。HardCore 的 `data/firmalife/recipe/crafting/climate_station.json` 为 `{}`，原 crafting 页保留 ID 并设 `flag: !mod:firmalifehardcore`，避免展示停用配方；Patchouli 93 的 `BookEntry.build` 在建页前检查 `BookPage.canAdd`，`PatchouliConfig` 支持取反和 `mod:`。
- 作物表原先在中俄也夹带英文并按材质设门槛。保留 8 表、6 类锚点、56 行及动态 N/P/K，对照 `data/firmalife/firmalife/plantable/*.json` 核盆型。去掉旧等级列，按 TFC `TableComponent` 用 `columns: 1` 表示首列外再一列。修 `wine` 指向 `firmalife/greenhouse#treated_lumber`，种植页及作物表指向 `food/crops`、`food/fertilizers`；中文罐头柜及制陶旧链分别改到 `mechanics/jarring` 和 `core_mechanics/climate#rainfall`。

### 结构与任务

- `CellarDetector.detectOne/updateBounds/calculateThermal` 检测空间；`CellarSpace.isGreenhouse` 看 canopyRatio ≥ glassRatio，`CellarTracker.broadcastToContainers` 给温室接收方传 `Integer.MAX_VALUE`，没有材质升级要求。`config/firmalifehardcore-server.toml` 为水平 24、竖直 8，见天合格顶 ≥ 50%，温室基准 4 + 40p，非温室 4°C。有效室温 = 基准 + (室外 − 基准) × (1 − 平均热阻)。屋顶标签合并原版普通/染色玻璃块、TFC 浇筑玻璃及专用屋顶，不把普通墙板当采光顶。
- `35EDA0570B25B5B7` 仍要分别收集温室方块、普通或染色玻璃块、种植盆。任务检查持有，不要求建筑必须放盆。`greenhouse_receivers` 包括盆与两种洒水器；`CellarTracker.tick` 重检时可能丢弃两类接收方皆空的空间，不承诺空房持续可查。同步 `746A9E679F0E48FA`、`1DD8C59B7FC94A8A`。蜂箱仍按上一轮双端补丁说明；`/flhc cellar info` 原注册需权限 2。保留锄头、Jade、`/flbg refresh` 半径 12 提示。
- `5D2476EFA33AE63A` 也残留旧 15/5，已对齐。热阻高 0.75 密封砖系列、中 0.55 泥砖整块/带支撑土/石/土/木等、低 0.25 玻璃/金属块等。前后相邻双门倍率 4× 只作用于门。`2949C7D752F14BA5` 同步管网搜索上限 64 步（不是扬程），储水 500 + 500 × 最多 3 箱，每喷 5 mB；核 `SprinklerBlockEntityMixin` 的泵压和两种洒水器上下各自 6 层、每层 5×5。

**F028 静态风险，未修机制。** `CellarInventoryHelper.tierFromTemperature` 按 16/8/0°C（含边界）返回 1/2/3；`CellarTracker` 传递该整数。然而 `traitForTier`、`FoodShelfBlockEntityMixin.onGetFoodTrait` 和 `HangerBlockEntityMixin` 的 switch 只显式处理 1、2，分别取后缀 `_2`、`_3`，3 走默认基础特质。这可能解释 0°C 附近的倒退。文案仅据实写温度档位，不保证第三档实际效果最强。另行核对运行中的 mixin、各特质与实际寿命，不应据此改阈值或宣称已修。

## P0-2 · F108

`TerraFirmaCraft-NeoForge-1.21.1-4.2.16.jar` 内 `data/tfc/recipe/alloy/weak_blue_steel.json` 的 `contents[].min/max`：黑钢 0.50–0.55、钢 0.20–0.25、铋铜 0.10–0.15、纹银 0.10–0.15。英俄原文正确，西语有物品本地化 `plata esterlina` 但无独立原书页，也没发现另一个误写纯银的西语钢页。现四语第 8 页和任务 `551595D5332986B2` 都按该顺序列百分比及 **50/25/15/10 = 100%**。西语 `2121C8FA109E1C34` 统一用词。保留 14 页结构、锚点、砧与焊接配方、物品页码映射，补译俄语原文中的两段英文。

## 静态自检

系统临时目录 Python 脚本复用仓内 `tools/check-pack-harness.py` 的 SNBT 解析器，另逐字符检查转义与括号，用 `graphlib.TopologicalSorter` 排序，解码四语跳转组件；`json.loads` 汇总环境快照顶层 JAR 中四语 field_guide 与工作树，同语言覆盖、缺页回退英文，逐链接校验，和 `89d8022` 对照。输出（语言顺序中、英、俄、西）：

```text
SNBT 45 balanced=OK unique IDs 2524 chapters 36 quests 759 dependencies 767 quest_links 2 dangling=0 cycles=0
4 locales keys 1992 each; missing=0; changed [6, 6, 8, 8] change_page OK [4, 4, 4, 4]
Patchouli JSON repo 97 modified/new 50 incl new 37 pages 458
repo effective links 422 all incoming FL/HC 315 categories/targets broken=0; other JAR unresolved pre/post [(82, 76), (29, 25), (80, 76), (29, 25)]
modified links 303 anchors 48 recipe pages Counter({'patchouli:crafting': 93, 'tfc:knapping_recipe': 14, 'tfc:anvil_recipe': 12, 'tfc:welding_recipe': 12, 'tfc:glassworking_recipe': 4, 'tfc:heat_recipe': 1}) missing base recipes [] path/anchor/recipe mappings lost=0
Weak blue steel [(50, 55), (20, 25), (10, 15), (10, 15)] [50, 25, 15, 10] x 4 OK; greenhouse/cellar 24/8, roof 50%, hive tips, 56 crop rows x 4 OK
manifest 1.1.0release Harness 1837400/10049641 required OK; ledger 162 IDs unchanged runtime unchanged; changed records ['F108', 'F015', 'F028']
```

- 50 个改动 JSON = 12 个路径 × 4 + 2 个中文旧链；配方页计数含条件隐藏的气象站页，原 ID 存在不等于最终配方可用。仓库覆盖及全部指向 `firmalife/`、`firmalifehardcore/` 的内部链接静态未发现悬空；**没有把上游全书算作零坏链**。其余原 JAR 中如 `mechanics/animal_husbandry`、`mechanics/anvils#working` 等旧路径按直接匹配仍未解析，上表为各语出现次数，未新增失败，未验证运行时重定向。
- `git diff --check` 和暂存区检查通过；没有 `_tmp_q2`。台账只改 F015、F028、F108 证据和跟进，保留全部 162 个 ID、顺序和运行状态，不标记实测通过。

## 预算检查点：P1 尚未实施

- 矿工指南 `5F52D8A9F8E1917A` 共 38 项，**本次补写 0 项**；四语均空的 31 项如下。未开始矿床数据核对，不把旧版资料或预估高度写进任务。续做先查 `kubejs/data`、`global_packs` 和相关脚本，再查本次 TFC 及附属 JAR 的实际生成文件与岩性、上下限、环境条件；按实际目标核实后补四语。跳转沿用已有 JSON `clickEvent.action=change_page`、`value=任务ID/1`。

```text
70DFA9BB33B8B524 334C1658B421E704 1A8A48BED6032904 7E07F5E0C5A3983A
014E3312B13E7457 4644474B31278A94 63D803AB50F9247D 5375F4D5C6207816
4E73C5BC16FA0E74 1E9D624342B76DEE 16AC8D3CB8FA3933 08F44649495B615A
478AAC782ABD463B 5E2ABBBF1C21DBB3 1DFE9CB59336AF65 4EF8B05F318CA79E
4D4464605DAA18DC 75A03C25A18922C3 0A5B42FDCB46B18B 58FC62BF4D2DF3B1
6B327EF0395DA47B 1A4ACE662911DA36 32CCA4DFDD85BD46 5F30596BED8AEA3E
1499D994BE32EB6D 0079DF1195F93142 4C79708B45817652 3148DC2DBA3849AE
4826595E2F983E4D 0BC70390C3F82272 5635F6BCFB5B4838
```

- 养蜂章 `714F689E91085F1A` 的孤点 `6B4A1551D821D424` 的入口、`tfcr/pack_changes#hives` 任务指路、宇航 `00572026F4A12262` / `6C30EA272020B7E0` 和航空独立点导航均留待下轮。已确认四语手册均有 `hives` 锚点，未改任务图。

## 合并后实机验收

1. 备份并同步测试副本，核双端补丁、服务端实际配置、Patchouli 与 FTB 加载日志。四语分别从分类与外链进入，核无同名重复条目、旧站配方不误导、作物表跨页对齐、俄西长文本不截断；点击防腐木、六种盆、灌溉、蜂箱、钢页锚点和配方展示。
2. 对照 24/25 和 8/9 跨度、49%/50% 见天顶、遮挡、普通/橙色玻璃块与玻璃板、空房/只有洒水器/只有蜂箱/只有盆，重登复查。实测水压、储水、温度、蜂箱读数与有花无花差异。
3. 同体积换墙及单双门对照；同批食品在 1、0、−1°C 逐项记录食品架、悬挂架、封缸的特质、寿命、刷新和重登。四语核对第 8 页与 EMI，按 50/25/15/10 实配，再回填台账。
