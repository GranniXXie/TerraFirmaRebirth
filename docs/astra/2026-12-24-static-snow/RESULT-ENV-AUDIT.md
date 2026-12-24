# tfcr211 精确环境兼容复审

范围：`astra/static-snow-20261224`，`a1838c80b45fad5f50b11242a789bdf22a6ed162` → `b78827c3fdb67a8d78b7ca96f0b7f65a00611b2d` 的 18 个 KubeJS 脚本／数据文件，另复核 FB-01 的 Carry On 现存配置。依据[说明](context/environment/CURRENT-ENVIRONMENT.md)和[本机 JAR 元数据](context/environment/CURRENT-ENVIRONMENT.json)：MC **1.21.1**、NeoForge **21.1.268**、FML **4.0.45**、NeoForm **20240808.144430**。不是旧 manifest，也没有更新实例、官服或 `main`。

**已修正 F005／F006 的 Create 自动合成旁路**：[e0d12b8](https://github.com/GranniXXie/TerraFirmaRebirth/commit/e0d12b8ebac28be4835b0d9161fed2f4d542c11b) 只改 [fluid_bucket_fixes.js](../../../kubejs/server_scripts/recipes/fluid_bucket_fixes.js)。原来的手工配方本身能工作，问题在另一条余物路径。**把手全解禁保持不变**。此次没有把其它试验改成新设计。

## 证据与验证边界

- 解析完整快照（262 个顶层、48 条内嵌记录、4 个本地修正版）。本次实际取到并逐一比对完整 SHA-256 的样本为 **74 个顶层 JAR + 3 个内嵌 JAR**，不是整包扫描。下列短哈希仅作定位。NeoForge 使用[官方 21.1.268 的 sources、universal、userdev 补丁与 installer](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.268/)，另查 [MC 1.21.1 官方服务器与映射清单](https://piston-meta.mojang.com/v1/packages/467f556e32880aa59b8eb2d209e83d96202cf94a/1.21.1.json)。
- **静态**：读取发行包数据、schema、类和补丁，检查脚本过滤、ID 和标签。这里的“当前版本兼容”只表示所述路径与已核版本相符；样本标签展开不是 262 JAR 最终注册表。
- **隔离 JVM 验证**：临时目录中用 NeoForge `forgejunitdev` 启动最小注册表，加载快照同哈希的 TFC、Patchouli 93、Rhino build.91、KubeJS、IE、森罗酒馆及 TFCR 移植版，第二组另加 OEI 和 OELib 0.3.2。手动绑定必要标签，用 `Recipe.CODEC` + `RegistryOps` 读实际 JSON，以 `CraftingInput` 调 `matches`、`assemble`、`getRemainingItems`。没有启动世界，没有执行整包脚本事件、Create 机器或 JEI。此环境有独立服务端侧 `Button` 类加载报错、IE 联网下载受阻；断言仍完成并正常退出。不能据此宣称重启零报错或生存验收通过。
- **整包加载、实机、联机均未验证**。台账只给本轮复核的 15 项追加证据／下一步，F005、F006 追加实现 SHA，保留 159 个唯一 ID 和已有运行状态。未关闭其余反馈。

| 取证版本 | 来源与核对点 |
| --- | --- |
| [KubeJS 2101.7.2-build.381](https://www.curseforge.com/minecraft/mc-mods/kubejs/files/9396059) `e4539156a6e9`、[KubeJS Create 2101.3.1-build.18](https://edge.forgecdn.net/files/7213/667/kubejs-create-neoforge-2101.3.1-build.18.jar) `60fab77c339e` | **同名不同包**：Modrinth 与 Maven 的 KubeJS、KubeJS Create 样本未匹配本机哈希，改用 CurseForge 文件 9396059、7213667。结论来自匹配的版本，不靠开发分支推断。 |
| [TFC 4.2.16](https://api.modrinth.com/v2/version/zM6ZmilV) `6ba2f29803a2`、[FirmaLife 3.0.16](https://api.modrinth.com/v2/version/399OE1al) `1c632109b408`、[KubeJS TFC 2.1.0](https://api.modrinth.com/v2/version/rsBv9bL5) `6836ebcf827d` | `data/tfc/kubejs/recipe_schema/`、TFC 组件、热数据、容器、吹制与现有配方。 |
| [Create 6.0.10](https://api.modrinth.com/v2/version/UjX6dr61) `ef87fe5709f1`、[IE 12.4.2-194](https://api.modrinth.com/v2/version/uNRARSH2) `45942985a4a4`、[OEI 1.0.10](https://www.curseforge.com/minecraft/mc-mods/one-enough-item/files/9405255) `e0597fa6a84a` | 自动匹配和返还、`no_container_item`、酸桶能力、`ItemStackMixin`。 |
| [森罗酒馆 1.2.0](https://api.modrinth.com/v2/version/W9ILsQt7) `03f35e1e6149`、[TFCR 移植 1.0.0](https://github.com/GranniXXie/kaleidoscopetfctavern-TFCR/releases/tag/1.0.0-TFCR) `9c7d498a306e` | 1.21.1 的 `kaleidoscope_tavern` 与 `kaleidoscopetfctavern` 是两个命名空间；核对移植版覆盖和 mixin。 |

## 全把手 — 当前版本兼容

[Create Aeronautics bundled 1.3.3](https://api.modrinth.com/v2/version/demX2roU) `f430c52eedc1` 内实际解出并比对 `aeronautics`、`simulated`、`offroad` 1.3.3。配方在 **Simulated** `6a7d67e29029` 的 `data/simulated/recipe/`：铁把手为铁粒在上、安山合金在下；铁把手 + 铜粒或对应染料得到铜或 16 色；`handle_undye` 用 `#simulated:handle_variants` 的 17 项返铁把手。换色走去色再染，不另造直换配方。共 **18 个物品、19 条原配方**。NeoForge 的 `#c:nuggets/iron` 有原版铁粒，铜粒由 Create 和 IE 提供。

复查 [aerospace.js](../../../kubejs/server_scripts/recipes/aerospace.js)、[jei_cleanup.js](../../../kubejs/server_scripts/recipes/jei_cleanup.js)、其它脚本、OEI 和 [tfcr-fixes 1.7.7](https://github.com/GranniXXie/tfcr-fixes/releases/tag/1.7.7)：不再按 ID 删除 `handle_undye`，无把手输出删除或查看器隐藏规则。弹簧替换、冲压机限制都不是把手规则。客户端 `hide.js` 的 Create 阀柄行在注释内。以[全解禁决定](RESULT-HANDLE-ALL.md)取代 FB-01 旧验收口径；JEI／EMI 实际显示及联机行为仍要进服看。

## F005

**已修正**（Create 旁路；手工包装兼容）。`immersiveengineering:crafting/redstone_acid` 仍精确移除，只有 `kubejs:crafting/redstone_acid_manual_only`。IE `NoContainerSerializer` 读区分大小写的 `baseRecipe`；`INoContainersRecipe` 把匹配和产物委托内层无序配方，返回全空余物。NeoForge `DataComponentIngredient` 严格比较物品和完整组件，4.2.16 `FluidComponent` 用 `FluidStack.OPTIONAL_CODEC` 及 `FluidStack.matches`，比较液体、量和组件。不是“至少一桶”的 `tfc:fluid_content`。

| 路径 | 结果与证据 |
| --- | --- |
| 制酸 | Node 收集脚本 JSON 后在上述 JVM 解码：4 红石 + 一个标准 `tfc:wooden_bucket`（`tfc:fluid={id:minecraft:water,amount:1000}`）匹配，产专用酸桶、无余桶。空、999 mB、盐水、改名不匹配。不是用游戏内取水实测。 |
| 蓄电池 | IE `crafting/capacitor_lv`、`_mv`、`_hv` 均是原版有序类型，单个 `r` 为 `immersiveengineering:fluid_stack`，`#c:redstone_acid` 1000 mB。IE `registerBucketCapabilities` 明确为该桶注册 `FluidBucketWrapper`。逐个解码三条 JSON，测试酸桶位与余物（非整机完成）：无 OEI 各返 **1 `minecraft:bucket`**；手动将[仓库规则](../../../kubejs/data/oei/replacements/tfc_unification.json)用 `Replacements.CODEC` 读入 `ItemReplacementCache` 后，各返 **1 `tfc:wooden_bucket`**。这是 `IEFluids.makeBucket` 声明原版余物 → NeoForge 新建栈 → OEI 构造尾部替换，不是蓄电池配方硬编码返木桶。规则自动发现与重载、其它盛酸容器仍待测。 |

### 两条容器配方为什么必须排除 Create 自动回退

[RecipeGridHandler](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/main/java/com/simibubi/create/content/kinetics/crafter/RecipeGridHandler.java) 取普通配方并调用 `assemble`，随后 [MechanicalCrafterBlockEntity](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/main/java/com/simibubi/create/content/kinetics/crafter/MechanicalCrafterBlockEntity.java) 逐格调用**物品** `hasCraftingRemainingItem/getCraftingRemainingItem`，不取配方余物。装水木桶会返空桶，TFC 大桶即使空着也返默认大桶。故单靠 IE 包装或 KJS 动作不能保证机器净耗。

[AllRecipeTypes](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/main/java/com/simibubi/create/AllRecipeTypes.java) 的 `shouldIgnoreInAutomation` 还检查路径后缀 `_manual_only`。只给制酸和森罗酒桶加这个后缀，不全禁 IE／KJS 序列化器。**代价**：Create 机械合成器不再执行这两条，工作盆也不再自动匹配这条无序制酸；不是关闭所有自动化，亦不能保证其它模组自动合成器遵守 Create 约定。未改蓄电池、显式机器配方和其它桶余物。

## F006

**已修正**（同上；不需要改手工 schema）。[同 ID 文件](../../../kubejs/data/kaleidoscopetfctavern/recipe/crafting/kaleidoscope_tavernbarrel.json)与移植 JAR 的 `data/kaleidoscopetfctavern/recipe/crafting/kaleidoscope_tavernbarrel.json` 对位。移植版另用 `{}` 屏蔽森罗原始 `kaleidoscope_tavern:barrel` 九桶路线，不是本次四桶 ID。

1. build.381 的 `ServerScriptManager.createPackResources` 插入 `KubeFileResourcePack`；正常包序按同资源路径取高优先级文件，不会同时登记两个同 ID。`RecipeManagerMixin` 在配方事件前绑定缓存标签；`RecipesKubeEvent` 按 ID 收集原配方，`forEachRecipe` 对该项调用 `KubeRecipe.id`，`applyChanges` 按 `getOrCreateId` 写回。此次保留数据文件名，只把**最终注册 ID**改为 `kaleidoscopetfctavern:crafting/kaleidoscope_tavernbarrel_manual_only`。没有再加副本、删除该酒桶或用另一配方覆盖。检查了通用、TFC、Create、IE 和森罗脚本。若外部包抢占同路径，单改 ID 并不能修复其配方体，须以最终 `type` 和动作验收。
2. `kubejs:shaped` 的编辑 schema 继承 `minecraft:shaped`；**运行时** `ShapedKubeJSRecipe.SerializerKJS` 还读 `kubejs:ingredient_actions`，不能因它没列在编辑键中而判无效。NeoForge `HolderSetCodec` 在注册表上下文接受 `items: "#tfc:barrels"`；`components:{}` 是对各自默认栈施加空补丁，不是要求物品没有默认组件。严格比较会拒绝附加的 `tfc:barrel` 内容。样本物品标签为 TFC 20、[AFC 文件 2.1.4](https://www.curseforge.com/minecraft/mc-mods/arborfirmacraft/files/10096053) 14、[Beneath 2.0.5](https://api.modrinth.com/v2/version/oZpTimLy) 2；与同名**方块**标签无关。
3. **隔离对照结果**：手动绑定 TFC 自带 20 桶、橡木木料和原木样本标签，读取 20 条 `tfc:crafting/wood/barrel/*` 的产物栈。按 `aba / b b / cbc` 逐种放四只新桶，再用四个不同木种混放：均匹配并得 1 酒桶。原移植配方返 4，大桶位经 `SlotFilter.item` 命中 `ConsumeAction` 在物品余物前返回 `EMPTY`，新配方返 0。MC `ResultSlot.onTake` 每个非空格扣 1，因此**工作台每次净耗 4 桶、2 木料、2 原木**。逐格改名失败，另验带液和封存物品组件失败。未实点工作台、Shift、AFC／Beneath 或查看器填充。

## F016

**当前版本兼容**。[四个同 ID 文件](../../../kubejs/data/kaleidoscopetfctavern/recipe/glassworking) 与 4.2.16 `GlassworkingRecipe`、KubeJS TFC `glassworking.json` 一致：`tfc:glassworking`、`operations`、`batch`、`result`，`blow/pinch/blow/saw` 均已注册。橄榄石、火山岩、硅、赤铁矿四种 batch 各得 1 森罗空瓶。旧吹吹夹锯保留 FirmaLife 三种酒瓶和硅玻璃 6 酒杯。TFC 60 + FirmaLife 5 + [TFC-IE 2.2.0](https://api.modrinth.com/v2/version/HvvVI1ak) 4 + 移植版 4，展开 159 条原料／步骤记录，重复组 **4 → 0**，无提前结算的前缀冲突。无新增注液或组装；样本未见争用空瓶或纸浆中间件的旧输入。

## F017

**当前版本兼容**。`create:sequenced_assembly/pulp` 一条，`#kubejs:latex_logs` 14 项有模型，压印后 `kubejs:unfinished_pulp` 注液一次。KubeJS Create `sequence` 用 `nested_recipe`，`CreateCodecs.FLAT_SIZED_FLUID_INGREDIENT_WITH_TYPE` 接受 `neoforge:tag`、`tag:tfc:any_fresh_water`、`amount:200`。标签含水、流动水、`tfc:river_water`，不含海水／温泉。`FillingBySpout` 先按组装 ID、步骤和输入液匹配，再显式注液、最后能力。移除 `create:mixing/cardboard_pulp` 不影响本序列。测泵内 ID、199／200 mB、连续两轮及负例。

## F019

**当前版本兼容**（入口）。`tavern_berry.js` 的 11 项 `#kubejs:tavern_berries` 有物品模型；`kubejs:pressing_tub/tfc_berries_juice` 和 `kubejs:barrel/sweet_berry_wine_from_tfc_berries` 未见重复 ID。旧配方用原版甜浆果，同汁其它原料为糖或红石，不抢这 11 项。`ModFluids` 注册的源 `kaleidoscope_tavern:sweet_berries_juice` 只追加到 `tfc:usable_in_wooden_bucket`、`tfc:usable_in_barrel`，不混入葡萄汁。FirmaLife 扩展不能代替这两项。TFC `fluid_content` 内 `fluid` 是扁平流体或标签加数量，按能力判断至少该量；`#tfc:fluid_item_ingredient_empty_containers` 用于展示，不是盛装白名单。

果盆默认每份 125 mB，移植 `PressingTubBlockEntityMixin` 满 1000 才向手持能力转液；`CapabilitiesRegistry` 注册果盆方块流体能力。TFC `FluidContainerHandler`、`BarrelInventory` 分查白名单。森罗桶另走 `FluidUtils.emptyItem`：开盖点盖子先注满 4000 mB，再加浆果、合盖，空瓶是取酒 carrier。管道、注液及整链待测。

### F059

**当前版本兼容**（显式注液）。水、熔岩拦截、[电力学 1.1.1](https://github.com/GranniXXie/electroenergetics-TFCR/releases/tag/1.1.1-TFCR) 两油四 ID 各一次，严格空木桶 `items` 不等于流体谓词 `fluids`。已有液体不能命中四条固定结果；果汁不另设配方，走能力。测同液补装、错液拒绝和三条油料合成余桶。

### F062

**仍需本机文件／实机**。手取河水可转原版水，木桶注液 `#minecraft:water` 不同于纸浆标签；熔岩拦截仍耗液返空。分桶种测静水／河水／海水，不开放铁桶。

## F020

**当前版本兼容**。IE `immersiveengineering:dust_hop_graphite` 热容 0.7 对照 TFC `powder/flux`，1540°C 出 HOP 锭。

## F045

**当前版本兼容**。[高炉 TFCR 2.0.0](https://github.com/GranniXXie/tfcbetterbf-TFCR/releases/tag/1.21.1-2.0.0-TFCR) 有 `tfcbetterbf:insulation`，热容 17.142857 对照 `wrought_iron/parts_600`。移除 `tfcbetterbf:heating/metal/insulation`，保留 `tfc:heating/insulation`，1535°C → 600 mB 铸铁。

两项均按 `HeatCapability.MANAGER` + `DataManager` 读 `data/<域>/tfc/item_heat/*.json`。[HeatDefinition](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/component/heat/HeatDefinition.java) 要 `ingredient`、浮点 `heat_capacity`，是升降温参数，不是 °C、mB 或组件的 `capacity`。2.1.0 `heating.json` 有 `resultItem/resultFluid`。样本 611 个热数据路径直接或普通标签各命中一条，待测新旧栈、炉槽和实温。

## F021

**仍需本机文件／实机**。`create:automation_ignore` 追加的是整个 `tfc:advanced_shapeless_crafting` 序列化器，不只凿子。`BasinRecipe` 用 0×0 `DummyCraftingContainer` 取余物，MC `CraftingInput.ofPositioned` 返回空；机械合成器另取物品余物，均无法等价执行主工具损耗。柴油动力 1.3.16 的盆 mixin 只检查压模。样本 598 个声明中 519 损耗、78 结果修饰、1 其它余物（未扣条件与移除）。非工具旧自动线也可能停机；盲目放开或批量改手册引用 ID 都有风险，未扩大或重写。该标签不改工作台、显式搅拌、部署或序列组装。机械手 `BeltDeployerCallbacks` 对耐久物走 `hurtAndBreak(1)`，不加无损 keep。分测铜／铁凿碎石、小刀骨针和菠萝、末耐久、旧自动线和纸浆。

## F123

**当前版本兼容**。[Sable 2.0.7](https://api.modrinth.com/v2/version/vmXpTRHT) `DimensionPhysicsData` 读 `dimension_physics`，`pressure_function` 的 altitude/value/slope 为 double，允许 0。与试验文件一致，≤500 不变，500 到 20000 每 0.1 格 195001 点单调不增、非负；500/1000/1500/1800 为 0.94/0.6070824/0.1206827/0，之后保持零。优先级 2000 整条胜过[宇航学 26.12.310](https://www.curseforge.com/minecraft/mc-mods/create-cosmonautics/files/10195088) 的 1100，不继承低优先级阻力 0.01，基线已如此。不是硬限高，测惯性与换维。

## F032

**当前版本兼容**。`#kubejs:tfcr/industrial_plates/iron` 和 copper 各限对应 `create:*_sheet`、`immersiveengineering:plate_*`。仅 `create:crafting/kinetics/elevator_pulley` 铁 1、`create:crafting/kinetics/hose_pulley` 铜 1 同 ID 替换上游，各出 1；`kubejs:chest` 铁 2 出 7、`kubejs:barrel` 铁 2 出 6 为包内 ID。build.381 先写原再写新增，无第二份脚本注册。混用与群峦薄板拒收待测，黄铜另案。

## F003

**当前版本兼容**。[Carry On 2.2.8](https://api.modrinth.com/v2/version/2Zp8DMwR) 的 `config/carryon-common.toml` 禁搬表 313 项、306 唯一，含织布机。

## F004

**当前版本兼容**（配置层）。正确森罗命名空间与主副件规则保留，另核标签与实际方块。

## F130

**仍需本机文件／实机**。记录实际桶 ID、空满与酿造中逐面搬运、重登液量。

移除项：**当前版本兼容**（18 文件范围）。无五个移除项引用；基线 `kubejs/server_scripts/recipes/misc.js`、`kubejs/assets/simulatedcoasters/lang/zh_cn.json` 和 `config/ftbquests/quests/chapters/770B76471F7F0E60.snbt` 的过山车残留不是此次 Astra diff，未扩展任务迁移。

## 同步与缺件

- 备份后，已有 b78827c 的两端仅同步 `kubejs/server_scripts/recipes/fluid_bucket_fixes.js`，否则同步从 a1838c8 至 HEAD 的 18 个 KubeJS 文件。核 `logs/latest.log`、`logs/kubejs/server.log`（如有）的解析、标签和重复 ID；两条带后缀的 ID 应各一份且旧 ID 不在，测普通／快捷、机器拒绝、余桶复用及重登。不要直上官服。
- 仓库与实例同路径 `config/create-server.toml`、`config/tfc-server.toml`、`config/oei/common.json`，另核本机 `saves/新的世界/serverconfig/create-server.toml`、`saves/新的世界/serverconfig/tfc-server.toml`（若有）。仓库 `allowRegularCraftingInCrafter`、`allowShapelessInMixer` 为 true，`woodenBucketCapacity/barrelCapacity` 为 1000/10000，需确认实际值、OEI 自动载入。
- 按两端 `config/global_packs.toml` 核本机 `datapacks/`、`resourcepacks/`、`global_packs/required_data/`、`global_packs/optional_data/`、`saves/新的世界/datapacks/` 的实际顺序和与仓库 `kubejs/data/` 同路径覆盖，尤其四瓶、酒桶、注液、热数据和气压。
- 仓库无 `mods/`。本机 `mods/woodencog-1.2.18-1.21.1-TFCR-tfc4.2.16-fix.jar` 查 `data/woodencog/recipe/rock_knapping/andesite_alloy_deploying.json`、盆和部署 mixin 对照 `kubejs/server_scripts/recipes/woodencog_fix.js`；`mods/CastIronGrill-NeoForge-1.21.1-3.1-tfc4.2.16-fix.jar`、`mods/firmalifehardcore-neoforge-0.3.4-beta-tfc4.2.16-fix.jar` 查 `data/*/tfc/item_heat/`、`data/*/recipe/` 与温度接口；`mods/CreateSableOptimization-0.1.3-tfcr.1.jar` 查维度物理和自动化 mixin。只认快照哈希。

7 JS 语法、11 JSON、4 TOML 解析通过。Node 对照桶脚本 29 注册、30 移除不变，除两个最终 ID 外无差异。非 Rhino 整包验收。
