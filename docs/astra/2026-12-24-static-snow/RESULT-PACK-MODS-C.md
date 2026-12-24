# PACK-MODS-C · F133 · 预算检查点交接

**仅 C1 有实现，C2/C3 未完成。未启动游戏、未同步实例、存档或官服。** 基线 `6815a311c7c04783d7b38c7151c1ba6f3c169146`；只读依据 `context/environment/CURRENT-ENVIRONMENT.json`、本机精确 JAR 和本分支脚本，不用旧 manifest 推断。索引时校验了 262 个顶层和 48 条内嵌记录的 SHA-256，排除 A 已退役的两模组数据。上一批 [A/B 报告](RESULT-PACK-MODS-HARNESS.md) 仍适用，但下列 **1.7.14 取代 1.7.13**，不要并装。未撤销任何其它模组或前序修复。

|仓库 / 分支|功能提交|静态结果|
|---|---|---|
|整合包 `astra/static-snow-20261224`|`293d0d696394c37fb7b687d6dd2093e95e53efda`|C1：配方、燃料、容器、配置、四语与检查脚本|
|`tfcr-fixes` / `astra/mods-c-20261224`|[`c34158404f9236952f8e67b8a0b1f1e66672ed30`](https://github.com/GranniXXie/tfcr-fixes/commit/c34158404f9236952f8e67b8a0b1f1e66672ed30)|以 `ff9075b` 为父提交，1.7.14；只推专用分支，待维护者验收合并|

## C1 · 柴油动力：生产与消耗分开核对

### 物料与产量

下文 CDG = `createdieselgenerators` 1.3.16、EE = `electroenergetics` 1.1.1、IE = `immersiveengineering` 12.4.2-194。`kubejs/server_scripts/recipes/diesel.js` 仅删以下四个已核对 JAR 的 ID，未重新注册同名或平行配方：

|删除的 ID|旧行为|保留的入口|
|---|---|---|
|`createdieselgenerators:compacting/plant_oil`|1 个 `#c:seeds` → 100 mB `createdieselgenerators:plant_oil`|`recipes/electroenergetics.js` 已将 `electroenergetics:compacting/plant_oil` 同 ID 改成同输入 → 100 mB `immersiveengineering:plantoil`；工作盆只留这一种油，IE 独立榨油机不动。|
|`createdieselgenerators:mixing/biodiesel`|100 mB `#c:plantoil` + 100 mB `#c:ethanol` → 200 mB `createdieselgenerators:biodiesel`，无催化剂、无热源条件，产物/输入总体积 = 1|`recipes/ie/biodiesel.js` 已覆盖 `immersiveengineering:refinery/biodiesel`：8 + 8 mB、`#c:dusts/saltpeter` 催化、1600 能量 → **320 mB `immersiveengineering:biodiesel`**，体积比 20。IE JAR 原始为 16 mB / 80 能量。按 200 + 200 mB 整批对比，原搅拌 400，包内炼厂 8000；是炼厂倍率高，搅拌绕设备和催化，不是搅拌多产。保留原包倍率，未改成 1:1。|
|`immersiveengineering:generator_fuel/createdieselgenerators_biodiesel`（来自 `dieselcompat`）|`#forge:createdieselgenerators_biodiesel` 只列 CDG 源，250 tick|`immersiveengineering:generator_fuel/biodiesel` 已收 `#c:biodiesel`，也是 250。保留 `immersiveengineering:generator_fuel/createdieselgenerators_diesel` 独立 `#forge:createdieselgenerators_diesel` → 285；IE 高功率为 275。是发电定价而非产油。|
|`createdieselgenerators:compat/immersiveengineering/copper_wire`|两兼容条件都满足，CDG `wire_cutting` 同一张 `#c:plates/copper` 可命中 1 根 IE 线或 3 根 EE 线|只留 `createdieselgenerators:compat/electroenergetics/copper_wire` → 3 根 EE 线（3 铜粒/根）；两种线均在 `#c:wires/copper`。IE 剪钳 `kubejs:crafting/wire_copper` 与 Create 锯 `create:cutting/compat/immersiveengineering/wire_copper` 仍各 2 根 IE 线。另有数据覆盖 `immersiveengineering:metalpress/wire_copper` 实为每铜锭 6 根 EE 线，非旧注释的 2；未在本批改变其它机器定价。|

- `data/c/tags/item/seeds.json` 在已索引模组中有 **44 个直接成员**，非声称运行时总数。TFC `tfc:seeds/` 下 `cassava, green_bean, lentil, peanut, soybean, barley, oat, rye, maize, wheat, rice, beet, cabbage, carrot, garlic, onion, potato, squash, tomato, red_bell_pepper, yellow_bell_pepper, pumpkin, melon, canola, radish, alfalfa, jute, papyrus, sugarcane`；`beneath:seeds/` 下 `crimson_roots, ghost_pepper, gleamflower, nether_wart, warped_roots`；`farmersdelight:` 下 `cabbage_seeds, rice, tomato_seeds`；`immersiveengineering:seed`；`kaleidoscope_cookery:` 下 `chili_seed, tomato_seed, lettuce_seed, wild_rice, rice, tea_seed`。未见 FirmaLife、包内标签脚本另加根标签。不把子路径自动算作成员；NeoForge 自带标签、数据包顺序和最终可获性仍需导出确认。未见其它脚本重加上述四项。
- `#c:plantoil` 已含 CDG、EE 的 plant_oil、IE plantoil 及 TFC 橄榄油、菜籽油；`#c:ethanol`、`#c:biodiesel` 已各含 CDG 和 IE 源，CDG 另列 flowing。CDG `createdieselgenerators/fuel_type/{plantoil,ethanol,biodiesel,diesel,gasoline}` 读这些 c 标签，不需要新转换、改液体 ID 或把高功率油并入普通油。旧油仍可供引擎，EE `mixing/transformer_oil` 仍收 250 mB `#c:plantoil` + 250 水，普通加热出 125。标签互认**不等于不同流体能混罐**。
- CDG `basin_fermenting/fermentable` 和 `bulk_fermenting/fermentable` 各耗一份 `#createdieselgenerators:fermentable` 和骨粉，400 tick 出 200/400 mB CDG 乙醇；原标签原版糖、苹果、马铃薯、甘蔗及可选 `#c:foods/tomato`、`#c:foods/onion`。未把所有 TFC 作物直接放行。IE 脚本甘蔗发酵 `tfc_ie_addon:fermenter/sugarcane` 200 mB；不同投入、骨粉与设备，先量实际产能，未再翻倍或删除。

### 热源、便携引擎和供油重叠

- **#412 静态证据，不是实机复现。** 未见一条“植物油要求 superheated”的 CDG 搅拌配方；`BasinRecipeMixin` 负责压模检查。`javap -c -p` 见 `BurnerBlock.neighborChanged` 取原始 `getBestNeighborSignal`，`BurnerBlockEntity.tick()` 字节偏移 46–60 实为 `max(clamp(valve,0,1), signal*4)`，同一值用于燃耗和 `(1+开度)×burnerStrength`。`calculateHeatLevel` 的 SEETHING 阈值 1.8；植物油系数 0.5，原信号 1 即 2.5。只改 mixing 或削弱植物油到几乎不可用都不合适。1.7.14 `DieselBurnerSignalMixin` 只改该处唯一 `Math.max(FF)F` 的第二实参：除以 60 并限 [0,1]，即红石 0–15 与阀门同尺度。保留实际消耗、阀门和判热逻辑；不代表解决所有 F022 现象。
- 对满阀仍能触发超热的 CDG `fuel_type/gasoline`、`fuel_type/ethanol`，仅将 `burner_multiplier` 1.1 / 0.9 → 0.8（上限 2.2 / 1.8 → 1.6），避免普通汽油和发酵乙醇绕过超级燃料。柴油 0.6、生物柴油及植物油 0.5 不改；发动机普通、模块化、大型的转速、强度、耗率均不改。不把 CDG 燃烧器与 Create 烈焰人燃烧室混为一谈。
- `aeronautical_diesel` 1.2.1 的 `FuelTankBlockEntity.feed` 每次扣 1000 mB，按 `FuelBucketLookup` 的 `#aeronautical_diesel:fuels` 和对应桶的 `SimItemService.getBurnTime` 定价。外置油箱原配置 16000 mB、空闲间隔 20、无线范围 64、倍率 1、无单油倍率。不会产油。但 `NeoForgeSimItemService.getSuperheatedBurnTime` 另查 **Create 物品** data map：原 AD 给 CDG 柴油桶 3200、生物柴油桶 2800、汽油桶 2400 的超级标记，外罐会据此置超级模式。新增 `create/data_maps/item/superheated_blaze_burner_fuels.json` 只 `remove` 这三项，`replace:false`，不清烈焰蛋糕。保留 `neoforge` 普通桶值 20000 / 18000 / 16000；AD 其余乙醇 12000、原油与植物油 8000 的低档入口未拓宽。未给 AD 凭空注册 IE 油桶热值。
- `portable_engine_liquid_fuel` 2.0.0（PELF）`PortableEngineLiquidFuelMod` 两表路径为 `data/portable_engine_liquid_fuel/data_maps/fluid/{engine_fuel,super_engine_fuel}.json`，字段 `burn_time`，**先查超级表**。保留原 `#minecraft:lava` 20000、IE 普通生物柴油 40000；高功率 IE 在普通表的 80000 不是额外时长，实际优先超级表 40000。只给普通表加上述三种 CDG 源液，数值对应外罐。无汽油超级项。`createliquidfuel` 3.0.0-1.21.1 管烈焰人而不是便携引擎；由 `LiquidFuels.get` 优先的 `data_maps/fluid/liquid_fuel` 接管旧 `compat/` 三项，保存 IE 生物柴油 24 普通、杂酚油 12 普通、高功率 36 超热，每 tick 各 1 的字段。旧 `immersiveengineering/blaze_burner_fuel/biodiesol.json` 不是这版读的路径，未拿它当实际超级标记。
- **一次转移、一个消费者**。旧 JS 有一份静态表、右键点火及每 20 tick 坐标轮询，按原物品 ID 重建空桶，和 PELF `crbTick` 竞争；Simulated 1.3.3 的确有 `burnTime` 和 `superHeated` 字段，旧注释提到的反射失败不能视作本版已复现。新 `portable_engine_fill.js` 只对 `simulated:*_portable_engine` 及单个 TFC 木/蓝钢/红钢桶工作：在副本上用能力排 1000、查 `tank.isFluidValid`（PELF 实际表）、模拟并整桶写入，成功才用 `getContainer()` 换手，创造模式保留原桶。没有 JS 扣罐、加时或轮询；旧 `peFuelWatch` 持久键不再读取，无需改档。非 TFC 桶、其它储物容器不由脚本重建。`tags/fluid.js` 给木桶、红蓝钢桶及大桶增加六种 CDG 源（原油、柴油、汽油、植物油、乙醇、生物柴油），蓝钢另补两种 IE 生物柴油。未扩大火箭/饮用标签。
- **硬编码原因**：AD `EngineCutoff.update` 在引擎 tick HEAD 暂存剩余时间并清零，PELF 的 TAIL 只看活跃计数，可能把停机当缺油。`PortableEngineFuelMixin` 在 Simulated 原本扣时/固体处理后、PELF 默认 order 1000 的 TAIL 前以 order 900 结算内罐。未满一桶不动；运行中、断油或已有暂存量时保留满桶并拦截后续尾回调；合法燃料模拟、实扣一桶才以公开 setter 写入一次，不累加，不跨 `51840000` 无限阈值。正常结算后 1000 mB 内罐已空。AD 邻罐本身查当前燃时、停机与暂存。**注入顺序、其它 TAIL 回调、相邻罐同 tick 竞争、旧存量和运行时守恒必测**，不能由编译保证。

### 首台设备和副产物

`diesel.js` 的输入替换不新建配方 ID，下表括号内为同一命名空间下的路径展开：

|范围|原值 → 适配|
|---|---|
|`createdieselgenerators:crafting/{diesel_engine,large_diesel_engine}`|`minecraft:polished_blackstone_slab` → `tfc:rock/smooth/basalt_slab`（TFC 有凿制和工作台配方）。|
|`createdieselgenerators:crafting/{pumpjack_head,kelp_handle}`、`createdieselgenerators:mechanical_crafting/chemical_sprayer`|`minecraft:dried_kelp` → `afc:rubber_bar`，沿用本包密封件标准。|
|`createdieselgenerators:crafting/{oil_scanner,engine_turbocharger,distillation_controller,engine_silencer,wire_cutters,canister,oil_barrel}` 及 `createdieselgenerators:mechanical_crafting/pumpjack_crank`|限定形状合成及这一个机械合成，`#c:plates/iron` → `#kubejs:tfcr/industrial_plates/iron`，不全局改材料加工。|
|`aeronautical_diesel:{engine_cutoff_lever,fuel_alarm,fuel_tank,fuel_tank_fill_port,wireless_cutoff_receiver,wireless_cutoff_transmitter}`|`create:iron_sheet` → 同一工业铁板标签（Create、IE，不含双锭锻造薄板）。|

`minecraft:clock` 已被 TFC 同 ID 接管（黄铜机件、金薄板、红石粉），扫描器、蒸馏控制器和盆盖不必换。`minecraft:flint_and_steel` 有钢杆+燧石；普通机另要黄铜块（`#c:storage_blocks/brass` 含 TFC 包板块）、Create 储液罐和两个活塞。`crafting/engine_piston` 用安山合金+传动杆+锌粒一次出二，`kubejs:crafting/zinc_nugget_from_tfc_zinc` 供粒，不依赖另一个查旧 `neoforge:rods/iron` 条件的变体。井口链条可走 `tfc:anvil/chain`；`PumpjackHoleBlockEntity` 直接认 Create 管，`pumpjack_pipe` 仅可选扩展，`oil_deposit` 默认基岩。木桶原版物品有 `kubejs:barrel`，Create 储液罐与 CDG 油桶还须验 NeoForge 最终 `#c:barrels/wooden`。未发现需原油先启动的必需配方；不声称全部标签已运行时解析。`fluid_bucket_fixes.js` 已删 `createdieselgenerators:compression_molding/bucket`，不重复删。

`createdieselgenerators:distillation/crude_oil` / `createdieselgenerators:distillation/superheated_crude_oil` 保持 100 mB `#c:crude_oil` → `createdieselgenerators:diesel` 和 `createdieselgenerators:gasoline` 各 50 / 75 mB，60 / 40 tick。两个独立出口（`#c:diesel`、`#c:gasoline`），不是一罐任意燃油。未以配方推断堵塞回滚或 #416 扩建不丢油。

## 逐模组交接矩阵

编号沿用安装稿；实际版本以环境 JSON 为准。检查点到达后未开启新调查。**未做** = 仅确认清单/索引，不是“静态无冲突”；不据此删除或放行。

|编号|modId|本次状态 / 下一步|
|---|---|---|
|首批|`createdieselgenerators`|C1 已适配；C2 富油群系未做，默认 16 个原版群系仍在，先核储量代码与 TFC 实际群系，旧新区块分测。|
|16|`aeronautical_diesel`|C1 已适配 1.2.1；验外罐、停机与超级状态。|
|17|`dieselcompat`|C1 去重复；测 IE 发电定价。|
|配套|`portable_engine_liquid_fuel`|C1 已适配；验管道、内罐、开关。|
|配套|`createliquidfuel`|C1 已迁移；验普通和超级烈焰人。|
|14|`westernpump`|C2 未做；核黄铜锭、海带、F032 双工业铜板。|
|首批|`tfc_scales`|C2 未做；核链条和双板、100 mB、矿品位、扩展合金后补四语说明。|
|18|`cdgoillakes`|C2 未做；先核生成高度、群系、密度，旧档策略待拍板。|
|33|`tfc_sample_tracker`|C2 未做；核是否仅客户端、自动标点成本，保留或移出待拍板。|
|39|`sablefinder`|C2 未做；未验证普通玩家坐标可见性，建议先限隔离服。|
|依赖|`owo`|C2 未做；随定位界面验客户端与权限。|
|38|`freeze_staff`|C2 未做；未验证所有权和解冻，建议先管理测试。|
|25|`tfcbutchery`|C2 未做；核尸体与死亡掉落总量、腐败。|
|依赖|`untamedwilds`|C2 未做；核刷怪与 TFC 捕食者密度。|
|依赖|`citadel`|C2 未做；随野生动物验加载与实体。|
|21|`ahandfulofacorns`|C2 未做；核 TFC/AFC 树叶、季节与腐败。|
|24|`tfcscraping`|C2 未做；核刮皮范围、损耗、材料。|
|23|`handson_tfc_fishing`|C2 未做；核水域、鱼种及季节。|
|依赖|`diegesis`|C2 未做；随钓鱼验依赖与操作。|
|19|`tfcblacksmithsblueprint`|C2 未做；核复用、杵锤、造价和锻造奖励。|
|20|`tfcforgememory`|C2 未做；核记录门槛、熟练度与手打规则。|
|22|`firmapost`|未做；邮包限制、跨区物流与 F121 公开守恒验收待核，是否只留书信待拍板。|
|01|`createodometer`|C3 未做；核仪表配方及语言。|
|02|`ballastmod`|C3 未做；核配重配方、兼容范围、语言。|
|03|`create_avionics`|C3 未做；核航电部件和移动同步。|
|05|`airshiptimetable`|C3 未做；核显示、排队恢复、可见信息。|
|配套|`create_aeronautics_automated_logistics`|未做；配合时刻表验 0.7.0。|
|06|`aeronautics_camera`|C3 未做；核镜头和控制方块。|
|07|`create_horns`|C3 未做；核喇叭配方及声音同步。|
|08|`cablecars`|C3 未做；核索道材料、跨区块。|
|09|`maptablesable`|C3 未做；核地图输入、舰桥渲染。|
|10|`heavyanchor`|C3 未做；核重锚金属、语言与抛锚。|
|12|`createpowertrain`|C3 未做；核传动件与对接分离。|
|依赖|`synaxis`|C3 未做；保留传动依赖，勿随干船坞删除。|
|15|`simulatedhoses`|C3 未做；核接头、断开与余液。|
|首批|`simurail`|C3 未做；核部件、物理列车跨区。|
|29|`genviewermarker`|C3 未做；核位置提示与地图功能重叠。|
|40|`sable_optimized_entities`|未做；实体追踪须性能对照。|
|41|`cso`|未做；保留 0.1.3-tfcr.1 本地构建，待测对接。|
|依赖|`kotlinforforge`|未做；加载器随 cso 验。|
|13|`sable-drydock`（安装稿项目名）|已不在环境，不装回。|
|原首测|Advanced TFC Info（安装稿项目名）|已移出，不装回。|

C3 尚须批量对照 OEI 15 条、`remove.js`、全局输入替换、配方重名、空标签和 JEI/EMI 隐藏；未挑选或补译小模组。F032 当前标签 `kubejs:tfcr/industrial_plates/{iron,copper}` 只含 Create 和 IE，不能用含 TFC 薄板的宽铁板标签代替。所有待拍板项保持原 JAR。

## Kimi 同步清单（仅 C1 增量）

关服、关客户端、备份并保留完整回滚副本。以 `293d0d6` 快照与以下构建成套同步，先隔离服与旧档副本；若实例未落 A/B，先按上批报告处理旧车删除、Animal Harness、任务和相关数据。不要用旧实例覆盖分支，也不要直接复制整个 mods。官服旧协议差异另验。

1. 双端替换旧 `tfcr-fixes`，只装 `E:/KimiData/kimi/tasks/2026-12-23/22-45-38-2921d7b7/tfcr-fixes/build/libs/tfcr-fixes-1.7.14.jar`，52693 B，SHA-256 `fcda0adb9ea532e0b11a31fd3e3acb6aad707924e2a551752ff7fc51d209fc25`。含 B 的 Harness 与空闲世界深度改动，亦含实例 1.7.7 之后的维护者修复。另仓变更：`README.md`、`gradle.properties`、`build.gradle`（PELF 和 AD 两个本机版本仅 compileOnly）、`src/main/resources/tfcr_fixes.mixins.json`、`src/main/java/com/tfcr/tfcrfixes/mixin/{DieselBurnerSignalMixin,PortableEngineFuelMixin}.java`。不把构建依赖或缓存放入包。
2. 服务端/单机同步（配套客户端发行快照同样带上脚本、数据和任务）：
   - `config/createdieselgenerators-server.toml`：在 `["Server Configs"]` 补 `"Max Oil Barrel Length (per width)" = 4`；已有值与只读实例对齐。检查 `defaultconfigs/` 和各 `<世界>/serverconfig/` 如有同名覆盖，按键合并；无新增强制世界键。其余含宽 3、塔高 3、易燃爆炸开、桶直灌 CDG 引擎关、三类引擎开、普通/富油倍率 1.3/2.0、阈值 4000000/10000000 不变。common 和 AD 配置未改。
   - `config/ftbquests/quests/lang/{zh_cn,en_us,ru_ru,es_es}.snbt`：只改 `3DD999F93EBE72F0`、`0A4C81319EA728EC` 文案，不改任务检测、奖励或 ID。纠正最强、永亮、普通油超级加热及红色引擎时长翻倍等说法。
   - `kubejs/server_scripts/{recipes/diesel.js,portable_engine_fill.js,tags/fluid.js}`。
   - `kubejs/data/portable_engine_liquid_fuel/data_maps/fluid/engine_fuel.json`（保留原 `super_engine_fuel.json`）。
   - `kubejs/data/create/data_maps/item/superheated_blaze_burner_fuels.json`。
   - `kubejs/data/createdieselgenerators/createdieselgenerators/fuel_type/{ethanol,gasoline}.json`（双层命名空间有意）。
   - `kubejs/data/createliquidfuel/data_maps/fluid/liquid_fuel.json`；**同步删除** `kubejs/data/createliquidfuel/compat/{biodiesel,creosote,high_power_biodiesel}.json` 三份弃用格式，不能只做覆盖。
3. 客户端 `config/createdieselgenerators-client.toml` 清过期 `"Diesel Engine JEI Config"`，同步 `kubejs/assets/kubejs/lang/{zh_cn,en_us,ru_ru,es_es}.json` 两个加油消息。无需上传 docs 或工具到游戏。

## 验证和最小实机门槛

静态：按预研 §4 使用 JDK 21.0.12、Gradle 9.6.0 `clean build` 成功（5 项，`test NO-SOURCE`，有 deprecated API 提示）；构建目标 NeoForge 21.1.152，实机为 21.1.268。校验产物版本、CRC、28 个 Mixin 对应 class、无嵌套 JAR、目标方法与注入声明。以 16 红石档 × 101 阀位 × 3 系数检查 4848 组上界，Node 模拟单桶副本/手持量与油箱 192 组守恒，非游戏测试。增改 JSON UTF-8 无 BOM、TOML、JS 单文件语法、`git diff --check` 通过。可复查：

```bash
D=docs/astra/2026-12-24-static-snow
python -X utf8 "$D/tools/check-pack-mods-c.py"  # 可追加环境快照对应 mods 目录
python -X utf8 "$D/tools/check-pack-harness.py" ../staging-mods/create-animal-harness-0.2.0.jar
```

Harness 检查未放宽：45 SNBT、755 任务、763 依赖、1943 个在用四语键。**以下全部 not_tested**：

1. 单机、隔离专服双客户端冷启动及重载：检查实际 Mixin 应用、KubeJS 三端零新增错误、失效标签、data map 和配方加载、四语、EMI/JEI。导出 `#c:seeds`、三油标签、工业板和木桶；TFC 材料做扫描器、抽油机到基岩、塔和首台机；同一铜板 CDG 剪线只得 EE 3，工业两板可互换，双锭薄板不误吃，压模铁桶不可做。
2. 同种子压实只得 100 IE 植物油，旧油可消耗；普通搅拌不可得生物柴油。炼厂测 8+8+催化、无催化负例、两种乙醇，量得 320 及能耗。核普通/超热蒸馏各 50+50 / 75+75，任一出口满、断电、恢复、扩建、重登均核总量（#416）。
3. 分别测 CDG 燃烧器阀门和红石 0/1/15、断油、工作盆与锅炉；植物油、汽油、乙醇不应越阈，另测高功率 IE 在液燃烈焰人和原烈焰蛋糕仍可超热。记录 F022 独立现象。
4. 满木桶、红蓝钢桶和带名称桶、残桶、满罐、错油、双手、管道与 AD 同侧竞争，分别测染色引擎。成功只损 1000 mB、返原空桶，失败不动。普通柴油 20000、汽油 16000、旧 CDG 生物柴油 18000、IE 生物柴油 40000；仅高功率 IE 在液体超级表 40000。检查一个周期只扣一次，断油暂停不吞储备，恢复不叠时，无油最终停转。核卸载、重启、装配、拆解与客户端读数。
5. 普通、模块化、大型 CDG 各测 Sable 移动结构转向、跨区、卸载、拆解和 MSPT；#362/#379 未实测，不能以本次修复放行。崩溃、失物、复制、无耗动力或注入顺序不符即停，保留日志、回滚整套。C2、C3 仍须独立续批。
