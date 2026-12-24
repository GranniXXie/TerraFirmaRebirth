# PACK-HARNESS-MODS · F133

**仓库适配，未写本地实例、存档或官服。** 以分支 `6db4573`（保留 F132）和 `CURRENT-ENVIRONMENT.json` 的 262 个顶层 JAR、48 条内嵌记录为入点。不能直接用旧 1.0 manifest 还原 1.1。`runtime_status=not_tested`：下文“确认”仅指静态文件、字节码或编译，不能替代启动、热重载、联机或性能证据。

## A · 正式载具与旧车迁移

### 发布清单（Kimi 实例与服主分别执行）

1. 停服/关客户端，完整备份并留哈希：mods、配置、资源、脚本、世界（含 FTB Teams/Quests、玩家数据）。先公告并在**仍有旧模组时**卸货、卸动物、回收装备。移除后旧车实体、物品、方块及车内物资可能永久消失，**无自动转换**；先在旧档副本试，回滚须整套复原，不能只装回 JAR。
2. 两端从 `mods/` 移出 `astikorcartsredux-1.2.4.jar`、`TFCAstikorCarts-1.21.x-1.2.4.jar`；保留 `TFCRegistryAPI-1.21.x-1.2.jar`（顶层声明扫描未见其它需要它或两旧车的模组，不在删除授权内）。两端必装 `E:/KimiData/kimi/tasks/2026-12-23/22-45-38-2921d7b7/staging-mods/create-animal-harness-0.2.0.jar`，167007 B，SHA-256 `f121f77ed0ad98703043100e3d76fbb724c824d068f195a4288dc48846325aec`。**须连同 B 发布**，不是只加 JAR。ARR：[CF 文件 10049641](https://www.curseforge.com/minecraft/mc-mods/create-animal-harness/files/10049641)，1.1 导出请解析为 required 的项目/文件对，不将 jar 放 overrides、Git 或镜像；非 CF 服包先核授权。`modlist.html`、`local-mods/README.md` 登记必装；旧 `manifest.json` 只剔除审计表核实的 844019/8054123 与 916493/8590778，不猜新项目号，不用它替换实例依赖。
3. **同步须处理删除**，不能只覆盖。删 `config/{astikorcartsredux-client,astikorcartsredux-common,tfcastikorcarts-common}.toml`、`kubejs/server_scripts/recipes/astikorcarts.js`、`kubejs/assets/tfcastikorcarts/`（662 项）、`kubejs/assets/astikorcartsredux/lang/zh_cn.json`。共 667 个跟踪文件，删除路径全数核对。客户端另同步 `global_packs/required_resources/群峦1.21.1本体及全附属完整汉化包v1.1.zip`（只去掉旧语言文件和两目录，其余 188 个条目解压内容逐项哈希相同）。
4. 同步 `config/ftbquests/quests/chapters/081A4C6416F8C6F4.snbt`、`config/ftbquests/quests/lang/{zh_cn,en_us,ru_ru,es_es}.snbt`、`config/carryon-common.toml`（只在原 forbiddenTiles 加 `aeronautics_harness:*`，防有轮轴、含队伍链接的方块实体被单独搬走）。客户端同步 `config/jei/ingredient-list-mod-sort-order.ini`、`config/lambdynlights.toml`（移除两个旧实体表，7+486 项）、`config/sound_physics_remastered/sound_rates.properties`、`config/aeronautics_harness-client.toml`（`blocky_wheels = true`，八边八辐，只改外观）。已有玩家偏好按差异合并。
5. 服务端/单机同步 `config/aeronautics_harness-server.toml`，同时提供 `defaultconfigs/aeronautics_harness-server.toml` 同值模板。HarnessMod 用 FML 标准 CLIENT/SERVER 注册；当前仓库和实例的 `config/` 分别有 49、62 个 `*-server.toml`（含 `create-server.toml`），两处 `config/fml.toml` 均指定 `defaultConfigPath = "defaultconfigs"`。1.21.1 以全局 config 为基准，模板不保证覆盖世界特例。**逐档检查/手动同步** 单机 `saves/<世界>/serverconfig/aeronautics_harness-server.toml`、官服 `<level-name>/serverconfig/aeronautics_harness-server.toml`：根键 `max_team_size = 4`，开服复核生效值。未读写实际存档。0.2.0 允许 1–12、代码默认 8；取 4 是每挂钩环而非全车，兼顾官网四头说明、畜力上限与多人实体开销；降低不自动解开已有队伍。
6. 合并 `kubejs/server_scripts/{recipes/animal_harness.js,tags/item.js,recipe_viewer_hide.js}`，`kubejs/data/{aeronautics_harness/tags/entity_type/draft_animals,tfc/tags/entity_type/leashable_wild_animals,kubejs/tags/item/heavy_vehicles}.json`，`kubejs/assets/aeronautics_harness/lang/<四语>.json` 和 `kubejs/assets/tfc/patchouli_books/field_guide/<四语>/entries/tfcr/pack_changes.json`。专服勿装客户端专用模组/配置；不要批量复制有旧协议差异的模组目录。前序 F005/F006、F131、全部把手、F132 等按各自报告同步，不以旧实例整树覆盖分支。

### 为什么这样改

- MC 1.21.1 / NeoForge 21.1.268 / FML 4.0.45；核对 JAR `neoforge.mods.toml`：Create 6.0.10 ∈ [6.0.10,6.1)，Sable 2.0.7 ∈ [2.0.6,2.1)，`create-aeronautics-bundled` 内 simulated 和可选 offroad 均 1.3.3 ∈ [1.3.3,1.4)。Offroad 几何集成可触发。两个方块实体、六个轮子组件；保留 Sable 的 `silent_assembly_removal` 车轴项。`HarnessMod` 把旧 hitch 名归一到 hitch，harness/reins 是 `minecraft:lead` 别名，非新物品；保留 Simulated 创造分区和 JEI/EMI 可见性。`aerospace.js`、`jei_cleanup.js`、`remove.js` 和 OEI 替换表没有命中新八件。`heavy_vehicles` 服务于 `tfc/tfc/item_size/vehicles.json`，删 287 个旧成员、两个 1.21.1 不存在的苍白橡木船，保留 18 个船筏；零件不是整车，不套 huge/very_heavy。
- TFC 4.2.16 `WildAnimal.canBeLeashed()` 直接返回 `Helpers.isEntity(this, LEASHABLE_WILD_ANIMALS)`。本次数据索引中此名唯一输入就是新 JAR 的 `#aeronautics_harness:draft_animals`，故 `replace:true, values:[]` 恢复原空集；未来新增其它合法贡献须复查。牵引表单独 replace 成 TFC 马、驴、骡、牛、牦牛、麝牛，非原版替代品。猛兽、野猪、驼鹿不再借标签套绳/套车；宠物外观适配不代表应承担货运。`TfcPredatorDraftMixin` 的唤醒路径不再有合法猛兽队员；不改 Wary Predators AI。`MobDraftMixin` 对被控制的非马属让出移动。`TowedInteractionHandler` 另用 `simulated:rope_coupling` 和 `canBeLeashed`，不是拴绳或 Harness 的资格，原 `max_ropes_per_entity=2` 不变，勿混接。
- `javap -c -p` 展开 Harness 全 52 类。`DraftAnimals.eligible` 只查活着、非幼体和类型；`canHarness` 允许非 Ownable 或无主，有主才比 UUID。`HitchEntity.leashedAnimals` 要求牵绳者本人、无乘骑，`attachFromLeash` 检查 ServerSubLevel、数量、前方投影 ≥0.75、距离 ≤6；`tick` 还会重查 eligible，故**只限标签不足**。B 需执行成年/熟悉度和马主限制。`force` 在本包马/驴/骡为 320/245/355 × scale²；非马属为 `clamp(510×fit.length×width×(top-bottom),12,1250)`。步幅从 MOVEMENT_SPEED、摩擦和方块速度系数算，取队内最慢；接地且非水中的成员贡献实际牵引力。质量有效时 `loadPace = clamp((0.75 - 车质量/全队总力)/0.5,0,1)`，≤0.25 满速、≥0.75 超载，不等于背包槽数。无需重写物理。
- 对照原生及同形配方：`misc.js` 已全局 stick → `#c:rods/wooden`（TFC/AFC/Beneath 树枝等）；木轮 4 木板+树枝，大轮再包 8 板。`#minecraft:logs_that_burn` 含 TFC 树枝捆、干仙人掌，故仅车轴（2 板+树枝+原木）和挂钩环（3 板+原木）将原木收紧为 TFC/AFC/Beneath 实木/去皮系列。Create 底盘另需安山合金，水车中心为传动杆或水车，未见相同输入。保留带 TFC 条件的大小铁箍轮各耗 1 根 `#c:rods/wrought_iron`（TFC 锻铁杆；三级砧三次击打或 IE 杆模 2400 能量，一锭两根；回炉单根 50 mB），非 TFC 铁粒路线条件不成立；同尺寸两铁箍轮合一宽轮，无拆分逆配方。拴绳原生 TFC 配方 5 黄麻纤维。先木工，再安山合金物理装配，箍铁是升级而非驾驶硬门槛。

### 物流运输与列车 · 任务迁移

保留原布局和 XP 奖励 ID；旧专车任务与子任务换号，旧达成不代打新内容。下表旧尾号前缀 `7B2E0000000000`。物品不消耗；先持有再装，试驾用确认项，不伪称能检测开车。

|旧尾号|现任务 ID|物品/子任务 ID|前置（尾号）|XP|
|---|---|---|---|---|
|20|7DA4ADB609684513|wooden_wheel 6C3DB765DADC2524|无|15|
|21|7176EDDBC906BB72|cart_axle 30B9BEFE372E904B|20|20|
|22|44379162B8287336|hitch 375B760E2C6ACA63|21|25|
|23|0E74A7D143728B96|simulated:physics_assembler 5848183E409B878A、minecraft:lead 03ED516E4DAE1CF4、确认 3103047341A3FFB6|22|15|
|24|2412FAF6C2780535|iron_rim_wheel 4225198FCD6FA493|22|25|
|25|7B2E000000000025|水路原文/确认保留|24→21，避免铁器锁船|15|
|2A|7B2E00000000002A|Towed 改图标及说明，确认项不变|新 22|10|

四语实际在 `config/ftbquests/quests/lang`，同步手册与 32 个原键 + 4 个配置键，UTF-8 无 BOM。操作核对 `CartAxleBlock.useItemOn`、Simulated 的 `physics_assembler_intro`、`HitchBlock`、`Controls`、`HarnessClient`：每轴一个轮，朝外端面安装；胶选、按住右键拉装配器拉杆；每头一绳另留一根，近处主手持绳朝队伍右键后上车。Shift 允许玩家自行走动，不是车的低速挡。

静态复核：`python -X utf8 docs/astra/2026-12-24-static-snow/tools/check-pack-harness.py ../staging-mods/create-animal-harness-0.2.0.jar`。45 份 SNBT、755 任务、763 依赖全书可解析；**56 条是原有跨章依赖**，对照基线未动，不能为强求单文件而删除。迁移分支全在同章。1080 处物品 ID、112 个 item_tag 语法与 1943 个在用四语键检查；原来两条无对应任务的外语确认键不在引用集。Python 扫描 `config/`、`kubejs/` 及必需资源包旧命名空间与七类失效标签为 0。另对本批变更做 JSON、TOML、Node 语法、台账既有项逐项相等与 `git diff --check`。
