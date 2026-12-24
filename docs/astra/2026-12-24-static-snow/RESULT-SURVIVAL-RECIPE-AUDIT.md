# 生存配方与任务物品静态审计｜9275494

**不能说都能做。查到 1 条确定依赖管理员物品的配方（应保留权限锁），另有 7 个 B 级根输入，直接涉及去重 8 条配方，包括蓝图桌；按预算检查点停止新增修复，本批实修 0 条。** 蓝图 01–04 要求的 7 件物品在假设恶魂正常生成掉泪时都有路径；05 是勾选。蓝图桌不是这 7 件之一。余下 2,249 条未分级的模型阻塞（含下游）不是 2,249 个已证实的 bug。

## 复跑及证据边界

在**可信仓库**根目录，Python 3.11+、Node 18+（本次 3.12.16 / 24.21.0）：

```bash
D=docs/astra/2026-12-24-static-snow
F=$D/tools/audit-survival-recipes.py
python -X utf8 "$F" --self-test
python -X utf8 "$F" --mods 'E:/TFCR2 1.1/.minecraft/versions/tfcr211/mods' --logs 'E:/TFCR2 1.1/KIMI/sandbox1/logs'
python -X utf8 "$F" --no-write --explain create:crafting/kinetics/goggles --explain '#c:nuggets/iron' --blocked 'sable_schematic_api|ender_eye'
```

第二条用的是默认路径，写 [摘要](context/survival-recipe-audit-summary.json)。`--explain` 可重复指定物品、配方、`#标签`、`@流体`。摘要记录 JAR 名及条目 CRC 的组合指纹。日志滚动、JAR 或脚本变动可改变结果。未启动游戏。

- **输入并非同一快照。** 顶层 262 JAR，遍历含二级在内 102 个 jarjar 归档；按 [Harness 迁移记录](RESULT-PACK-MODS-HARNESS.md) 排除旧两车模组 372 文件。只读 mods **没有新车 JAR**，`latest.log` 有 Animal Harness 0.2.0；故 8 条取上述已审材料组与仓库语言表建模，标 `harness-doc-model`，不是读取沙盒 JAR。换用迁移后的 `--mods` 将自动以实方代替。`server.log` 仍写 `simulated handles=18` 隐藏，和本分支已删除该隐藏规则不一致；不能用这个日志证明把手已解禁。
- `debug.log` 的服务端 pack 排序作近似顺序，`latest.log` 359 个 modId 与 mods 元数据互补。19,650 条单数目录原方（含 AFC 活动兼容包 102），423 个本地 recipe JSON；同 ID 最后者覆盖，先覆盖再判条件，空占位不回退。唯一旧目录 `titanium-1.21-4.0.57.jar` 的 3 个 `recipes/test_serializer`（`saplings_to_sticks`、`dirt_to_diamod`、`dirt_to_used`）不加入，非任务配方。原版和 NeoForge 本体不在许可 JAR 内，用脚本明列的常用配方、标签补集，不假设所有原版物都可得。
- 13,496 个 item 模型路径、16,356 个语言键候选、25 个启动注册，均非注册表导出。物品标签 1,431（展开空 56），依次合并 replace/remove、可选成员、嵌套闭包、脚本增删和 OEI 别名；未见明确的 `pale_oak` 等已筛后版本直接输入。日志只报物品标签总数 1,633、增 711、删 14，未给逐标签成员，不把推断当实测。
- Python 调用 Node 以记录器离线求值本仓配方和标签声明（含循环、别名、正则），**不运行模组代码**。原方无 type 705，条件排除 1,035，剩 16,974；处理 1,144 删除、216 替换命中、1,209 新增（48 同 ID 覆盖）后共 16,991。KubeJS 381 `RecipesKubeEvent.recipeStream` 处理 originalRecipes，新增单列；不把查看器隐藏算删除。沙盒参照：发现 18,107、跳过 1,036、加 1,209、删 1,295、改 248、失败 0，另有 24 条解析回退；RecipeManager 17,973。差异包括原版缺口、不同批次、过滤器与动态序列化；加载成功不等于生存可得。
- 合并 9,814 个 loot_table，提取 `minecraft:item` 条目。实体、容器、钓鱼等与自然岩土、矿、林、作物等掉落候选 1,320 个；补常识性世界来源、现场动作与流体后 1,355 个种子。不把机器、加工块的自掉落当成凭空获得。反例：若把全部 7,217 种掉落都当种子，阻塞会降到 774，掩盖了机器自身材料问题。反过来剔除已选中箱子等来源，70 条重点方仍仅蓝图桌阻塞。
- 只传播有固定输出的加工关系，另留 1,376 条纯流体辅助边，排除 1,374 条无固定输出、显示、坍塌等。每条方必需组全满足、组内任选；处理标签交集、容器、刀模、催化剂、锻造模板、序列步骤（不要求自有半成品）。概率非零视为可能。10 轮有新增，随后收敛。14,241 条物品方中 2,258 条缺输入；图涉 10,377 个物品 ID，未达 2,191（未达输出 1,150、没有产出边 1,041）。**某个配方阻塞不等于其输出物不可得**。
- C/待查：缺失组中 91 次空/未知标签或空交集，43 次流体，1,019 次找不到产出边，1,237 次上游或循环；按组累计可重叠，含 A/B，见摘要 `graph`。非 A/B 的不自动确诊。未模拟结构方块、事件掉落、职业交易、工作站等级和自举、配比、温度、容器容量、同形抢占、余物状态、配置全部细节；战利品不保证相应实体/地物实际生成。组件及 Java 特殊配方、标签解析先后、同 ID 写回尤其需实测。`post_1211_direct_inputs` 是已知版本模式检测，不是完整注册表验证。

## A/B 根断点与建议（均未改运行文件）

表中 ID 无前缀时为 `minecraft:`。直接＝阻塞且确实要求此输入的方数；解锁＝只把此物补为种子，复跑可少阻塞多少条（含直接），不是建议送物资。B 是基于移除规则、世界条件与产出/掉落图人工复核的强嫌疑，不穷尽。无新 `pack_survival_repair.js` 或 JSON，以下留下一批按 ID 定点处理，不复活科技锁。

|级别、物品|直接 / 解锁|核查与处理建议|
|---|---:|---|
|A `command_block` 命令方块|1 / 1|`computercraft:computer_command` 的硬输入。管理员机器，不能换普通方块；若嫌误导仅考虑隐藏。|
|B `crafting_table` 工作台|1 / 1|TFC `data/minecraft/recipe/crafting_table.json` 恒假；无独立掉落或脚本重建。优先仅对 `sable_schematic_api:blueprint_table` 用 replaceInput 换 `#tfc:workbenches`（36/36，可用 TFC 木工台，沿用机械合成器的处理）。|
|B `ender_eye` 末影之眼|2 / 2|`ender_purge.js` 删本体，漏了 `kaleidoscope_cookery:{pot,flex_pot}/sweet_and_sour_ender_pearls`，除珍珠、碗还硬要眼。先验特殊锅匹配，再一起改料或隐藏；不恢复眼。|
|B `dried_kelp` 原版干海带|1 / 1|`aeroworks:wheel_module_from_styles` 仍要求原版，包已改走 TFC 海带。建议仅此样式转换改 `afc:rubber_bar`；基础 `wheel_module` 另有阀柄、黄铜机壳、发射器方，可做。|
|B `lantern` 原版灯笼|2 / 3|TFC 恒假，`create:haunting/soul_lantern`、`kaleidoscope_tavern:yellow_pendant_lamp` 残留；先查结构拆取，吊灯可考虑 `#tfc:lamps`，不直接放开灵魂灯。|
|B `chorus_flower` 紫颂花、`end_stone` 末地石|各 1 / 单独 0，合补 23|同一个 `immersiveengineering:cloche/chorus_fruit` 双缺口。无末地，月尘不是末地石；紫颂果又卡 13 方（含 `kubejs:end_style_sashimi`）。料理方块掉果不能自举。建议按末地禁用策略清展示。|
|B `shulker_shell` 潜影壳|1 / 18|原版潜影盒方按原版补集建模，染色/漂白不能造第一只。农夫乐事 `scavenging_shulker_shell` 也要求击杀潜影贝。先排查额外奖励，不解禁。|

## 点名核查

### 护目镜已适配

Create 6.0.10 `create:crafting/kinetics/goggles` → `create:goggles`。原 `GPG` 两个 G 是 `#c:glass_blocks`，不是硬编码 Poured Glass。`recipes/create/create.js` 已按 ID 换 **2 个 `tfc:lens`**。`tfc:crafting/silica_glass_batch` 用玻璃钾盐、石灰粉、硅砂；`tfc:glassworking/lens` 吹、拉、滚、锯，吹管和 `tfc:gem_saw` 有路。余下 `#c:strings` 可用羊毛纱，`#c:plates/gold` 可用冷金锭压制的 `create:golden_sheet`。TFC 确有 `tfc:poured_glass`，但 `loot_table/blocks/poured_glass` 掉原版玻璃板，不应把浇筑块直接当作背包中的玻璃。无需再改一次护目镜。

### 航空章节 770B76471F7F0E60

`1F67CB96F0EF37A2` 是勾选，装配器只是图标；`0E9454F2656BBB89` 才验物理装配器，后接可选任务 `6A11B10000000001` 至 `05`。以下是 Sable Photomancy 1.0.1 的 10 个 shaped JSON（同名 ID，前缀 `sable_schematic_api:`），不是把图标和奖励都算任务。

|任务|物品与实际输入|结论|
|---|---|---|
|01|`camera` 黄铜板、泪、框架玻璃板、精密构件|取决于泪|
|02|`blueprint_manuscript` 纸+空白蓝图（纸+浅蓝染料）；`film` 纸、金板、磨制玫瑰石英，一次 8|通|
|03|`film_printer` 槽盖、电子管、黄铜机壳、精密构件、黄铜板、剪贴板|通，另有勾选|
|04|`projector_screen` 青色陶瓦、黄铜板、框架玻璃板，一次 8；`projector_screen_locator` 幕布、`create:transmitter`、泪|幕布通，定位块需泪|
|04|`projector` 底座、黄铜板、精密构件、框架玻璃板、泪；`projector_base` 安山脚手架+安山机壳|底座通，放映机需泪|
|05|勾选|不验物品|
|附查|`honey_welder` 黄铜板、电子管、玻璃瓶、链；`blueprint_table` 纸、蓝染料、平滑石、原版工作台|焊枪通；桌见 B，不是上述物品方前置|

- **泪为条件性来源，不能据日志认定必掉。** 三个眼位都被 `ender_purge.js` 换成 `minecraft:ghast_tear`，各一。未见生效产泪方（Create 的 elementaryores 兼容不满足）或模组/包内产泪表、删恶魂掉落规则；原版实体表不在许可 JAR。Beneath 2.0.5 沿用下界群系，`nether_removals` 为 remove_features，不是 remove_spawns；`AncientAltarBlockEntity` 的 GHAST 是音效，不是产泪。TFC 配置 `enableVanillaMonsters=true`、地表限制开启，`enableNetherPortals=false`，`event/nether.js` 限制普通门，Beneath `allowSacrifice=true`。故按非和平、献祭进下界后下界荒地等保留原版恶魂及掉泪建模；**未实证该存档会刷**。去掉该种子多阻塞 9 方。眼已被删，不能说比眼更难；若实测无恶魂，可评估这三个位置改猪灵交易表已有的 `minecraft:ender_pearl`，保留下界门槛。
- 黄铜：铜锌液合金→锭模→`create:pressing/brass_ingot`（覆盖要求 `#c:ingots/brass` 且冷却）。精密构件**不是原方原封保留**：`create.js`、`sequenced_scrap_tfc.js` 删原方，记录到 `kubejs:` 和 `create:` 两个 `sequenced_assembly/precision_mechanism`；金板起步，小齿轮、大齿轮、铁粒部署 5 轮，概率成品，副产不同。实机核两 ID 是否共存、抢占。框架玻璃板可经浇筑掉板或电弧玻璃→`kubejs:crafting/glass_pane`→`#c:glass_panes/colorless` 切石。黏土块 1399°C 加热→陶瓦→`tfc:barrel/cyan_terracotta` 用青色染液。平滑石候选：全局石头替换后农夫乐事 `salvaging/stone`→圆石→森罗石磨，须实测替换是否进该序列化器。

### Animal Harness 和 Simulated 把手

- `081A4C6416F8C6F4`：木轮→轴→挂钩；驾驶分支验 `simulated:physics_assembler`、`minecraft:lead` 并勾选，铁箍轮是另一分支。按迁移记录，`aeronautics_harness:wooden_wheel` 用板、树枝；`large_wooden_wheel` 再包板。`cart_axle` 用板、树枝、实木；`hitch` 用板、实木。`animal_harness.js` 对这两个 ID 的 `#minecraft:logs` 改为 `#aeronautics_harness:timbers`，正则候选 240、可达 158（模型名不等于注册数）；`misc.js` 统一 `#c:rods/wooden`。取 TFC 橡木原木即可，不靠燃料捆。
- `iron_rim_wheel`、`large_iron_rim_wheel` 各用同尺寸木轮和 `#c:rods/wrought_iron`（唯一 `tfc:metal/rod/wrought_iron`，砧或 IE 杆模）；`wide_wheel`、`large_wide_wheel` 各用同尺寸两铁箍轮。没有发现删除规则或创造件，但请用迁移后 JAR 再验 8 方及非 TFC 配方条件。物理装配器在内嵌 Simulated 包：安山合金、拉杆、安山机壳；TFC 接管 `minecraft:lead` 用 5 黄麻纤维（`tfc:barrel/jute_fiber` 黄麻泡水）。未验证驯养或挂接。
- 实读 `create-aeronautics-bundled` 内 `simulated` 的 **19 条**把手方，18 个成品加 `handle_undye`，本分支未删，图中全部可达。`iron_handle` = 安山合金+`#c:nuggets/iron`。模组及包内未查到补 TFC 铁粒的条目，按 NeoForge 基础标签仅 `minecraft:iron_nugget`（**不是日志成员导出**）。矿液→生铁团、精炼、`tfc:anvil/metal/ingot/wrought_iron`，再 `kubejs:crafting/iron_nugget_from_wrought_iron` 一拆九。`create.js` 重建的安山合金工作台方还需散安山岩和石英；不是只靠禁用的石器敲击。`copper_handle` = 铁把手+`#c:nuggets/copper`，Create 与 IE 铜粒都有候选，Create 铜锭标签拆九；16 色各耗铁把手+对应染料。`#simulated:handle_variants` 17 个成员退回铁把手，可再染，不是凭空获得第一把。外部要用新脚本重启查显示及实际取出。

### C1/C2/C3 与 ST-01

- **C1** `diesel.js` 实际换料命中 19 方，未见模型阻塞。储液罐、保险库依赖 `#c:barrels/wooden`，按 NeoForge 含原版桶，`kubejs:barrel` 由工业铁板和木箱标签提供。不能把这个假设扩展成所有桶液都能转移；CDG 原油桶、药液、粉料等旁路仍需复核。
- **C2** `westernpump:fuel_pump`、`handson_fishing.js` 命中的方、设计桌（蓝染料、锤、桶架、青铜薄板、黄铜机件）、9 个刮皮及 5 个 UntamedWilds 本地覆盖输入有路。12 条 `tfcbutchery` 本地分切/加热都要先取野牛或鹿的腰肉、肋排、腱肉，事件屠宰不在图内，列 C，不能据此添加肉源。明细见 `selected_local_overlays`。
- **C3** `pack_c3_adapt.js` 命中 57 方，另两条 `create_horns` 序列 JSON 也可达。`#tfc:lamps` 9/9：`tfc:metal/lamp/` 下 copper、bronze、bismuth_bronze、black_bronze、wrought_iron、steel、black_steel、blue_steel、red_steel。例：铜锭一级砧出未完成灯，配 `tfc:lamp_glass`；灯罩吹制需玻璃料、吹管、夹钳、桨、宝石锯，灯方不直接吃木炭。地图标记块另要雕纹石砖，按 `misc.js` 换石头→石砖→台阶→雕纹石砖的原版补集成立，需验。
- `#c:stones/smooth` 21/21（凿平岩石）；`#c:ingots/brass` 2/2、`#c:ingots/zinc` 1/2，可靠路线分别用 TFC 黄铜、闪锌矿熔铸锌，不依赖 Create 压块解压。`#c:strings` 3/3（羊毛纱、菠萝纱、原版线）。`#kubejs:tfcr/industrial_plates/{copper,iron}` 各 2/2（Create sheet、IE plate，冷锭压板可走，不含双锭锻板）。`afc:rubber_bar` 有 `afc:tree_tapping/hevea_latex` 天然橡胶树乳胶+硫粉→`afc:pot/rubber`。上述比例均为模型可达/候选，非注册表承诺。软管铜背罐为 Java 特殊方，不能用图证明两个升级方；锻造需模板，堡垒桥箱表有下界合金升级模板，还应核实 `minecraft:smithing` 删除过滤是否匹配实际序列化器。
- **ST-01 是 15 份覆盖，不是 15 份有效 WoodenCog 方**。`woodencog:welding/` 的 `red_steel_diving_boots`、`red_steel_diving_helmet`、`redsteel_backtank` 均可从对应红钢装备及 Create 铜潜水靴、头盔、背罐进入五级焊接。`woodencog:milling/quartz` 原石英岩可采，5% 出石英；8 条旧泥砖切削仍恒假，不恢复。另三条：Mpingo 树苗+合适 TFC 土可进玻璃罩；玫瑰底板有玫瑰与基础板，后者需木料及野紫葡萄藤（有 configured/placed feature 和方块掉落，须对气候）。
- `firmalife:crafting/unjarring_food/raw_honey` **直接要求 `firmalife:jar/honey`**，非空罐标签；野蜂巢掉落表 `honey=true` 可掉 1–6 生蜜，故不是只能开罐再装罐的循环。空罐+`#jammies:lids`（`tfc:jar_lid`、`firmalife:stainless_steel_jar_lid`）→带盖空罐，8 份未腐生蜜装罐；开罐预期 8 蜜，返 1 带盖罐并 `jammies:copy_lid`，需实测盖型及余物。生蜜还可经 `create:mixing/honey` 出流体，500 mB `#c:honey` + 铁板灌注为航空旧任务 `simulated:honey_glue`。

## 验收与剩余风险

复用 `check-pack-harness.py` 的 SNBT 解析器，759 个任务中抽出 599 个 ID 或简单 item_tag 检查（532 种），不把图标、奖励当要求或免费来源。46 个复杂过滤器另计；12 个任务的未达项按任务 ID 见 `quest_tasks.unresolved`，包括砖炉底、磁盘、Beneath 物品、沃土、水壶、奶酪/酒/葡萄、浮空石及魂泉灯。重点抽查交互成型、特殊配方与掉落，不据此改任务。此工具也不判任务依赖或 NBT 验收。

优先冷启动确认三处泪、工作台、实木与把手标签，做一次从材料到 04 的生存流程；再验两种盖、玻璃、软管升级、屠宰。自测覆盖条件、标签覆盖/可选/环、正则、OR、保留催化剂、模板、自循环及版本检测。两次生成摘要一致（47,064 B）；本批只有工具、摘要、报告，无运行脚本或 `.id()` 新增，`node --check` 修补脚本项不适用。
