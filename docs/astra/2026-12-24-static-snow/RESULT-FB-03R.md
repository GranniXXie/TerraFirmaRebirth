# FB-03R：任务书与过山车清理（预算检查点）

**本次完成 F115、F106、F064 的仓库修改和静态验证。** 在核对 F103 原文和收料条件时收到停止新增修复指令。F103、F107、过山车清理和 Simurail 新任务均未改，不能把本次提交当成已移除旧任务的发行包。未部署实例或官服，未做整包重启、游戏内界面、旧档或联机验收。

分支 `astra/static-snow-20261224`；起点 `885f50756f53064baaf3a8484b454d36d5bec336`，开始时工作树干净，fetch 后与远端一致。依据[环境说明](context/environment/CURRENT-ENVIRONMENT.md)、[快照](context/environment/CURRENT-ENVIRONMENT.json)、[上次报告](RESULT-FB-03.md)、[反馈表](context/feedback/1.1.0-feedback.md)及[台账](ledger/feedback-ledger.json)，不依据 main 或 manifest。MC 1.21.1 / NeoForge 21.1.268 / TFC 4.2.16 / Create 6.0.10 / KubeJS 2101.7.2-build.381 / FirmaLife 3.0.16 / FTB Quests 2101.1.42。未改 JAR、配方、标签、把手或 F131，保留 FB-01、FB-02、FB-03 已提交内容。

## 同步范围和四语清单

相对实例根目录，`Q` = `config/ftbquests/quests`，`B` = `kubejs/assets/tfc/patchouli_books/field_guide`。共 **12 个运行文件**，只合并下表最终版；不要用早期提交的语言文件覆盖后续修改。docs、台账与缓存不同步到实例。

| 文件 | 操作 |
|---|---|
| `Q/chapters/{14D88E05BCC5293E,05B5D2183DDEE205,6297E5687F69BB17}.snbt` | 修改：两处链接和一处单任务详情开关 |
| `Q/lang/{zh_cn,en_us,ru_ru,es_es}.snbt` | 修改：每语同一组 13 键，无增删 |
| `B/{zh_cn,en_us,ru_ru}/entries/metalworking/blast_furnace.json` | 新增覆盖：第 2、3、5 页正文 |
| `B/{zh_cn,en_us}/entries/mechanics/blast_furnace_insulation.json` | 新增覆盖：第 1、2 页正文，修正高炉与耐火砖链接 |

TFC 4.2.16 无 `es_es` 独立高炉页，TFCBetterBlastFurnace-TFCR 2.0.0 无 `ru_ru`、`es_es` 独立保温板页；仓库也无相应覆盖，保留 Patchouli 93 缺页回退 `en_us`。其余语言不新建占位文件。任务清单如下，列中 ID 均为 `quest.<ID>.quest_desc`，仅另列的标题为 `quest.<ID>.title`。

| 项 | 四语同改的描述 ID | 另改标题 |
|---|---|---|
| F115 | `7AD5BC6414AFE439`、`5825DCEF4C80B843`、`4BFBFADA2F05761D`、`566687685C6612A2` | — |
| F106 | `69A8552ABEA84FCD`、`484748376883382B`、`008E955FDCA4F0CB`、`0AD32C7C666A7387` | `484748376883382B` |
| F064 | `6B782E8668D1B1DC`、`2323C0FFE654EBC9`、`3384CC87F75CE3D8`、`4DECDC947436829D` | — |

## F115

`942a417cd5a1e94b07cc7881bd027d24551d3df2`。手工艺指南按章隐藏尚不可开始的任务详情。只给风箱 `7AD5BC6414AFE439` 设置 `hide_details_until_startable: false`。按 FTB Quests 的 `BaseQuestFile.readQuestLinksFromNBT`、`QuestLink.readData` 和 `Quest.hideDetailsUntilStartable` 核对字段：加热与燃料的木炭炉旁加入链接 `7676D2D8284AF7A7`（6, −3），铜器焊接旁加入 `59F2A555A0BAD713`（2.5, 3）。两者指向同一个原任务，不是两个新任务。皮革 `0EBEBC430F74E991` 前置、子项 `0DE4C5EDF9CDEC76` 收 1 个 `tfc:bellows`、原奖励及自动风箱 `16C867DD567F1FBB` 均不变。

TFC `crafting/bellows`：上下各 3 个 `#tfc:lumber`，中排 3 个 `#c:leathers`。按手册 `metalworking/bellows`、`IBellowsConsumer` 默认偏移和 `HeatCapability.targetDeviceTemp`，提示对准炉口、间歇鼓风和燃耗。铜焊接只需关注可焊接温度，不把风箱设为铜器前置；石器时代木炭炉也指向原任务。

## F106

`d45ba34a9c3a306b2cefec7f2859911f26d762e2`。铜器合金页提前介绍坩埚精调配比和沿途备料，小缸仍可起步。正式制作仍在第五章：`7E2FC20911AAC17A`（高岭石粉）和 `484748376883382B`（石墨）→ `008E955FDCA4F0CB`（耐火黏土）→ `0AD32C7C666A7387`（成品坩埚）。`795D9C428C6E5193` 和后续 `38BB649F41548EA8` 子项都查 `tfc:ore/graphite`，原后项标题却是石墨粉。现提示先留矿过检测再磨粉，未把已有条件改为粉。

TFC `quern/powder/graphite` 和包内 `create:milling/graphite`：1 石墨出 4 粉。`tfc:crafting/fire_clay` 是 4 高岭石粉、4 石墨粉、1 黏土球；`kubejs:fire_clay` 另有焦炭粉有序路线。任务只查 1 份耐火黏土，`data/tfc/tfc/knapping_type/fire_clay.json` 要 5 份；`knapping/ceramic/unfired_crucible` 保留两侧和底边，`heating/crucible` 需 1399°C，坑窑配置 1400°C。

## F064

`eb719326de5fecaf24e6a56547ab70ef9f01d5cd`。`639B4BBFAC295FA3` 仍收 **20 张锻铁单板**，先计数再焊接；`14114CB3536C88E2` 保温板仍为可选项。这不是整炉账单。去掉原“最多 68 张、60 张可换铬板”的说法，纠正中文手册把 8 张双板写成单板的问题。

- `tfc:crafting/blast_furnace`：1 坩埚和 8 张锻铁双层薄板。`anvil/metal/tuyere/wrought_iron` 另用 1 张双层薄板；按 `welding/metal/double_sheet/wrought_iron` 共折合 **18 张单板**。炉底若另用坩埚接料，不能复用配方消耗的那只。
- 普通烟囱：TFC `BlastFurnaceBlock` 和 `PatchouliIntegration.blastFurnace` 为每层 3×3 空心圈。`crafting/reinforced_fire_bricks_from_{iron,steel}`：每块耐火砖块配 1 张锻铁或钢薄板。全锻铁、含炉体和一个鼓风口，`18 + 8 × 层数`，一层 **26**，五层 **58**。FirmaLife 铬薄板并非这两个配方指定的板材。
- [定制高炉](https://github.com/GranniXXie/tfcbetterbf-TFCR/releases/tag/1.21.1-2.0.0-TFCR) 的 `BlastFurnaceMixin` 另认每层东南西北四块保温耐火砖；`Insulation.useOn` 对普通耐火砖块使用保温板。`tfcbetterbf:crafting/insulation` 每板 3 张锻铁薄板、1 份助焊剂。全走此路线为 `18 + 12 × 层数`，一层 **30**、五层 **78**，不叠加普通烟囱。`config/tfc-server.toml` 每层容量 4，最多 5 层。以上为静态用料核算，不是实搭结果。

## 验证与旧档影响

- 对照环境清单 SHA-256 核实 11 份只读 JAR 样本，含 TFC、定制高炉、FirmaLife、FTB Quests、FTB Library、Patchouli 和 Simurail。严格解析 5 份新增资源 JSON 和台账；逐字段比对原 JAR，只改指定页的 `text`，核实新链接、锚点、配方和分类。读取 TFC 配置核算用量。无 JS 改动；`node --check` 检查 `recipes/{misc,kubejs,create/milling,tfc/remove,tfc/tfc,aerospace}.js`。指定 Node 可执行文件后 `tools/check-not-rotten.py` 通过，不代表内存实测。
- 独立 JVM 用 FTB Library 2101.1.41 `SNBT.tryRead` 读完 45 份文件，核对链接、布尔值和描述数组；不是启动整包。Python 另逐词解析并与起点比较：36 章、3 章组、756 任务、919 子项、772 奖励、3 奖励表、26 表项、2 链接，共 **2517 个唯一 ID**。章文件名、组、链接和 763 条前置有效，前置图无环。两个链接 ID 均为全新正数 16 位十六进制，未占用旧 ID 或孤立键。四语各 1986 个有对象的键，变更集合一致。台账只更新三项，保留含 F131 的 160 个唯一 ID，`count = len(items)`，待测。
- 未改原任务、子项或奖励 ID、依赖、检测、消耗、可选性或领奖规则。不迁档、不清队伍数据、不补发奖励。旧进度应沿用，仍须检查链接是否共用显示状态、任务坐标和重登后领奖。

## 未完成与下轮入口

- **F103**：仅核证，未改。锻铁炉 `07A894FCB5BD3AFC` 的 15 小时及 `7D0409D7EA05406D`、中文 `metalworking/bloomery` 第 4、6 页待同步。按 [TFC 4.2.16 收料逻辑](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/blockentities/BloomeryBlockEntity.java)，空炉初次收料要同次扫描到可熔成铸铁的输入与木炭，不能要求玩家先等单投矿出现灰堆。`bloomery/raw_iron_bloom` 为 100 mB 铸铁配 2 木炭出 1 生铁方坯，14400 玩家刻，默认日长下约 12 游戏小时。`SizedIngredient.test` 查堆叠大小。用 1 铸铁锭对照单投、先后投、与同一堆 2 木炭合投，记录收料、首个灰堆、点火与产物。连查 `273C77FEE01501F3` 和 `19007A8B1BC8381F` 的产量和锻铁锭说法。
- **F107**：未到该项。按上次报告复核 `706A3B314141D990` → `2A25AFA7C429656D` → `36A613F0590DA6C6`，补新区块找树、结果期采收和烘焙指引。
- **D12**：仍为 `evidence_insufficient`。 [Feytey 9 月 24 日 16:07](context/feedback/discord-feedback-assets/discord-sep12-27.txt#L92) 只有四个图片占位。请维护者找回四张原图；若需补拍，每项各一张完整任务页（章名、任务和子项 ID、前置及队伍进度），一张背包中工具的高级提示（F3+H，物品 ID、材质、耐久和组件），另附获取方式和版本。不猜任务或改工具条件。
- **过山车 / F084**：环境已移除 `simulatedcoasters`，本轮未删任务。全仓运行文件检索三个 ID 仅命中 `Q/chapters/770B76471F7F0E60.snbt` 的 3 个定义和 2 条链内前置，以及四语各 9 键。`7C0A57E11B3D9A24` → `3F9D2B44C6E87A15` → `5E1C8A072D4F6B93` 仍在，引用未断但失效物品和旧指引仍是问题。下轮保留航空章其余 26 项，连同三任务下的 6 子项、3 奖励、四语键、`kubejs/server_scripts/recipes/misc.js` 单条规则及 `kubejs/assets/simulatedcoasters/lang/zh_cn.json` 一并清理，复查 12 ID。未来删除会使未领奖励失去入口并可能改变完成率；先备份和处理未领奖，旧世界方块不自动迁移。
- **Simurail**：仅核对 `0.1.11+mc1.21.1` JAR 哈希，未完成注册、`data/simurail/recipe/` 与整包生存可做性交叉检查，未写占位任务。计划在 `081A4C6416F8C6F4` 章另开可选支线：已核实的可制部件收集 1 件（不消耗）→ 试车指引勾选；不发物品，每项与子项各用全新 ID，不映射旧进度。原孤立语言键中文 64、其余各 66，未处理。

## 本地复测和回退

1. 退出游戏并停隔离服，备份两端同路径文件、测试世界和队伍数据至带时间戳的 `instance-backups/`，记录哈希及原先不存在的文件。只在同版本副本按上表同步，完整重启，查 `latest.log`、KubeJS 日志、FTB 与 Patchouli 加载和资源优先级。回退恢复备份并删除原不存在的覆盖文件。
2. 四语切换查看任务与手册。新队未做皮革时从两处链接查看风箱，确认不能跳过前置。完成皮革后拿风箱，核实两个链接和原任务共用一次进度与领奖。用木炭炉对比鼓风前后的温度、燃耗。
3. 铜器阶段只用小缸炼青铜；铁器阶段保留石墨等检测，粉作反例，再试手推磨、两种耐火黏土配方及坩埚塑形烧制。确认未烧制坩埚不计数。
4. 新队先拿 19 再拿 20 张锻铁单板，不拿保温板，检查计数；普通与保温烟囱分别搭一层、五层，记录板材、鼓风、容量和出料。核对手册图示、保温板跳转及文字有无截断。旧队用未完成、已完成未领、已领奖三种副本，重登和重启后确认进度未重置且无重复奖励。
