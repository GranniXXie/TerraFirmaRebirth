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

## B · tfcr-fixes 1.7.13（已推送；必须与 A 一起验收）

|仓库 / 分支|功能提交|状态|
|---|---|---|
|整合包 `astra/static-snow-20261224`|`cea3884da7b9ae6512ee7bb932c106802db790bc`|A：删除、标签、配置、木材适配、四语、任务迁移及可重复静态校验|
|`tfcr-fixes` / `astra/pack-adapt-20261224`|[`ff9075b3878a848c2fbedfe868aab520ebb38ff3`](https://github.com/GranniXXie/tfcr-fixes/commit/ff9075b3878a848c2fbedfe868aab520ebb38ff3)|B：畜力资格、EMI 清理、客户端空闲世界深度拷贝；未合并发布分支|

**取件**：`E:/KimiData/kimi/tasks/2026-12-23/22-45-38-2921d7b7/tfcr-fixes/build/libs/tfcr-fixes-1.7.13.jar`，**49490 B**，SHA-256 `dfb9d2150ec0b66a74fab855cbc0e11423a6b15954a36b39c8c339f489c0a20b`。两端备份并**替换**旧版，不要并装；当前实例还在 `tfcr-fixes-1.7.7.jar`。构建继承 `fcea95e` 及维护者 1.7.8–1.7.12（刮皮模型空指针防护、KubeJS/NeoForge/Architectury/实体数据的 Flashback 回放兼容）；跨版本也要回归这些行为。

- JDK 21.0.12 / Gradle 9.6.0 按预研 §4 代理参数实际 `clean build --console=plain`，编译目标 NeoForge 21.1.152，`BUILD SUCCESSFUL in 8s`，5 项执行、`test NO-SOURCE`。新增 Harness 0.2.0 `compileOnly`，未提交任何 JAR。Python `zipfile` 验 CRC、内部版本、无嵌套 jar、Mixin 清单 26 个对应 class 均在、双端与客户端集合不重叠，`defaultRequire=1`；`javap -p -s` 对照与实例/暂存字节相同的依赖。编译不证明游戏内注入成功。
- `HarnessLivestockMixin`（common，`@Pseudo` 字符串目标、`remap=false`）：`dev.atl4s.harness.DraftAnimals.eligible(Lnet/minecraft/world/entity/Mob;)Z` 静态 RETURN 只否决，不放宽。须是 `TFCAnimalProperties`、`Age.ADULT` 且熟悉度 ≥ `READY_TO_MATE_FAMILIARITY`（0.30，非繁殖状态判定；六种成年上限 0.35，衰减线 0.30）。马驴骡另需 `isTamed()` 和非空 owner；4.2.16 的 TFCHorse/TFCChestedHorse 在熟悉度 >0.15 就算 tame，但认主要走 `tameWithName` 骑乘路径。挂接继续由原 `canHarness` 比对玩家 UUID；**不等于车辆驾驶权限锁**。老年、资格失效会触发原 tick 解绑。EMI 插件去掉旧车木种集、正则和判断，保留 woodencog 半成品与食物展示逻辑。第二仓 `src` 无旧车引用。
- `KubeJSIdleWorldDepthMixin` 只注册 `client`。build.381 `LevelRendererMixin` 负责加载/缩放；`KubeJSClientEventHandler.worldRender` 在 AFTER_SKY 清输入并重置标志，AFTER_ENTITIES 设本帧世界标志，AFTER_LEVEL 经 `renderAfterLevel → updateDepth(Lnet/minecraft/client/Minecraft;)V` 调两次 `HighlightRenderer$ShaderChain.clearDepth(Lnet/minecraft/client/Minecraft;Z)V`，之后世界 `draw` 遇 false 立即返回。只条件包裹 ordinal 0 的世界调用，要求当前链一致、copy=true、GUI 链存在、两标志均 false、方块/实体/槽位均空，且无界面、覆盖层、按键、模式或高亮取消需求。GUI 深度清理及主目标重绑照常；不跳输入清理、活动帧、加载/调整尺寸，不缓存跨帧判断。**不是宣称省掉所有 GL 调用或取得 2.24% 收益**。F132 抽屉距离 10、liubai 和 Voxy 不动。
- **只评估，未改** `ThirstTemperatureCacheMixin`：保留原 10 tick。`tfc_coldsweat` 2.1.3 在共享 `PlayerInfo` 的 HEAD 可取消返回，须实测旧 RETURN 缓存是否命中；Cold Sweat 2.4.5 精确温度后查炉灶，位置缓存 20 tick，miss 仍扫半径 2 的 25 区块。仅延长 TTL 不消除单次尖刺，未改服务端口渴或关闭 HUD。后续单独采样 TFC 客户端 `IngameOverlays.renderThirst` 的 `IPlayerInfo.getThirstContributionFromTemperature()F`，区分静止、跨区块、换维度与开关热源。

## C · 检查点交接矩阵（未开修，不作无冲突结论）

检查点在 B 收尾时到达。已对齐当前安装记录，A 为核查车轮同形配方与实体标签索引了本机 JAR/内嵌及仓库数据，但**未完成 C 的逐配方、配置、产能、语言覆盖或运行时标签审计**。下表均为待核项，**没有 C 提交**；证据起点为本目录 `context/pack-harness-and-new-mods/CODEX-1.1.0-{new-mods,optional-installed}.md` 和环境 JSON，风险线索不等于当前版本复现。未删除其它模组。Drydock 和 Advanced TFC Info 已不在基线，不应装回。

|模组（实际 ID / 关键版本）|状态与下一步|
|---|---|
|`createdieselgenerators` 1.3.16|**P0 先复核** `recipes/electroenergetics.js`、`recipes/ie/biodiesel.js`、`portable_engine_fill.js`、`recipes/fluid_bucket_fixes.js` 及 CDG 配置。查 `c:seeds` 双油、100+100→200 与 IE 8+8+催化→320 的旧记录是否仍成立，保留 IE 主线；#412 热源、#416 扩建另测。再查黑石台阶、时钟、铜线。|
|`dieselcompat` 1.0.0 / `aeronautical_diesel` 1.2.1|P0 对照发电机和供油组件、脚本与 `engine_fuel` / `super_engine_fuel` 的实际键、流体和消耗，不把汽油默认升级为超级燃料。|
|`cdgoillakes` 3.0.0|待核生成条件、`oil_biomes` 与 TFC 海岸/内陆/深海；旧档生成策略请维护者拍板。|
|`westernpump` 0.0.14 / `tfc_scales` 0.1.0|待查黄铜、工业铜板、海带与 F032；天平链条、青铜双板及 100 mB、贫富矿和扩展合金的计算。|
|`tfc_sample_tracker` / `genviewermarker`|待查是否有服务端门槛；建议保留地形定位，自动矿点与手动勘探取舍需拍板。|
|`tfcbutchery` / `untamedwilds` / `citadel`|待查死亡掉落与屠宰叠加、肉皮骨内脏腐败、刷怪、捕食者重叠。|
|`tfcblacksmithsblueprint` / `tfcforgememory`|待核记录和复用门槛、耐久与熟练度，不先假设有额外经验。|
|`firmapost` / `airshiptimetable` / `create_aeronautics_automated_logistics` 0.7.0|邮包能否限书信、有无跨区容量限制需核查和拍板；时刻表对接、权限、排队恢复和服务端耗时待测。|
|`sablefinder` / `freeze_staff` / `owo`|定位范围、他人坐标可见性、冷却、冻结与解冻权限待核，建议先由管理组在隔离服验收。|
|`createodometer` / `ballastmod` / `create_avionics` / `aeronautics_camera` / `create_horns`|待扫材料与语言、配重兼容、航电/摄像机/声音在活动结构上的同步。|
|`cablecars` / `maptablesable` / `heavyanchor` / `simulatedhoses`|待核材料、地图桌渲染、跨区索道、抛锚、软管脱接和余液。|
|`createpowertrain` / `synaxis` / `simurail` / `sable_optimized_entities` / `cso` 0.1.3-tfcr.1 / KotlinForForge|待核前置和传动、对接分离、列车换区与实体追踪对照；保留本地 cso 修正版。|
|`ahandfulofacorns` / `handson_tfc_fishing` / `diegesis` / `tfcscraping`|待核 AFC 季节采集与腐败、水域和鱼种、刮皮工具成本与加工重叠。|

## 隔离环境验收（以下全部未测）

1. 双端冷启动、新档及旧档副本各一次；留版本、完整报错栈与计数。检查缺注册、Mixin/VerifyError、KubeJS startup/client/server 错误数（目标 0）、失效标签与配方，单独记录既有噪音。重载后确认六种、空野生标签、实木成员、八配方、创造页签、EMI/JEI、手册和任务四语；实测树枝可用、燃料捆不可做轴、铁粒不能代杆、轮子换装无复制。
2. 单机及双人：组装带双轴和挂钩的轻车，测未装配、轮胎重叠、未熟/幼年/老年、猛兽拴绳、熟悉度 29%/30%、无主及他人马拒绝、四头成功第五头拒绝。测缰绳、上下车、驾驶争用、超载、翻车扶正、卸载/重连/拆装后的队伍、绳数与装备；Towed 分开测。新旧任务进度、每笔 XP 防重复、水路和 Towed 分支可达性逐一验。
3. 同视角对比 sparkc 和帧时间：空闲、首帧方块/实体高亮、Kubedex、GUI 槽位、开关界面、资源重载、窗口缩放及光影；确认无残影、黑屏、丢高亮。另测刮皮和 Flashback 回放。异常保留日志、回滚成套包。
4. C 先在固定设备称量同批种子、两种油桶、乙醇、硝石、正常/超热蒸馏双出口及每桶做功，堵塞/扩建/断电/重登比对液量；测便携引擎普通和超级模式扣油。再分别测普通、模块化、大型引擎随 Sable 组装、转向、跨区、卸载、重启、拆解，记 MSPT 中位数/P95。崩溃、吞油、重复产出或无耗运行即停，勿直接上官服。
