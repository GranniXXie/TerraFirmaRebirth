# PACK-MODS-C3-FINISH · F133 · 1.1.0release 检查点

**配方已提交，六模组翻译未写入，整包未实机验收。** 收到预算检查点即停止新增修复。基线 `7e6c0af`，分支 `astra/mods-c3-finish-20261224`，配方提交 `4168f4b8f1cb4cdfd7e5d1c59cc2a9a7af8620ca`。唯一游戏增量：[pack_c3_adapt.js](../../../kubejs/server_scripts/recipes/pack_c3_adapt.js)。不改实例、JAR、任务书、手册、版本或打包文件。沿用 [C1](RESULT-PACK-MODS-C.md)、[C2 和 C3 初审](RESULT-PACK-MODS-C2-C3.md)，本次结论替代初审的 C3 待办中相应部分。

## 已改：8 个模组，58 条不同配方

原文、条件与 JAR 文件名逐条见 [c3-static-audit.json](context/pack-harness-and-new-mods/c3-static-audit.json) 的 `mods.<id>.recipes`。下表 `{a,b}` 为路径展开。只调整装配输入，不改产量、配方 ID、染色组件、冶炼或世界生成。

|原配方 ID|旧输入 → 新输入及用量|
|---|---|
|`create_horns:crafting/bulb_horn`|1 `minecraft:dried_kelp` → 1 `afc:rubber_bar`，气囊。|
|`simulatedhoses:{flexible_auger_port,fluid_quick_connect,hose_coupler,pressure_nozzle}`|同上按格替换，依次为 1、1、3、1 条；`hose_coupler` 仍出 2。|
|`createpowertrain:physical_fluid_hose`|B、D 两处干海带各换 1 橡胶条，仍出 2。|
|`maptablesable:markerblock`|中心 `minecraft:lantern` → `#tfc:lamps`，仍出 2。TFC 4.2.16 同 ID 灯笼为 `neoforge:false`；标签 9 种金属灯，例如 `tfc:anvil/metal/unfinished_lamp/copper` 一级砧 1 铜锭，配 `tfc:glassworking/lamp_glass` 的灯罩走 `tfc:crafting/metal/lamp/copper`。不用额外红石、石英或萤石；建议用空铜灯。|
|`cablecars:{rodelbahn,rodelbahn_classic}`|各 3 `create:cut_ochrum` → 3 `#c:stones/smooth`（TFC 21 种，例 `tfc:rock/smooth/andesite`，有 `tfc:{chisel,crafting}/rock/smooth/andesite`）。各 3 安山合金块、前者 1 黑羊毛不变。|
|`create_avionics:radar_mk1`、`aeronautics_camera:{camera,camera_linker}`|`create:brass_ingot` → `#c:ingots/brass`，各 2、2、1 锭。不是无黄铜：`create:mixing/brass_ingot` 加热铜锌各一出二；已有群峦黄铜无需另开一炉。|
|`createpowertrain:copycat_physical_hose`、`synaxis:camera`|`create:zinc_ingot` → `#c:ingots/zinc`，各 1、2 锭。Create 六条熔炉/高炉路线和两条压缩/解压均被 `recipes/remove.js` 禁用。两种锭标签分别含 Create 和 TFC，`tfc:casting/{brass,zinc}_ingot` 每锭 100 mB。|
|`create_avionics:hygrometer`|1 `minecraft:string` → `#c:strings`。原版线有 `create:milling/wool` 等入口，但不应要求已有羊毛纱的玩家先织布、织块再磨回线。沿用 `simulated:rope_coupling` 口径，含 `tfc:wool_yarn`、`firmalife:pineapple_yarn`。|
|`create_avionics:{radar_mk1,barometer}`|`create:copper_sheet` → `#kubejs:tfcr/industrial_plates/copper`，各 3、1 张。雷达同时改锭、板，只计一个 ID。|
|`createpowertrain:{physical_hose_winch,rope_hook,starter}`|`create:iron_sheet` → `#kubejs:tfcr/industrial_plates/iron`，各 1、1、4 张。|
|`simulatedhoses:flexible_auger_connector`、`simulatedhoses:{clamp,large_clamp}/<16 色>`|`#c:plates/iron` → 同一工业铁板，限该模组无序合成，当前 33 条。每件配方 1 板，夹具仍出 4/2。|
|`create_horns:crafting/{bike_bell,car_dual_horn,klaxon_horn,scooter_beep}`、`create_horns:mechanical_crafting/diesel_train_horn`、`create_horns:sequenced_assembly/truck_airhorn`|同上收窄铁板。KubeJS Create build.18 的 `recipe_schema/sequenced_assembly.json` 将 `sequence` 标为 `other`，build.381 `KubeRecipe.replaceInput` 只遍历输入。故仅卡车气喇叭删后同 ID 重建，逐字段比对只改第二步部署器的标签，储液罐起步，装管、装板、压制仍循环 3 次。|

- **干海带**：6 个 ID 共 9 格。`jei_cleanup.js` 只藏条目；熔炉、烟熏、营火另被移除。模组配方输出原版干海带仅见森罗竹盘及砂锅 1–9，`misc.js` 已指定改出 `tfc:food/dried_kelp`，竹盘回湿反要原版干海带。`recipes/tfc/tfc.js` 删除 `farmerstfc:heating/dried_kelp`，改 `#tfc:plants/kelp` 200°C；TFC 自带 `heating/food/dried_kelp` 用巨藻花，两者都出群峦食物。工业件不依赖这个回环或易腐品；`create:mixing/rubber_bar` 耗硫粉和 200 mB 胶乳加热，前置注液器已有皮革路线。不改隐藏表。
- **赭金石**：Create 6.0.10 `cut_ochrum_from_stone_types_ochrum_stonecutting` 只收同族，粉碎原石是出金，不是造石。虽 `disableWorldGen=false` 且 TFC 原岩进 `stone_ore_replaceables`，含赭金石的 `striated_ores_overworld` 群系修改器另要求 `#minecraft:is_overworld`，未发现包内把 TFC 预设群系挂入的依据。不把原石当作可靠前置，也不声称一切世界都不生成。
- **F032**：`kubejs/data/kubejs/tags/item/tfcr/industrial_plates/{iron,copper}.json` 分别仅含 `create:<金属>_sheet` 和 `immersiveengineering:plate_<金属>`。现有 `create:pressing/{iron,copper}_ingot` 冷锭压板、`tfc_ie_addon:anvil/plate_{iron,copper}` 一锭一板均可用，固定单厂会要求重做；`tags/item.js` 还向宽铁板标签加了双锭锻铁薄板，不能混收。本次不改全局标签。

## 核过而未改：可获得或无静态断链证据

1. **地图桌**：`misc.js` 全局石头 → `#c:stones`（TFC raw、hardened）、木棍 → `#c:rods/wooden`。`markerblock` 的 5 石头已覆盖，3 `minecraft:chiseled_stone_bricks` 本身不是全局匹配项，但原版石头合石砖 → 石砖台阶 → 两台阶合雕纹石砖的起点也受益；没查到这条链的禁用，不再直接放宽成普通砖。`mapblock` 的制图台按原版 2 纸 + 4 木板；`tfc:scraping/paper`、`tfc:crafting/paper` 仍在，`#minecraft:planks` 有 TFC 木板。`linkedmapitem` 的红石火把不是 `redstone.js` 补的；它和 `create_horns:crafting/scooter_beep` 的音符盒未见 TFC 同 ID 禁用或脚本删除，保留原版红石 + 木棍 / 8 木板路线。`create/milling.js` 朱砂或冰晶石磨红石，`redstone.js` 有指南针、比较器、中继器等；TFC 接管空地图（纸 + 皮革）。`mob_upgrade` 8 腐肉保留：TFC 覆盖的僵尸、溺尸表掉 0–2，`tfc:blocks/groundcover/rotten_flesh` 也掉；森罗 `bamboo_tray/wetting/leather_to_rotten_flesh` 可用皮革。未以旧脚本注释替代实际删除规则。
2. **其余金属/宝石**：`synaxis:cimulink/{control_circuit_blank,awe_in_wand}`、`simulatedhoses:{hose_connector,hose_winch}`、喇叭的三条铜板输入本就是 `#c:plates/copper`，当前恰与 F032 同成员。`kubejs:brass_sheet`、`kubejs:copper_sheet` 各一锻板剪二。`synaxis:camera` 的 `minecraft:amethyst_shard` 已在 `kubejs/data/oei/replacements/tfc_unification.json` 映射 `tfc:gem/amethyst`，OEI 的 recipe 规则含 `item`，有 `tfc:crafting/gem/amethyst`。重锚铁锭同理映射锻铁。铁粒有 `kubejs:crafting/iron_nugget_from_wrought_iron`，铜粒有 `create:crafting/materials/copper_nugget`。
3. **羊毛与染料**：`tfc:crafting/wool_yarn` 纺 8 纱，`tfc:loom/wool_cloth` 16 纱一布，`tfc:loom/white_wool` 4 布出 8 原版白羊毛；另 15 色均有 `tfc:barrel/<色>_wool`，白羊毛 + 25 mB 同色 TFC 染液，1200 tick。`tfc:crafting/black_dye` 炭粉/焦炭粉，`tfc:pot/black_dye` 黑染料 + 1000 mB 水。故不动索道黑羊毛、夹具对应色和 `synaxis:cimulink/cimulink_low_pass` 的 `#minecraft:wool`（原版 16 色块，不是 `tfc:wool`）。
   - TFC 有 **16** 张锅制染液配方，消耗原版染料物品；其中 **15** 色物品有 TFC 合成/手磨直接产出，青色走原版蓝 + 绿，两者都有 TFC 产出。`ClampDyeingRecipe` 认 `DyeItem`，`DyeFluids` 枚举 `DyeColor`。无 `dye_depot` 跳过 32 夹具、16 染液，无 `bits_n_dyes` 跳过 2 条；无 `create_dragons_plus` 时 16 张常规 mixing 均保留（`#c:dyes/<色>` + 250 mB 水 → 250 mB 模组染液）。不强开可选分支，不拿 TFC 流体代替染料物品。
   - **边界**：仅在获准的 mods JAR 和包内查表；`#minecraft:wool`、`#c:dyes/*`、`#c:nuggets/iron`、`#c:ingots/netherite` 等依赖原版/NeoForge 内置成员。未见覆盖清空；Create 引用 `ItemTags.WOOL` 与粒、锭常量，IE `Utils` 和 CC `PlatformHelperImpl` 均引用 16 个 `Tags.Items.DYES_*`。这是内置标签依据，不是运行时成员导出。需验各色对应 `minecraft:<色>_dye`、原版羊毛、铁粒和下界合金锭；同验配重石 `#c:cobblestones` 根是否收到 TFC `/normal`。不据 mods 索引无直接成员误判为空。
4. **背罐**：`enableNetherPortals=false` 不等于没有下界。`tfc:overworld` 保留 `minecraft:the_nether` 的 nether 多噪声预设；`beneath-server.toml` 开启祭祀，`PortalUtil` 有造门分支。Beneath 2.0.5 的 26 个堡垒遗迹 NBT 中可见四种箱表引用。其 JAR 四表没有模板，但仓库 `kubejs/data/minecraft/loot_table/chests/bastion_{bridge,hoglin_stable,other,treasure}.json` **均有** `minecraft:netherite_upgrade_smithing_template` 抽取项。非要塞箱、非必出，存档结构开关、覆盖顺序及新箱实际掉落待测。TFC 同 ID 锻造台为两黑染料、工作台、锻铁薄板；`recipes/ie/arc_furnace.js` 有两条下界合金锭，`recipes/kubejs.js` 有蓝钢胸甲升级。
   - `minecraft:smithing` 删除过滤不匹配两种实际序列化器。保留 `simulatedhoses:netherite_fluid_backtank`（`minecraft:smithing_transform`，铜液罐作基底 + 下界合金锭，沿用基底组件）和 `_from_netherite`（`simulatedhoses:fluid_keeping_smithing`，下界合金胸甲作基底，铜液罐作附加物）。`javap` 见 `FluidKeepingSmithingRecipe.assemble` 先调用父类，再从附加物复制存在的 `BACKTANK_FLUID`、`BACKTANK_SECOND_FLUID`、`BACKTANK_FEED`。动态 `FluidBacktankRecipe` 另复制组件补丁。无证据需要绕模板或普通无序合成。

## 检查点状态与验证

- `ballastmod-0.1.1.jar`：**`sandbox_verified_by_kimi`**。原声明 `[21.0.0-beta,21.1.227)` 不直接覆盖 21.1.268；据 Kimi 外部沙盒，NeoForge **21.1.268** 冷启动正常加载并列出模组，FML 4.0.45 的 21.0.166 额外匹配生效。非本次整包验收，不改范围。
- `tfc_sample_tracker` **决定保留**。客户端拾样记当前位置便于回找，不揭示未知矿脉；取箱误标仍需验。请外部同步发行说明，本次不改 `local-mods/README.md`。
- **未做译文**：检查点前核了以下 JAR，无自带中西语言文件，包内对应 KubeJS 路径亦无待合并文件。无本批语言 JSON 或占位符验证结果，不能计作完成。

|模组|en_us|新增 zh_cn|新增 es_es|
|---|---:|---:|---:|
|createodometer|43|0|0|
|ballastmod|12|0|0|
|airshiptimetable|10|0|0|
|maptablesable|5|0|0|
|heavyanchor|15|0|0|
|genviewermarker|42|0|0|
|合计|127|0|0|

续批按 JAR 原键补两语各 127 键，保留 `%s` 和 `§` 色码，含 `allowTripReset`。时刻表有 `navigator.enabled` 配置但英文表无配置键；地形标记有 `configuration.*`。

### 静态自检

- 只读比对环境清单 262 个顶层 SHA-256，数据索引排除两旧车，计 48 条内嵌记录，含包内数据。C3 17 个 JAR 的 239 条 `data/<ns>/recipe/` 与初审逐条相同。按安装与钢标签条件重算 185 候选、54 跳过。不是游戏加载数。
- `node --check` 通过；临时 Node 捕获实际 JS 的事件调用，Python 对源 JSON 模拟输入替换。26 次 `replaceInput` 命中 58 对配方/输入、57 个不同 ID，加唯一 1 条已核源的 `remove` + 同 ID 重建，共 **58 条**。额外 ID 0、冲突 0；对比形状、组、条件、类型和输出，另逐项核 32 个夹具颜色/数量、16 张染液、2 个原升级和 4 张模板表。6 条原版干海带残留 0。
- 脚本引入或重写的 **5 个物品 ID、7 个标签**（锭各 2、工业板各 2、灯 9、平滑岩 21、线 2 个已索引直接成员）查英文键、配方产出、启动脚本及标签合并，未知引用及成员 **0**。再计未换格、输出和中间件，按现有石头替换与 OEI 模拟后共 89 个物品、12 个标签。继承的雕纹石砖、音符盒为原版合成输出，另有 Create `Items.CHISELED_STONE_BRICKS`、TFC `Blocks.NOTE_BLOCK` 字节码依据；继承的铁粒标签依赖内置，见上。临时工具已删。
- `python -X utf8` 运行 `tools/check-pack-harness.py`（无可选外部 JAR 参数，45 SNBT、755 任务、763 依赖、1943 语言键）、`tools/check-pack-mods-c.py`（默认环境路径）均过。仅台账 JSON 更新，保持原 162 个 ID，F133 `committed_partial_fix` / `not_tested`。

### 给 Kimi：仍需实机验收

1. 备份后只同步上方配方脚本到隔离服、单机与发行客户端，整套重启。看脚本、配方及空标签错误，导出上述内置标签；JEI/EMI 搜索、自动填充、实际合成核对 6 条橡胶件、地图桌 5 项（特别是原版石砖链、制图台、红石火把）和两种索道，核音符盒、黑羊毛及配重石。
2. 用 TFC 锭、羊毛纱、两种工业板分别试航电、两套相机和传动件；双锭锻板作负例。验机械合成和三轮部署，16 色大小夹具、二次染色及混液；软管拉断与重连核余量。
3. 新区找堡垒遗迹查模板，测两种锻造、右击扩容、主副液量、供液模式、附魔及重登守恒。再验拾样、里程清零权限、时刻表、移动对接；其余沿用前批隔离双人清单。未启动游戏，不作发布放行。
