# 预研资料：Animal Harness 入包、Astikor 移除、新模组适配与 tfcr-fixes（Kimi 整理）

本文件由本地执行者 Kimi 预先只读核查整理，所有结论来自 JAR 内部文件、`javap` 反汇编与仓库实际 grep，可直接作为起点，仍需你在实施前自行复核关键逻辑。

## 1. Animal Harness 基础事实（已下载到本地，可直接分析）

- **正式版文件**：`create-animal-harness-0.2.0.jar`（CurseForge 项目 `create-animal-harness`，文件 ID **`10049641`**，页面 `https://www.curseforge.com/minecraft/mc-mods/create-animal-harness/files/10049641`，CDN 直链 `https://mediafilez.forgecdn.net/files/10049/641/create-animal-harness-0.2.0.jar`）。
  - 大小：167,007 字节；SHA-256：`f121f77ed0ad98703043100e3d76fbb724c824d068f195a4288dc48846325aec`。
  - **本地已下载副本（只读分析用）**：`E:\KimiData\kimi\tasks\2026-12-23\22-45-38-2921d7b7\staging-mods\create-animal-harness-0.2.0.jar`（SHA-256 已核对一致）。CurseForge 网页裸 curl 返回 403，CDN 直链可正常下载。
  - 许可证：`All Rights Reserved`（`neoforge.mods.toml` 声明）。**严禁把 JAR 提交进任何 GitHub 仓库**。本地实例安装直接用上述副本或重新下载即可；CurseForge 打包走 manifest 的 fileID `10049641`，非 CurseForge 分发渠道的服务端 zip 自动下载/二次分发合规性在报告里提醒维护者。
- **modId**：`aeronautics_harness`（version `0.2.0`），`modLoader="javafml"`，`loaderVersion="[4,)"`。
- **声明依赖（与当前 1.1 实例核对全部满足）**：
  - `minecraft [1.21.1,1.21.2)` — 满足；
  - `create [6.0.10,6.1)` — 当前包 `create` 为 `6.0.10`（精确范围下沿），满足；
  - `sable [2.0.6,2.1)` — 当前包 `sable` 为 `2.0.7`，满足；
  - `simulated [1.3.3,1.4)` — 当前包 `simulated` `1.3.3` 内嵌于 `create-aeronautics-bundled-1.21.1-1.3.3.jar`（不是独立顶层 JAR），满足；
  - `offroad [1.3.3,1.4)` optional — 当前包 `offroad` `1.3.3` 同样内嵌于 `create-aeronautics-bundled` JAR，存在！所以 `OffroadWheels` / `OffroadWheelRenderer` 集成会激活，可用 Offroad 轮胎几何参数。
- **注册内容结构（重要，别把组件物品当成方块）**：
  - 只有两个方块：`hitch`（`HitchBlock`，带 `HitchEntity` 方块实体；另有别名 `rope_hitch`、`rigid_hitch` -> `hitch`）和 `cart_axle`（`CartAxleBlock`，`CartWheels.AXLE`，带 `CartAxleEntity` 方块实体）。`CartAxleBlock` 属性 `Properties.ofFullCopy(Blocks.SPRUCE_PLANKS)`。
  - 6 种车轮（`wooden_wheel`、`iron_rim_wheel`、`large_wooden_wheel`、`large_iron_rim_wheel`、`wide_wheel`、`large_wide_wheel`）是 **`DeferredItem` 组件物品**（lang 键是 `item.aeronautics_harness.*_wheel`），装在 `cart_axle` 上，不是放在地上的方块；因此 `loot_table/blocks` 只有 `cart_axle.json` 和 `hitch.json` 是正常的。`data/aeronautics_harness/tags/item/` 目录为空（无 item 标签文件）。
  - `HarnessMod` 还注册了物品别名：`aeronautics_harness:harness` 和 `aeronautics_harness:reins` -> `minecraft:lead`（不是额外注册缰绳物品；缰绳直接复用原版栓绳 `minecraft:lead`）。
  - 创造模式页签：有 `addCreativeSection`，加入 Create Simulated 系创造页签分区（`aeronautics_harness.simulated_section.animal_harness` 语言键）。
- **配置项（反汇编 `HarnessConfig` 已确认）**：
  - CLIENT：`blocky_wheels`（boolean，默认 `true`，8 面 8 辐 vs 12 面 6 辐外观）-> `config/aeronautics_harness-client.toml`。
  - SERVER：`max_team_size`（int，默认 **8**，范围 **1..12**，注释原文："Maximum animals that can be attached to a hitch. Existing teams stay linked if this is reduced."）-> 服务端配置 `aeronautics_harness-server.toml`（注意 NeoForge serverconfig 属于世界 `saves/<world>/serverconfig/` 或 `defaultconfigs/` 默认分发；本仓库 `config/` 根目录也跟踪 `create-server.toml` 等文件，需查清本包服务端配置如何打包/同步到官服 `serverconfig`，并在报告写明存量世界 `serverconfig` 不会自动被默认值覆盖）。模组 CurseForge 页面文案写 "hitch up to four animals"，但 0.2.0 代码默认是 8——需要按 TFC 兽力/载具平衡拍板一个包默认值（例如 4 或 6，Astra 给建议并落实配置）。
- **实体标签与 TFC 栓绳冲突（重点已核实）**：
  - `data/aeronautics_harness/tags/entity_type/draft_animals.json`：含 18 个原版项（`horse`、`donkey`、`mule`、`skeleton_horse`、`zombie_horse`、`wolf`、`cat`、`fox`、`ocelot`、`rabbit`、`armadillo`、`pig`、`cow`、`mooshroom`、`sheep`、`goat`、`llama`、`trader_llama`、`camel`——以实际 JSON 为准）+ 可选 `#icys-better-horses:breed_horses` + **43 个 `tfc:` 实体**。TFC 项里除了家养畜力/宠物（`tfc:horse`、`donkey`、`mule`、`dog`、`cat`、`cow`、`yak`、`musk_ox`、`goat`、`sheep`、`pig`、`alpaca`、两种 `camel`），还包含大量野生动物和猛兽：`tfc:wolf`、`direwolf`、`hyena`、`fox`、`ocelot`、`rabbit`、`armadillo`、`deer`、`caribou`、`bongo`、`gazelle`、`boar`、`moose`、`bison`、`wildebeest`、`polar_bear`、`grizzly_bear`、`black_bear`。
  - **`data/tfc/tags/entity_type/leashable_wild_animals.json` 为 `{"values": ["#aeronautics_harness:draft_animals"]}`（无 `replace:true`，默认合并）**：这会把整份 `draft_animals`（含灰熊/北极熊/恐狼/鬣狗等）并入 **TFC 本体的 `tfc:leashable_wild_animals` 标签**。请在 TFC 4.2.16 源码/JAR 中确认 `leashable_wild_animals` 的具体读取点（决定野生实体能否被栓绳拴住），评估它是否让未驯服猛兽也能被玩家套栓绳/套车，并用 KubeJS `ServerEvents.tags('entity_type', ...)` 或 `kubejs/data` 标签覆盖清除这个跨标签污染（同时决定 `draft_animals` 本身是否保留猛兽/宠物——注意模组作者专门为 wolf/dog/direwolf/hyena/cat/fox/rabbit/boar 写了外观尺寸 `DraftAnimals.Fit` 参数和 `TfcPredatorDraftMixin`，属于有意功能，不应无依据一刀切全删；要权衡"未驯服野生状态能否套车"与"TFC 驯服/熟悉度体系"的关系）。
  - `DraftAnimals` 反汇编已看到 `eligible(Mob)` 检查 `isAlive()`、`!isBaby()`、`EntityType.is(DRAFT_ANIMALS)`；另有一处 `OwnableEntity.getOwnerUUID()` 与 `Player.getUUID()` 比较的归属检查，以及 `setInSittingPose(false)`、`Camel.standUpInstantly()`。请对 `DraftAnimals` 全部方法、`HitchEntity`（含内部类 `DraftAnimal`/`Member`/`DriveCommand`）、`HitchBlock`、`MobDraftMixin` 跑完整 `javap -c -p`，确认：未驯服野生动物（非 `OwnableEntity` 或非 TFC 驯服态）是否真的能挂上钩环；拉力上限/牵引重量/速度是从属性、品种硬编码还是 TFC 属性推导。
  - `data/sable/tags/block/silent_assembly_removal.json`：`{"replace":false,"values":["aeronautics_harness:cart_axle"]}`（Sable 结构拆除兼容）。
- **Mixin 列表（`aeronautics_harness.mixins.json`）**：
  - common：`MobDraftMixin`、`FoxDraftMixin`、`TfcPetDraftMixin`、`TfcPredatorDraftMixin`（`TfcPredatorDraftMixin` 调用 `setSleeping(false)`，需评估与包内 `warypredators-0.1.4.jar` 猛兽行为模组的交互）；
  - client：`DrivingHandMixin`、`ReinsArmRenderer`、`AnimalRenderScale`（与 `liubai` 实体剔除、`sable` 物理渲染、光影 Iris 的潜在影响）。
- **配方（JAR `data/aeronautics_harness/recipe/` 原样已核对）**：
  - `cart_axle`：shaped `[" S ", "PLP"]`（`S`=`minecraft:stick`，`P`=`#minecraft:planks`，`L`=`#minecraft:logs`）-> 1 个；
  - `hitch`：shaped `[" L ", "PPP"]` -> 1 个；
  - `wooden_wheel`：shaped `[" P ", "PSP", " P "]` -> 1 个；
  - `large_wooden_wheel`：shaped 8 个 `#minecraft:planks` 包围 1 个 `wooden_wheel` -> 1 个；
  - 铁箍轮 TFC 版（条件 `mod_loaded tfc`）：shapeless `[{"tag":"c:rods/wrought_iron"}, wooden_wheel]` -> `iron_rim_wheel`；非 TFC 版是 4 个 `minecraft:iron_nugget`（带 `neoforge:not mod_loaded tfc` 条件，TFC 下已自动禁用，不会绕过 TFC 锻铁）。`large_iron_rim_wheel` 同理为 1 个 `c:rods/wrought_iron` + `large_wooden_wheel`。
  - `wide_wheel`：shapeless 2 个 `iron_rim_wheel` -> 1 个 `wide_wheel`；`large_wide_wheel`：2 个 `large_iron_rim_wheel` -> 1 个 `large_wide_wheel`（评估 2 窄轮合成 1 宽轮的材料损耗/是否有拆分逆配方或性价比失衡）。
  - 标签有效性已核实：TFC 4.2.16 JAR 中 `data/c/tags/item/rods/wrought_iron.json` = `{"values":["tfc:metal/rod/wrought_iron"]}`（非空！）；`data/minecraft/tags/item/planks.json` 包含全部 `tfc:wood/planks/*`。仍建议核对该配方与 TFC 铁棒制作工艺成本（查 `c:rods/wrought_iron` 来源配方）及与同档 Create 车轮/载具配方的平衡，并检查 `kubejs/server_scripts` 现有通用移除/替换规则是否会误删或覆盖它们（例如按 `minecraft:planks` 或 `wooden` 泛匹配的脚本）。
- **本地化**：JAR 只自带 `assets/aeronautics_harness/lang/en_us.json`（32 键）和 `ru_ru.json`（32 键，均 UTF-8 BOM），**缺 `zh_cn` 和 `es_es`**。原始两份 JSON 已提取放在本目录 `animal-harness-en_us.json` 与 `animal-harness-ru_ru.json`，方便直接生成 `kubejs/assets/aeronautics_harness/lang/zh_cn.json` 与 `es_es.json`（注意包内 lang 文件一般不带 BOM，与现有 `kubejs/assets` 其他 JSON 风格一致），并校对已有英文/俄文是否缺 `max_team_size` 配置键等翻译（32 键明细见参考文件）。

## 2. 移除 `astikorcartsredux` 和 `TFCAstikorCarts`：精确引用清单

用户明确拍板：**`astikorcartsredux` 和 `TFCAstikorCarts` 两个模组直接移除**（当前实例两个文件为 `astikorcartsredux-1.2.4.jar` modId `astikorcartsredux` 与 `TFCAstikorCarts-1.21.x-1.2.4.jar` modId `tfcastikorcarts`）。

- **依赖关系**：`TFCAstikorCarts` 的 `neoforge.mods.toml` 声明依赖 `tfcregistryapi`、`astikorcartsredux`、`tfc`、`neoforge`、`minecraft`。扫描全部 262 个顶层 JAR 的 `neoforge.mods.toml`，没有其他模组声明依赖 `astikorcartsredux` 或 `tfcregistryapi`（`TFCAstikorCarts` 自身除外）。`TFCRegistryAPI`（modId `tfcregistryapi`）是独立前置 JAR，**用户没有要求删它，不要删它**，只在报告里说明移除后它的用途变化。
- **仓库内必须处理的引用（已逐一扫描定位）**：
  - 直接删除的脚本/资源/配置：
    - `kubejs/server_scripts/recipes/astikorcarts.js`（为 43 种木材循环生成 `tfcastikorcarts` 车轮/7 种车合成）
    - 整目录 `kubejs/assets/tfcastikorcarts/`（**共 662 个 Git 跟踪文件**：7 类 × 58 种木材的物品模型 JSON、对应 PNG 贴图、以及 en_us/es_es/ru_ru/zh_cn 四份 lang）
    - `kubejs/assets/astikorcartsredux/lang/zh_cn.json`（1 个跟踪文件）
    - `config/astikorcartsredux-client.toml`、`config/astikorcartsredux-common.toml`、`config/tfcastikorcarts-common.toml`
  - 需要编辑而不是整删的文件：
    - `kubejs/server_scripts/tags/item.js`（约 125–132 行）：`kubejs:cart_wheels`、`hand_carts`、`animal_carts`、`supply_carts`、`plow_carts`、`reaper_carts`、`seed_drills` 用正则引用 `tfcastikorcarts:...`。先全局搜这些 `kubejs:` 标签的所有消费者（任务、Carry On、配方、tag 引用），再决定改为指向 Animal Harness 物品/标签、Create 等价物，或连标签带消费者一起清理。
    - `kubejs/server_scripts/recipe_viewer_hide.js`（第 2–18 行附近）：按 `tfcastikorcarts:${t}/${w}` 隐藏 AFC 只有树叶/树苗木材的车/轮物品，模组移除后该循环会引用不存在的物品 ID（KubeJS 隐藏不存在物品可能产生 warn/error 或无效规则），应清理。同时再检查 `jei_cleanup.js` / EMI 隐藏脚本里是否有按命名空间隐藏 `astikor` 的其他规则。
    - `kubejs/data/kubejs/tags/item/heavy_vehicles.json`：含 Astikor 字面引用（先读文件看具体成员），清除失效成员，评估 Animal Harness 的 `cart_axle`/`hitch` 是否需要纳入相应重量/搬运标签（不要乱加破坏 Carry On 或物理质量设计）。
    - `config/ftbquests/quests/chapters/081A4C6416F8C6F4.snbt`：含 `astikorcartsredux:oak_plow` 物品条件以及 `kubejs:cart_wheels`、`hand_carts`、`animal_carts`、`supply_carts` 等标签条件。**必须用 SNBT 依赖图安全的方式处理**：检查该任务文件内相关任务的 ID、`dependencies` 引用、`task` 奖励/其他任务对它的 `dependencies`、以及 `kubejs/assets/ftbquests/lang/` 四语任务文本中这些任务的标题与描述。要么把运输/载具引导改造成 Animal Harness（或 Create 畜力/机械载具）内容并保留合理进度奖励与依赖关系，要么干净移除相关任务并把所有指向它们的下游任务 `dependencies` 重接到正确前置，绝不留悬空 hex 依赖 ID 或不存在物品的任务图标/条件。四语 lang（`zh_cn`、`en_us`、`ru_ru`、`es_es`）同步。
    - `kubejs/assets/tfc/patchouli_books/field_guide/{en_us,es_es,ru_ru,zh_cn}/entries/tfcr/pack_changes.json`：TFC 手册"整合包变更"条目提到 Astikor，四语同步更新为移除 Astikor 并说明 Animal Harness（若条目内还有别的变更内容，保留其他内容不动）。
    - `config/jei/ingredient-list-mod-sort-order.ini`（第 61、64 行附近）：删 `AstikorCarts Redux`、`TFC Astikor Carts` 排序行。
    - `config/lambdynlights.toml`：含 Astikor 实体动态光源配置，清理失效实体条目（小心 TOML 键格式）。
    - `config/sound_physics_remastered/sound_rates.properties`：含 Astikor 音效条目，清理失效键。
  - 台账 `ledger/feedback-ledger.json` 中历史 `files_changed` 字段（约 2508–2509 行）记录着以前任务改过 `config/astikorcartsredux-common.toml`：那是历史记录，**不要篡改历史 `files_changed`**，本批相关改动只追加/更新当前适配记录。
- **本地实例与官服同步（交给外部执行者 Kimi 落地，不要在 git 里假装完成）**：在报告里精确列出本地 `tfcr211` 需要备份并移出的 2 个 JAR 文件名、本地实例 `config/` 需删除/清理的同名配置文件、以及 `kubejs`/`config` 需要同步的文件清单；官服 `mods` 与 `serverconfig` 也要写明需要同步删除/调整，提醒旧存档里已放置的 Astikor 车辆方块/实体在移除模组后会丢失（需公告）。

## 3. "其他一些新加的模组"范围与已知冲突线索

用户要求：**"然后其他一些新加的模组 你也要看看 配方啊平衡啊玩法有没有冲突之类的 都需要和咱们包进行适配"**。

1. 本目录附带 Codex 的两份原始记录（只含公开兼容性笔记，无敏感信息）：
   - `CODEX-1.1.0-new-mods.md`：1.1 新增选型调研，**已对柴油动力（Create Diesel Generators）列出大量 P0/P1 具体冲突**（植物油 `c:seeds` 挤压与包内电力学脚本输出不同流体、柴油搅拌生物柴油比例与本包 IE 炼油厂脚本相差 20 倍、便携引擎燃料脚本 `portable_engine_fill.js` 燃料表与超级模式、Sable 2.0.x 移动结构上游 issue #362/#379、1.3.16 上游 #412 植物油异常超级加热工作盆 / #416 模块扩建燃油消失、默认富油群系与 TFC 群系不对应、磨制黑石台阶/时钟/铜线切割兼容、Western Pump 写死机械动力黄铜锭/铜板/干海带块关联 F032 工业板试验等），以及 TFC Scales、Advanced TFC Info（后已移出）、Airship Timetable 的检查项。**先读当前仓库脚本确认哪些 P0 项已经修过、哪些还没修**，不要重复或回退已有修复。
   - `CODEX-1.1.0-optional-installed.md`：Codex 后来把 29 个可选模组 + 6 个前置直接装进了当前实例，但明确写着**"本轮未启动游戏""配方、任务与气压延后"**——也就是说这批新模组大多**只装了 JAR，没做配方/平衡/玩法适配**（其中 13 号 `sable-drydock` 因 VerifyError 已移出，Advanced TFC Info 也已移出）。以 `CURRENT-ENVIRONMENT.json` 实际在包内的 modId 为准核对哪些仍在。例如：`tfc_sample_tracker`（矿石自动标点——Codex 自己在选型稿里建议"暂缓"，理由是挤占手动勘探玩法，但它被装进了实例）以及 `sablefinder`（遗失载具定位，Codex 提醒过权限/隐私/全服坐标范围）、`freeze_staff`（载具冻结杖）、`firmapost`（聚落邮政包裹可能弱化飞艇货运，且 F121 待查）、`cdgoillakes`（地下油藏世界生成与 TFC 地质/旧档冲突）、`tfcblacksmithsblueprint` + `tfcforgememory`（自动记录/复用锻造步骤，冲击 TFC 手打锻造进度）、`tfcbutchery` + `UntamedWilds-CE`（野外屠宰 + 外来野生动物模组：肉食/毛皮掉落、腐败、与 TFC 屠宰和 `tfc` 野生动物体系重叠）、`ahandfulofacorns`（橡果采集：与 AFC 树种/季节采集/料理冲突核对）、`handson_tfc_fishing` + `diegesis`（钓鱼机制与 TFC 鱼/季节/水域规则）、`tfcscraping`（刮皮刀：与 TFC 刮皮刀/皮革工艺重叠）、`dieselcompat` 与 `aeronautical_diesel`（与柴油动力/便携引擎/液体燃料标签可能三重叠！）等。
2. 还有一批模组变更在 `CODEX-1.1.0-instance.md` 和 `CODEX-1.1.0-tfcr211-60.md`（已存在于仓库 `context/`）以及 `mod-baseline-1_0-before.json`（`before_1_0_filenames` 为 1.0 初始备份 `changes.json` 的完整 222 个 JAR 文件名）里。可用 Python 对比当前 `CURRENT-ENVIRONMENT.json` 的 JAR/modId 找出**除上述两批以外**新增的功能性模组（排除纯版本号升级、前置库或已移出的模组）。
3. **改动权限边界（重要）**：
   - 只有 `astikorcartsredux` 和 `TFCAstikorCarts` 获得了**直接移除**授权；Animal Harness 获得了**直接进包**授权。
   - 对**其他已在包内的新模组**，用 KubeJS 配方/标签/战利品/数据覆盖、`config/`、`defaultconfigs`、任务书与手册、四语翻译来做适配，修掉已证实的配方冲突、原材料绕过 TFC 冶金体系、复制/无限循环、超廉价跳科技、空标签/不存在的物品条件、误导性四语文本。
   - 如果某个模组整体玩法与整合包方向根本冲突（例如自动矿石标点让探矿锤失去意义、地下油湖破坏 TFC 地质、邮政包裹架空飞艇物流），给出"建议保留适配后的定位（如提高配方成本/改服务端配置）/建议移出"的明确权衡；**未经用户拍板不要擅自再删其他 JAR**（可用数据/配方调整落实适配）。同样保留全部把手全解禁、F131 内存修复、F005/F006 工业板等既有决定。

## 4. `tfcr-fixes` 仓库与本地编译环境（已实测可用）

- 本地克隆路径：`E:\KimiData\kimi\tasks\2026-12-23\22-45-38-2921d7b7\tfcr-fixes`，远程 `https://github.com/GranniXXie/tfcr-fixes`。
- **已为你建好工作分支** `astra/pack-adapt-20261224`（基于远端 `main` 最新 `b12255c`，mod_version 1.7.12），并已推送基线提交 `fcea95e`（把 `build.gradle` 的 `compileOnly` 依赖文件名对齐到当前 1.1 实例真实版本：`ColdSweat-2.4.5.jar`、`tfc_coldsweat-2.1.3.jar`、`fancymenu 3.11.2`、`TFC 4.2.16`、`Firmalife 3.0.16`、`emi-1.1.24`、`kubejs build.381`、`sable 2.0.7`、`sable-companion-common 1.6.0`、`architectury 13.0.11`）。
- 这些 JAR 已复制/提取到 `tfcr-fixes/libs/`（`.gitignore` 忽略 `libs/` 和 `*.jar`，不会误提交 JAR）。如需针对其他模组写 Mixin，可从只读的本地实例 `E:\TFCR2 1.1\.minecraft\versions\tfcr211\mods\` 复制所需 JAR 到 `libs/` 并在 `build.gradle` 增加 `compileOnly files(...)`（`build.gradle` 改动要 commit；注意仓库 README 警告：Cosmonautics 等带 shaded javac 插件的 JAR 不要放编译 classpath，用字符串 `@Mixin(targets=...)`）。若引用 Animal Harness 类，可从上述 `staging-mods/create-animal-harness-0.2.0.jar` 复制进 `libs/` 再加 compileOnly（或同样用字符串 targets）。当前 `neo_version=21.1.152` 编译、`neo_version_range=[21,)`，在当前 NeoForge `21.1.268` 实例上兼容。
- **编译命令（已实测成功）**：仓库 `.gitignore` 的 `*.jar` 导致 `gradle/wrapper/gradle-wrapper.jar` 不在仓库里，**不要用 `./gradlew.bat`**（会报 `ClassNotFoundException: GradleWrapperMain`）。直接用本机已缓存并验证可用的 Gradle 9.6.0（Git Bash 中执行）：
  ```bash
  cd /e/KimiData/kimi/tasks/2026-12-23/22-45-38-2921d7b7/tfcr-fixes && \
  JAVA_HOME='E:\jdk-21.0.12' PATH="/e/jdk-21.0.12/bin:$PATH" \
  "/c/Users/Administrator/.gradle/wrapper/dists/gradle-9.6.0-bin/3yr5qo1p853jn7m5o1j0u2qkd/gradle-9.6.0/bin/gradle" \
    clean build --console=plain \
    -Dhttp.proxyHost=127.0.0.1 -Dhttp.proxyPort=12000 -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=12000
  ```
  首次 NeoForge 用户环境已生成并缓存，增量 `build` 只要约 1–30 秒（远小于 runner 240 秒超时）。产物在 `build/libs/tfcr-fixes-<mod_version>.jar`（JAR 不 commit）。建议给 `mod_version` 递增（例如 `1.7.13` 起）并同步更新 `README.md` 功能列表与 `src/main/resources/tfcr_fixes.mixins.json`。
  - 注意：当前本地实例 `mods/` 里跑的是 `tfcr-fixes-1.7.7.jar`，而仓库 `main` 基线已是 `1.7.12`（1.7.8–1.7.12 是维护者自己已提交的 Flashback 重放兼容与 ScrapingBlockModel NPE 等修复）。从当前 `main` 构建新版会一并带上这些已合入的维护者提交，报告中写清楚版本跨度，由本地执行者备份后替换并实测启动。
- **硬编码修复的使用原则**：优先 KubeJS/配置/数据包解决；确实涉及硬编码（例如动物牵引资格/拉力上限或 TFC/Cold Sweat/KubeJS 硬编码扫描逻辑）才在 `tfcr-fixes` 写小而可审查的 Mixin 或事件处理，client 专属 Mixin 必须放进 `tfcr_fixes.mixins.json` 的 `client` 数组（服务端不会加载类导致崩服），共享逻辑放 `mixins` 数组并注意双侧安全。改 `getThirstContributionFromTemperature` 相关逻辑时，先读已有的 `ThirstTemperatureCacheMixin.java`（10 tick 缓存）——本次 spark 采样中 10 tick 缓存失效时单次全量计算仍约 11 ms，产生了每 0.5 s 一次的小尖刺（4.4 s / 196 s），如与本次掉帧批次交接内容相关可顺带评估，但不要与正在运行的另一个 Astra 任务重复提交。
