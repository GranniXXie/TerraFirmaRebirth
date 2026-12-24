# FB-03CLEAN：锻铁炉、可可树与过山车任务收尾

分支 `astra/static-snow-20261224`。开始时工作树干净，代理 fetch、远端与本地起点均为 `d9003e45a95febcb2e7e33b1664e3f6a533c5a21`。运行文件提交 `5ada88bdaf57ddcee728a8d2662d4f4cade2cb12`。**只完成仓库修改与静态验证，未同步实例或官服，未跑整包重启、实机或旧档测试。**

按[当前环境](context/environment/CURRENT-ENVIRONMENT.md)和 [JSON 快照](context/environment/CURRENT-ENVIRONMENT.json)核对 MC 1.21.1、NeoForge 21.1.268、TFC 4.2.16、FirmaLife 3.0.16、Create 6.0.10、KubeJS 2101.7.2-build.381、FTB Quests 2101.1.42。沿用 [FB-03](RESULT-FB-03.md) 和 [FB-03R](RESULT-FB-03R.md) 的定位。保留全把手解禁、F131 和此前各批次修改。D12 缺图，仍为 `evidence_insufficient`，台账和任务均未动。

## 同步清单

相对实例根目录，`Q` = `config/ftbquests/quests`，`B` = `kubejs/assets/tfc/patchouli_books/field_guide`。共 14 个运行文件（含 1 个删除），仅按最终版本合并：

| 路径 | 操作 |
|---|---|
| `Q/chapters/770B76471F7F0E60.snbt`、`Q/chapters/081A4C6416F8C6F4.snbt` | 航空章删旧链，物流运输与列车章另加可选支线 |
| `Q/lang/{zh_cn,en_us,ru_ru,es_es}.snbt` | 四语各改 7 键、删 14 键、新增 4 键，清单见下 |
| `B/{zh_cn,en_us,ru_ru}/entries/metalworking/bloomery.json` | 修改中文覆盖，新增英、俄覆盖；仅改第 4、6 页正文 |
| `B/{zh_cn,en_us,ru_ru}/entries/firmalife/fruit_trees.json` | 新增覆盖，仅改第 3 页 `#cocoa` 正文 |
| `kubejs/server_scripts/recipes/misc.js` | 仅删 `simulatedcoasters` 的干海带换橡胶条规则 |
| `kubejs/assets/simulatedcoasters/lang/zh_cn.json` | **删除**整个专属文件（112 键），仅复制新增文件不会清掉它 |

两个手册条目在对应 JAR 和仓库都没有独立 `es_es` 页，沿用 Patchouli 93 的英文回退。四语任务均有独立正文。无 JAR、配方数值、标签、存档或其它模组铁路、蓝图规则变更。

## F103

[反馈 B05](context/feedback/1.1.0-feedback.md#L114)。四语 `quest.<ID>.quest_desc`：`7D0409D7EA05406D`、`07A894FCB5BD3AFC`、`273C77FEE01501F3`、`19007A8B1BC8381F`。保留原收集项、勾选、奖励和前置。

- [BloomeryBlockEntity](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/blockentities/BloomeryBlockEntity.java) 的 `addItemsFromWorld` 在空炉首次收料时要同次扫描到可熔成铸铁的输入和合格木炭，并非要求同一刻抛出。`BloomeryRecipe.matchesCatalyst` 调用 `SizedIngredient.test`，检查单个物品堆数量。收料后 `MoltenBlock.manageMoltenBlockTower` 才按炉内件数形成灰堆；不要单投矿等灰堆。每层 64 件含炭，最多 3 层。
- `tfc:heating/metal/ingot/cast_iron`、`tfc:bloomery/raw_iron_bloom`：试投 1 铸铁锭（100 mB）和同一叠 2 木炭，出 1 生铁方坯。按铸铁量与木炭量可凑出的完整组数取小值，多余料也消耗。14400 玩家刻，`defaultCalendarDayLength = 24` 时约 12 游戏小时，不是 15。`anvil/refined_iron_bloom` 和 `anvil/metal/ingot/wrought_iron` 均为二级砧配方，先得精铁方坯，再得锻铁锭，不是生铁锭。

## F107

[公开反馈表 B10 原条目](context/feedback/1.1.0-feedback.md#L152)：“可可树有生成条目，任务缺少找树指引”。仓库没有另附 B 站原帖。四语 `quest_desc`：`706A3B314141D990` → `2A25AFA7C429656D` → `36A613F0590DA6C6`，不变更检测。

- FirmaLife 将 `firmalife:plant/cocoa` 追加到 `#tfc:feature/fruit_trees`，经 `#tfc:feature/land_plants` 进入地表装饰。`data/firmalife/worldgen/placed_feature/plant/cocoa.json` 和 TFC `ClimatePlacement`：平均温度 20–35°C、地下水 220–400，不是单看降雨；还有森林密度上限 3、稀有筛选 `chance: 50` 及落点条件。建议探索新区块，不保证生成。生长水分另见 `tfc/climate_range/plant/cocoa_tree.json`，保留手册动态值。
- `FLFruitBlocks$Tree.COCOA` 对应 `firmalife:food/cocoa_beans`，`FLFruitTreeLeavesBlock` 沿用 TFC `SeasonalPlantBlock.useItemOn`：结果期右击采豆。月份判定考虑半球，不写全球固定六月或额外授粉要求。`loot_table/blocks/plant/cocoa_branch.json` 取苗条件是 `up=true` 和 `#minecraft:axes`；生长枝、树叶不掉树苗。树苗或原版豆不替代任务所需豆子。
- `firmalife:oven/food/roasted_cocoa_beans` 用未腐豆，配方温度 400°C；`firmalife:crafting/food/cocoa_butter` 用未腐烘焙豆和 `#c:tools/knife`，可可脂 1 份，`tfc:extra_products` 另给可可粉 1 份。

## F084

[反馈 P245](context/feedback/1.1.0-feedback.md#L141)。已读完整航空章。只删除 `7C0A57E11B3D9A24` → `3F9D2B44C6E87A15` → `5E1C8A072D4F6B93`、链内两条前置、6 子项、3 个经验奖励（30、30、20）及四语各 9 个 `quest_desc/quest_subtitle/title` 键。中项原查 `tfc:metal/chain/wrought_iron`，不改其它锁链用途。没有链外前置、链接或奖励表指向这些对象。航空章 29 → 26 项，原有章节 ID、章组 `787619235D44E5B6`、序号 7 和蓝图任务保留，不删章或索引。

范围限任务、文案和脚本。非任务配置 `config/simulatedcoasters-common.toml`、`config/jei/ingredient-list-mod-sort-order.ini`、`config/sound_physics_remastered/sound_rates.properties` 仍有历史项；未动这些配置或 Carry On 的黑名单防护。没有据此判定 F008 蓝图问题已解决。

## Simurail

[Modrinth 9TcgdCzI](https://modrinth.com/mod/create-simurail/version/9TcgdCzI) 主包名用 `+`，实例 `simurail-0.1.11-mc1.21.1.jar` 用 `-`。同一份 1502239 字节主包匹配公开 SHA-512、SHA-1 和实例 SHA-256 `57508304abee6730fa75df83c4209732ec0894747364870eac5572a800f046b1`。同版源码包也校验公开哈希，24 个 `data/simurail/recipe/` JSON 与主包逐一相符。

- `SimurailBlocks.PHYSICS_BOGEY` 注册 `PhysicsBogeyBlockItem`，有物品模型。`crafting/physics_bogey_steel` 检查 `#c:ingots/steel` 非空，TFC 有钢锭；铁锭版条件相反。三行 `SCS/RPR/IAI` 中 `S` 为 `#c:plates/brass`（含 Create 黄铜板），`I` 为钢锭，另四件是列车机壳、玫瑰石英、精密构件、传动杆。核对 Create 机壳应用、玫瑰石英、传动杆配方，包内 `pressing/brass_ingot.json`、`create/sequenced_scrap_tfc.js` 及删除规则，未发现 Simurail 配方被移除。试车操作对照 `PhysicsBogeyBlockItem.placeBlock`、`PhysicsBogeyBlock`、`PhysicsBogeyOptions`、`PhysicsBogeyBlockEntity` 及 Ponder 教程。
- `081A4C6416F8C6F4` 章从列车建设 `086DCB92F2D515AC` 分支：`7FB7DE2F975A4095`（子项 `2557019E8D90DDA6`，收 1 个 `simurail:physics_bogey`，不消耗）→ `4C3A07A84F7C25FE`（子项 `49F578CAD4D5BD06`，直轨试车手动勾选，不自动判定行驶）。均可选、无奖励，四个全新正数 16 位十六进制 ID，不占旧进度。四语各加两组 `title/quest_desc`，撤下无任务对象的旧占位 `87D844347B78253A`、`C3DC82F23C65DB41` 共 5 键，不复用 ID。

## 验证与本地复测

- 复用上轮缓存并核对环境 SHA-256。独立 Java 21 JVM 使用 FTB Library 2101.1.41 `SNBT.tryRead` 解析修改前后全部 45 文件。另以 Python 逐词解析对比起点：36 章、3 章组、755 任务、915 子项、769 奖励、3 奖励表、26 表项、2 链接，共 **2509 个唯一 ID**；763 条前置有效无环，章文件名、分组、组内顺序、链接、语言内跳转及十进制 `table_id` 指向有效。原保留任务逐字段不变。旧链 12 ID 在运行文件无引用；任务和 KubeJS 无过山车残留。新增坐标不与现有节点重叠。
- 四语差异集合一致，各有 1981 个对应对象的键。保留无关孤立键：中文 59，另三语各 61，无新增。严格解析 6 份手册 JSON 和台账，逐字段比对指定正文之外内容与链接；`node --check` 检查 `misc.js`，Node 解析 94 份 JS。F131 `tools/check-not-rotten.py --mods` 用哈希匹配的 farmerstfc、ktfcc 样本通过（662 数据 JSON、330 个附属判定），不是内存实测。`git diff --check` 通过。台账只更新 F103、F107、F084，含 F131 共 160 个唯一 ID，`count = len(items)`，本轮均待实测。
- **迁移前先处理旧队未领奖励**：移除后失去领取入口，航空章完成率可能变化。不清队伍、不补奖、不替换世界方块。停服退游戏，先备份双方文件、世界和队伍数据至带时间戳的 `instance-backups/` 并记哈希。仅在同版副本同步清单，完整重启查 KubeJS、FTB、Patchouli 和缺失物品日志。回退恢复备份并移除原不存在的覆盖。
- 切四语查手册分页、链接与任务界面。分别试单投、分次投、合投，记灰堆首次出现、点火、时长、出坯与锻打；在适生新区块采豆、取苗、烘焙和刀切，反测原版豆及腐烂材料。新旧队检查航空章、蓝图链接、未领与已领奖状态；确认可选支线不阻塞原线，实合转向架，反测无动力与倒置版，低速试车、制动、勾选、重登核对进度。
