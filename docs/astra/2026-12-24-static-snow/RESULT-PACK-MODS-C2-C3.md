# PACK-MODS-C2-C3 · F133 · 预算检查点交付

**C2 已逐项静态核查和适配；C3 已交源数据审计，未做配方修补或小模组翻译。** 接到检查点后停止开修，F133 保持 `committed_partial_fix` / `not_tested`。没有启动游戏、写实例、动存档或同步官服。未删除、上传或打包 JAR。保留 [A/B](RESULT-PACK-MODS-HARNESS.md)、[C1](RESULT-PACK-MODS-C.md)、F131、F132 距离 10 和把手解禁；1.7.15 替换而不是叠装 1.7.14。

基线 `46b4adb1eb4277439bb54fd42486f12fc7c0825a`，主仓库分支 `astra/static-snow-20261224`。按 [环境清单](context/environment/CURRENT-ENVIRONMENT.json) 精确文件名从实例 **mods 下 JAR** 批量读数据、语言、配置字符串、依赖；核 SHA-256，配方/标签索引排除两旧车，计入内嵌声明与暂存 Harness。JDK 21 批量 `javap -c -p`，部分注解用 `-v`。下文版本指这个快照，配置值指仓库或代码默认值，不推断在线实际值。

|提交|范围|
|---|---|
|`aa88e4c3ef0be6a8078dd4c6f34dbffcafa7c83b`|C2-1 加油机、天平、油洞；`local-mods/README.md` 补 Animal Harness required manifest 对 1837400 / 10049641，ARR 不放 overrides，未修改旧 manifest|
|`9ccf328a32fa12fa6f261f62e122b1511ae85ec1`|C2-2 管理工具配方、配置、四语，配合下行|
|另仓 [`47ab51868e2190bb73046a4d6fa8cdbfbdfd2e33`](https://github.com/GranniXXie/tfcr-fixes/commit/47ab51868e2190bb73046a4d6fa8cdbfbdfd2e33)|`tfcr-fixes` / `astra/mods-c2-20261224`，父 `c341584`，1.7.15，待维护者验收合并|
|`d5d032ea36b2004cd521e5136f8f8d336ef7bd78`|C2-2 生态、屠宰、采集|
|`9806c9ce51b223fa6ad8bada2c805ec8ca5df76b`|C2-2 刮皮与钓鱼|
|`2fe763fadf2a730c56b3ae705201d8822af3055f`|C2-2 蓝图门槛与邮政|
|`2c0329afe0f57f0370b97f492395acc40876632c`|C3 [17 模组 JSON 审计](context/pack-harness-and-new-mods/c3-static-audit.json)，含原配方与条件、语言清单、版本、依赖；不是可上线证明|

## C2-1 · 生产、勘探

- **westernpump 0.0.14**：`recipes/westernpump.js` 仅对 `westernpump:fuel_pump`（BDB / SKC / CMC → 1）改 B `create:brass_ingot` → `#c:ingots/brass`，C `create:copper_sheet` → `#kubejs:tfcr/industrial_plates/copper`，K `minecraft:dried_kelp_block` → `afc:rubber_bar`。TFC 的 `casting/brass_ingot` 100 mB，标签已收 TFC 与 Create；按 [F032](context/feedback/1.1.0-integration.md) 及现行 `create/create.js` 软管滑轮、C1 `diesel.js` 口径只收 Create 与 IE 工业板，不吃双锭薄板；海带块同 `aerospace.js` 的密封件。其余显示板、机械泵有 Create `crafting/kinetics` 配方，黄铜板有 `kubejs:brass_sheet` 一锻板剪二；橡胶有 `create:mixing/rubber_bar`。仓库无专用配置，`PumpConfig` 默认管长 12、缓冲 2000 mB、50 mB/t、满自动断开 false，不增流量。
- **tfc_scales 0.1.0**：`bronze_scales` 已是两根 `tfc:metal/rod/bronze`、`tfc:brass_mechanisms`（`tfc:anvil/brass_mechanisms` 一锭两件）、两条 `#c:chains`（TFC 九金属，青铜 `anvil/metal/chain/bronze` 二级砧一锭 16）、青铜锭、两薄板和 `tfc:metal/double_sheet/bronze`（`welding/metal/double_sheet/bronze`），均有模型和产出，不替换成 Create。保留 JAR 英俄，补中西各 12 键，含 `%s%%`，不挪任务。`ScalesConfig.unitsPerIngot=100`（COMMON，菜单同步）只影响显示。`OreAssay.resolve` 先查 `tfc_scales/assays`，再查 TFC HeatingRecipe，能递归物品/熔炉产物，有去环和深度保护。`ScalesMenu.updateAnalysis` 九格按数量累计，调 `FluidAlloy.fill/getResult(level)` → `AlloyRecipe.get` 用 RecipeManager 的 `TFCRecipeTypes.ALLOY`，不是写死合金表。故可识别实际加载的自定义 `tfc:alloy`，如 `ie/arc_furnace.js` 的含锡铅青铜；`tfc_alloy_ext` 还有未知合金回退。品位按 **包内** `recipes/tfc/ore.js` 贫/普/富 10/20/30 mB，非原生 15/25/35；自然铜小矿原生 10。未知项不能预测最终合金，不是洗矿增产、炉温、损失或 IE 电弧炉模拟器。
- **tfc_sample_tracker 1.0.0**：入口 `TFCSampleTracker` 仅记录加载，`SamplePickupWatcher` 注解 Dist.CLIENT，在 ClientTick.Post 对本地背包数做差；`OreSampleRules` 限 tfc、firmalife、tfc_ie_addon 的小矿/样本路径。`JourneyMapWaypointSink` 写玩家附近点，`SampleWaypointService` 同类近点半径 5，缓存可见 60000 ms；不是服务器矿脉扫描。无配方、Mixin、服务端限额配置；JourneyMap 可选客户端依赖已装。功能在客户端，不等于已经证明专服装载安全。建议作为便利可选项；若坚持手记勘探，用户决定是否从发行客户端移出。箱取样品可能误记当前位置，不能编造门槛。

### createdieselgenerators 1.3.16 与 cdgoillakes 3.0.0：两种储量不是叠加

1. CDG 的 `tags/worldgen/biome/oil_biomes.json` 仅 16 原版 ID。`OilChunksSavedData.getBaseOilAmount` 原生看区块内 holder，命中 oil 选高倍率，deny 命中会归零；另有 KubeJS 提前返回、禁用开关。原算法以种子噪声映射的平方乘 7000000 和普通/高倍率（仓库 1.3/2.0），再判 4000000/10000000 阈值，不是固定概率。未改倍率和阈值。
2. **本版地下油藏接管基础量**：`OilChunksSavedDataMixin` 在 `getBaseOilAmount` HEAD 返回 `OilField.amount`，在 `setChunkOilAmount` 条件拦截消耗；`PumpjackHoleBlockEntityMixin` 围绕 `pumpjackRotation` 建/清上下文。井看管下方已加载原油及连通体（计量最多 1024，扣除搜索最多 4096，源 1000 mB、流动等级 ×125，有 CREDIT 余量），不是见基岩必出油。扫描看当前已加载区块；≥300000 mB 会报两阈值中点，非精确储量。JAR 还向 `oil_deposit` 加可选原油块、向 `deny_oil_biomes` 加三维度标签。原 `getChunkOilAmount` 对已有存储先查表，**旧 CDG 记录可能优先**，不能保证旧井转换或凭高倍率推算现产量。
3. `tfc:overworld` 世界预设使用 TFC biome source，Real World 4.2.3 的 `ChooseBiomesMixin`、`MapLandOceanCorrectionLayer` 使用 TFCLayers，仓库 `tfc_real_world/common.toml` 启用地图生成。逐个验证 TFC 4.2.16 `data/tfc/worldgen/biome/*.json` 与 `#tfc:is_ocean`，仅 `replace:false` 加 `tfc:{shore,rocky_shores,ocean,deep_ocean}`，不把平原、珊瑚礁或全主世界放行。未确认某个存档的预设。
4. `cdgoillakes:neoforge/biome_modifier/add_oil_caves` 读同一 oil 标签，`AddCarversModifier` 添加 AIR carver；`TFCChunkGenerator.applyCarvers` 读群系 carver，TFC 自己的 deep_cave 也用 `#minecraft:overworld_carver_replaceables`，并将原岩和硬化岩接入 `#minecraft:base_stone_overworld`。`OilCaveCarver` 在可替换且 Y ≤ lava_level 时写原油，否则回原洞穴逻辑。小洞起点 Y −56…−8，油线 −32，`probability` 0.012→0.010；大洞 −56…−16，油线 −26，0.004→0.002。两个 `configured_carver` 同路径仅改概率，作用于原有及新增目标群系，不是每区块命中率保证。无单独密度配置类。仅对新生成地形期望生效；不删区块、不清旧储量、不回填。

## C2-2 · 权限、生态和工艺

### 管理工具：只限制，不给普通玩家新增操作

- **sablefinder 1.3.11**：无配方。`SFCommands` 的 `open`、`view_uuid` 要求 3 级。`SableUtils.buildScanPlan` 遍历维度、已载入与存储中的结构，`SearchEngine` 可做全局检索，GUI 有位置和复制坐标功能。没有可调最大半径或通用冷却。`ConfigServer` 唯一 `suggestions.cacheTtlMs` 30000→120000（范围 0…3600000），仅减 UUID 补全扫描频次，不等于安全控制。客户端 `screen.refreshOnOpen` 默认 true 未动。检查 `Networking.registerPayloadHandlers` 和对应处理器，见服务端动作不统一复核命令权限，不能只依赖打开界面的条件。另仓 `SableFinderPermissionMixin` 在该类六个 `playToServer` 注册点包装处理器，按本次实际 ServerPlayer 的命令权限 ≥3 才转发详情、列表、删除、搜索、取消、锁定/解锁。保留双向版本确认和下行消息。不承诺清除客户端以前的缓存。
- **owo**：顶层 `0.12.15.6-beta.1+1.21`，sablefinder 另嵌 `0.12.15.1-beta.6+1.21`，jarjar 范围以下者为下限，顶层版本符合。`NeoOwoNetworkingMixin` 注册兼容不等于玩家权限。保留原依赖，由加载器选择，不重复解包安装。实际界面、连接与版本协商待测。
- **freeze_staff 1.0.4**：`FreezeStaffCommand` 要 2 级，`FreezeStaffItem.use` 自行拾取目标并冻结/释放，未见主人或同级权限判断。`FreezeRegistry`/`FreezeStaffSavedData` 持久化，非三秒后自动解除（三秒指透视标记）；还会抑制交互、破坏和部分 tick。`FreezeCascade.collect` 触碰/绳连会扩散，`freezeNearbySubmodules`、`freezeRopeConnectedSubmodules` true→false，`nearbyFreezeMargin` 默认 0.05 不改。`recipes/freeze_staff.js` 仅移除 `freeze_staff:freeze_staff`（蓝冰 + 精密构件 + 3 原版金锭），保留管理取用与命令；另仓 `FreezeStaffPermissionMixin` 在服务端 use HEAD 要求 ≥2，禁止转交旧杖绕过，含解冻与显示操作。英仅改相关提示及新增拒绝键，中西俄各 18 键。不是归属系统。
- **为何必须改 Java**：配置、合成和物品事件均不能覆盖上述网络动作，移除配方也不能管旧杖。另仓仅 `README.md`、`gradle.properties`、`src/main/resources/{META-INF/neoforge.mods.toml,tfcr_fixes.admin.mixins.json}` 与 `src/main/java/com/tfcr/tfcrfixes/mixin/{SableFinderPermissionMixin,FreezeStaffPermissionMixin}.java`。两个通用 `@Pseudo` 字符串目标，不添加二进制依赖；独立 required 配置，定位器预期正好六处，升级必须重验。未改旧的 28 项。**禁止把编译成功当作权限验收**。

### 野外屠宰、野生动物和橡果

- **tfcbutchery 0.1.0-beta**：无 loot_table / 全局掉落追加。`LargeAnimalCarcasses.death` 对启用的种类取消 LivingDeathEvent，留 1 血、无 AI、无敌、持久化。`interact`/`specific` 转 `process`，主手分阶段扣耐久，结束给骨、脂肪并 discard，非普通死亡再多一张表。`ProcessingConfig` 的 `config/tfcbutchery.properties` 启动时合并 defaults 并追加缺项；只写变更键，未改三次剥皮、每肉段两次、四段、每次 1 耐久及错工具 30% 等默认值。`{horse,donkey,mule,yak,musk_ox}.enabled` true→false（cow 已 false），避免仍存活的尸体继续符合 Harness 牵引条件或 discard 吞鞍箱；TFC 正常掉落与装备回收待联机验。不是移除所有尸体。其余物种特别是幼体、捕食死亡、其他有背包牲畜及变更前存量尸体需检查，不能由取消事件保证第三方监听器无额外产出。
- TFC `loot_table/entities/{bison,deer}` 非捕食原生肉量 12–20 / 4–10。默认野牛 2 里脊 + 2 肋 + 2–4 腿 + 5–8 普通，鹿 1+1+1–2 + 2–4；原 `tfcbutchery:crafting/portion_{bison,venison}_{loin,ribs,shank}` 每块 4，满额全分切达 29–40 / 14–20。改为 **2、2、1**，满额 **15–20 / 7–10**，保留肋腿额外 1 骨，故 `bison.bones` 1–10→1–4、`deer.bones` 1–6→1–3，满分切含额外骨分别 5–10 / 3–6。野牛分切及 `bison.meat`、`bison.regular` 由 `tfc:food/beef` 改 `tfc:food/bison`，普通与旧式肉数不动。保留原 `c:tools/knife` 主材料、损刀与 `tfc:not_rotten`；`AdvancedShapelessRecipe` 用 primary（刀）作为输入，故成品 `copy_food`→`tfc:copy_oldest_food`，由 `CopyOldestFoodModifier` 读整个合成输入防刷新。
- JAR 有 12 个 `tfc/food` 定义、生熟肉标签、18 砧配方、18 装柄、36 条加热均为刀或刀刃；六种熟切块没对应加热。按 TFC `recipe/heating/food/cooked_bison` 新增 6 条 200°C 未腐坏 1:1 `tfc:copy_food`。生肉 decay 2、蛋白 1，熟肉 1.5、蛋白 2；TFC 的 `c:foods/meat` 引生熟两标签，`tfc/item_heat/foods/meat` 热容 1。不把食物定义当作已验证的运行时组件。
- **untamedwilds CE 1.2**：`neoforge/biome_modifier/features` 是自定义 `untamedwilds:features`，不是固定 add_spawns。`UntamedWildsGenerator$BiomeFeatures` 在 ADD 阶段对 apex/herbivores 加 TOP_LAYER_MODIFICATION 尝试，`RarityFilter.onAverageOnceEvery`；另有 8 个 `spawn_tables`、36 个 `entities` 文件。`category/{forest,taiga,ocean,...}` 多间接指 `#minecraft:is_*`，plains 等列原版 ID。当前索引未见把 TFC 森林等挂入相应 minecraft 根标签的文件，`c:`/`tfc:` 另算。`ISpecies.setSpeciesByBiome` 默认 random_species=false，无匹配返回 99，`ComplexMob.finalizeSpawn` 有移除分支；不能说 TFC 世界一定刷新或绝不刷新。为防最终标签和其它世界生态叠加，仅 `ConfigFeatureControl` 的 `[gencontrol] freqapex` 64→128、`freqherbivore` 48→96（尝试率各减半，非实体上限），未全局映射群系或关主开关。**citadel 2.7.1** 满足其 `[2.7.1,)`，本身未检出配方；不改公共库或它的加载规则。
- UW 野猪等有默认尸体配置，但未接管的物种和回退表仍可能出原版肉。仅 8 张实体表改食品：trevally/catfish 鳕鱼、aardvark/boar 猪肉、bison/wildebeest/camel 原牛肉分别变野牛肉/牛肉/骆驼科肉、terror_bird 鸡肉，均用 `tfc:food/*`，移除对应 `furnace_smelt`，保留池、掷数及抢夺。`uw_rhino`、`uw_hippo` 分段给 UW 厚皮兽肉，UW 另有熊和龟；原三类熔炉/烟熏/营火共 9 条受全局禁令。补这三类生熟食物定义和 `c:foods/{raw_meat,cooked_meat}`，参照 TFC bear、turtle、bison，新增三条同上 200°C 加热，不恢复熔炉。`items/food_pemmican` 用原脂肪、两份 `#c:foods/cooked_meat` 或 cooked_fish、现有 `#kubejs:tavern_berries` 代原版向肉鱼与甜浆果，仍出 3；`items/food_soup_turtle` 保留碗和熟龟肉，蘑菇/干海带/胡萝卜改 TFC 洋葱/干海带/胡萝卜。两者改高级无序、拒腐并继承最旧食材，补 decay 0.8 / 3.5。不声称覆盖 UW 一切食物或解决全部皮毛加工，特别留意蛇皮制皮、装饰皮、毒草汤及变体掉落。
- **ahandfulofacorns 1.21.1-1.2**：不是原版叶掉落。11 条 `tfc/food`，橡果 decay 0.8、蛋白 0.2、谷物 0.3，烤后 0.5；`LongSecateurs.useOn` 按半球 9–11 月、0.3 分支、20/70 tick 冷却和方块路径选果。`able_to_use_secateurs` 原六种 TFC 叶；白雪松没有匹配产物，松树查 `tfc:pinecone` 而实际是 `tfc:groundcover/pinecone`。通过 NeoForge `remove` 只排这两个，保留地表松果剥松仁，追加已验 AFC black_oak/live_oak/hardy_chestnut/scrub_hickory 对应可识别路径。无额外破叶掉落。未见采集消耗树叶/耐久，连点产率仍待测。

### 刮皮、钓鱼、蓝图、邮政

- **tfcscraping 2.0.0**：TFC `ScrapingBlock.useItemOn` 用普通刀单点，成功 `Helpers.damageItem`；原生铜刀刃耗一锭、熔值 100。专用刀九种砧配方用 `#c:sheets/<metal>`，索引各只有对应 TFC 薄板，四种浇铸档、铜例 200 mB，成刀熔值 200 且计耐久。`NeoForgeEvents.onPlayerRightClickBlock` 的 line（铜及三青铜）/quarter（锻铁）/half（钢、黑钢）/full（红蓝钢）分支均有 `hurtAndBreak(4)`，不按廉价无损刀涨价。九条 `tfcscraping:anvil/metal/scraping_knife_blade/<metal>` 的末项原来重复 `draw_second_last`，仅对照 TFC `anvil/metal/knife_blade` 改为 `draw_third_last`；保留 `hit_last, draw_second_last`、1–6 砧级、数量和锻造奖励。
- **handson_tfc_fishing 1.3.2**：`CatchTable` 读 19 条 `data/tfc/tfc_catch`，逐条结果与 TFC 生物 loot 表吻合；鳕为盐水 `tfc:food/cod`、鲑为淡水/河 `tfc:food/salmon`，河豚原表本就是 `minecraft:pufferfish`。schools 的原版鱼是实体分类，不是强制原版鱼饵。`BaitTier` 小饵走 TFC 种子/贝肉，大饵 `#c:foods/raw_fish`、锻铁及以上钩；`#c:strings` 有羊毛纱，鱼篓用稻草黄麻。reels、tackle_basket_holds 空是扩展位，说明明确无卷线轮，非缺失必需材料。`TfcCatch.weightAt` 查水、深度、温湿和季节等；保留淡季倍率 0.25、强钩和 `retire_tfc_rods=false`，避免迁移已有 TFC 金属竿。`Landing.itemsFor` 按 5 磅一份向下取整且至少一份；`[tfc] max_items_per_fish` 8→4，保留重鱼优势但收窄单次产量。
- 12 条配方中 `minecraft:fishing_rod` 在 TFC 是 `neoforge:false`，附属同 ID 却为三杆两线→同一空竿；`handson_tfc_fishing:rod` 三杆已给空竿，`RodItem.use` 仍需装线钩。`recipes/handson_fishing.js` 移除前一冲突 ID 和依赖已退役原版竿的 `minecraft:{carrot_on_a_stick,warped_fungus_on_a_stick}`。保留附属命名空间同名的三杆一线版本，仅其胡萝卜改 `minecraft:carrot` → `notRotten('tfc:food/carrot')`，诡异菌有 Create haunting，包内也沿用；非声称原版胡萝卜注册不存在。**diegesis 1.0.0-beta.28** 正好满足下限，无配方，两物品标签为点火及不打开工作站例外，Primal Magick 等为 optional；`HandsConfig` 是操作面板，不改鱼表。
- **tfcblacksmithsblueprint 0.1.0**：`blacksmith_design_desk` 原 `BH/RR` 蓝染料、任意 `#c:tools/hammer`、两 `tfc:barrel_rack`（木材+杆）没有金属砧门槛。改 `BHS/RMR`，加一 `#c:sheets/bronze`（原生双锭二级砧）及 `tfc:brass_mechanisms`，保留原料和一桌产出。蓝染有 `tfc:crafting/blue_dye` 与 quern；不是硬性检查玩家砧等级。`makeBlueprint` 校验步骤与空输出后扣 1 纸，可复制步骤，设计不等于必须先手打。`DesignDeskMemoryResolver` 查输入/砧级；`BlueprintTripHammerLogic.tryWork` 按状态逐步 `workRemotely`，`BlueprintTripHammerMixin` 成功扣锤、未接管时有轻击回退。`BlueprintForgingBonusService` 对完成且允许奖励的配方按已做步数加本次与最优步数计算 `ForgingBonus.byRatio`，**自动线也可能得品质**，未发现无条件最高或加经验。`debugDiagnostics=false` 保留；未装可选 fast trip hammer。
- **tfcforgememory 1.1.1** 满足蓝图下限，无独立配方。`AnvilBlockEntityMixin` → `ForgeRecorder.afterSuccessfulPlayerStep` 核玩家、配方/目标、次数和完成，换人、序列长度错会标无效，完成才写个人记忆；`ForgeMemoryResolver` 还可读外部提供者。`enableHighlight=true, maxSteps=256` 是提示及记录长度，不直接改工艺或奖励。不削这两个数来假装关自动品质。
- **firmapost 1.0.0**：114 个箱体配方，木制信箱/邮筒为木料配锻铁锭/板，罗马款砖配青铜锭/板；输入及标签有索引，未改成本。`ServerHandler.trySend` 固定六货格 + 第七耗材格；`MailHelper` 按配置、`canFitInsideContainerItems` 与 `#firmapost:unmailable` 检查，并非通用重量计，没有直接最大距离/堆数键。新增该标签 `firmapost:parcel`、`#kubejs:heavy_vehicles`、`#c:ingots`、`#c:ores`。JAR `kubejs.plugins.txt` → `FirmaPostKubeJSPlugin` 注册 `FirmaPostEvents.itemCheck`，脚本只否决：每格限 1 张纸、书与笔、成书或已绘地图，不准运普通货物；纯信走原路径。`trySend` 先验证、入队成功才清物/扣耗材，拒绝应无损；这是发件 UI 的边界，不是限制所有模组 API。
- `FPConfig` SERVER：`mailbox.maxMailboxesPerPlayer` 16→4，`mailQueueSize` 18→6，`allowedDimensions` 空→仅 `minecraft:overworld`（收件/放置信箱，未必限制寄件端），`mailboxInventoryRows=1` 不变；`sending.banSendingItemsWithInventories` 和 `requireStationery` 保留 true，`letter_paper` 纸 / `parcel_wrapping` 粗麻布各 1。`delivery.{deliveryDelayTicks,delayTicksPerBlock,crossDimensionDelayTicks}` 从 0/0/0 改 1200/2.0/24000；`DeliveryService.deliveryTicks` 实参是**玩家**方块坐标，基础 + 同维直线距离项或跨维附加，取整并封顶 240000 不变。非追溯清理旧箱/队列。四语仅配套改寄件、拒绝、维度三键。

## C3 · 已核数据和仍需处理的具体入口

以下均**未修改 C3 运行文件**。审计 JSON 按 `data/<ns>/recipe/` 取 239 条，排除 24 个 Simurail `advancement/recipe/`，逐条回读比对。按当前条件预计 185 条候选（非实机已加载数），涉及 256 个物品候选、18 个流体候选和 33 个物品标签。对照英文 item/block 键、模型、所有 JAR 配方结果、启动脚本字面注册，区分 fluid/amount；启用分支未见无模型且无英文等证据的非原版物品。**不代表可获得**。无同 ID 的其它已索引 JAR 配方或仓库静态覆盖。依赖 95 条，86 个在声明范围，8 个未装可选，1 个原始范围例外见下；完整范围、版本、语言和原文在 `mods.<id>`。`#minecraft:wool`、`#c:cobblestones`、16 色 `#c:dyes/*`、`#c:nuggets/iron`、`#c:ingots/netherite` 共 20 个须查原版/NeoForge 内置及运行时导出，不能因 mods 索引缺直接成员报空。其余有成员、子标签或脚本依据，非实际展开保证。

|modId（配方数，英语键）|静态证据 / 待办，未实测|
|---|---|
|createodometer（6，43）|两表均黄铜机壳 + 红石，分别齿轮/辉光管，后者 `create:crafting/kinetics/nixie_tube`。三换壳一恢复均 1:1，`custom_cases` 有三项。`GaugeMenu` 有 `allowTripReset` 与权限分支，验他人重置。|
|ballastmod（1，12）|7×`#c:cobblestones` → 4，TFC 提供 `/normal` 子标签，根需导出。`physics_block_properties` 层 1…8 质量 2…9、体积 0.125…1，loot 按层数掉。NeoForge `[21.0.0-beta,21.1.227)` **不直接包含 21.1.268**；[安装稿](context/pack-harness-and-new-mods/CODEX-1.1.0-optional-installed.md) 记 FML 4.0.45 在 MC 1.21.1 额外匹配 21.0.166，仓库 `fml.toml` 未强行豁免。冷启必验，不自行降级。|
|create_avionics（7，57）|`radar_mk1` 固定 Create 黄铜、铜板，`barometer` 铜板，`hygrometer` 原版线，需对齐 F032/纱线。玻璃板有 `computercraft.js`，瓶子有 farmerstfc 转换，时钟有 TFC，控制器的 wired_modem 有 CC 配方。已有官方中文俄语。|
|airshiptimetable（0，10）|需自动物流 ≥0.6.0，已装 0.7.0；未装可选 CRN，带条件兼容插件，验站点可见范围。|
|create_aeronautics_automated_logistics（4，831）|站台用 `create:track_station` + 装配器，转发器用导航台 + 装配器；终端 3 空地图。TFC 同 ID 地图走纸+皮革。仓库已有中文；关注 Simurail 联动和旧排队恢复。|
|aeronautics_camera（4，48）|`camera`、`camera_linker` 固定 Create 黄铜锭，需改；monitor/terminal 黄铜板有剪切路线，红石链依赖发射器、避雷针，验移动同步与跨玩家权限。|
|create_horns（12，35）|`crafting/bulb_horn` 干海带；`bike_bell` 铁粒，`scooter_beep` 音符盒需核。工作台、机械合成、`sequenced_assembly/truck_airhorn` 内层板材都须核 F032。`ship_foghorn` 的铁块标签有 JS 补锻铁包板块，不能按九锭算。|
|cablecars（9，261）|`rodelbahn`、`rodelbahn_classic` 各需 3 `create:cut_ochrum`，只见回收/切石入口，不证明原石可得；另核黑羊毛。`cableway_cable` 的 rope_coupling 有线+铁粒配方，黑染料有 TFC 炭粉。|
|maptablesable（5，5）|`markerblock` 固定原版灯笼（TFC 同 ID false）及雕纹石砖，优先修；`mapblock` 查制图台；`linkedmapitem` 需红石火把，`mob_upgrade` 腐肉。指南针另有包内配方。|
|heavyanchor（1，15）|5 铁锭、3 链、1 测重压力板；OEI 锻铁，`recipes/tfc/tfc.js` 有 8 链，TFC 同 ID 压力板两锻铁锭。需测材料识别及抛锚。Veil 4.6.0 满足 ≥4。|
|simulatedhoses（119，86）|69 候选。无 Dye Depot 跳过 32 夹具、16 染液，无 Bits 'n Dyes 跳过 2 染色；`create_dragons_plus` 未装，16 色 mixing 仍候选。`DyeFluids` 按 DyeColor 注册，`HoseFluids` 注册 plant_food，非缺失物品。`flexible_auger_port, fluid_quick_connect, hose_coupler, pressure_nozzle` 仍用干海带；夹具各色原版羊毛、铁板，接头和绞盘铜板待适配。`FluidBacktankRecipe` 走动态背罐 + Create 储液罐并复制组件，`FluidBacktanks` 另有右击阶梯。两条下界合金升级都查模板，不能用普通无序合成草率替代（余液/组件）；验断开守恒。|
|createpowertrain（16，380）|`physical_fluid_hose` 两干海带，`copycat_physical_hose` 固定 Create 锌，`physical_hose_winch, rope_hook, starter` 固定 Create 铁板；`starter` 可用 16 色引擎，红色有替代配方。`synaxis 1.7.0`、`ldlib2 2.2.52`、`sable_schematic_api 1.0.1` 均符合。|
|synaxis（31，1516）|`camera` 固定 Create 锌且有紫水晶碎片；`cimulink/control_circuit_blank`、`awe_in_wand` 铜板，`cimulink_low_pass` 羊毛；19 条部署器路线需核红石件及原版石英（有钻探/切割入口）。白帆、比较器等见下。|
|simurail（24，442）|20 候选。`c:ingots/steel` 有 TFC/IE，预计 4 条 `_steel` 开、4 条 `_iron` 回退关；Offroad 1.3.3 在，`brass_borehead_bearing` 条件成立。`probe_reader` 石英标签有 TFC IE 碎片，`create:transmitter` 有材料配方。关注跨区转向架和车钩。|
|sable_optimized_entities（0，0）|`EntityMixin, TrackedEntityMixin`；可选 Sable 已装，不是已证明加速。需双人追踪与 MSPT 对照。|
|cso（0，0）|保留本地 `0.1.3-tfcr.1`，KotlinForForge 5.13.0 在 `[5.11.0,6)`；Create 6.0.10、Sable 2.0.7、Simulated 1.3.3 均匹配。DockingConnector/KineticBlockEntity/RotationPropagator 及客户端 Visual 注入需测对接、脱开、重连。|
|genviewermarker（0，42）|客户端 `PreviewPaneMixin`；`tfcgenviewer` 2.1.2 达下限。地形预览位置标记和拾样自动建 JourneyMap 点需分开验。|

### event.remove、输入替换及显示核对

- 上表 17 项中 13 个有源配方的命名空间均未见直接删除命中；4 个零配方项无可误删的静态 JSON。检查 90 份 server JS 中的相关 ID、模组、输出、类型、正则和列表，未见按 `/simulated:.../` 整族删除。`recipes/remove.js` 是熔炉/高炉/烟熏/营火、显式 ID、原版装备正则和 cookingforblockheads；`lectern_unify`、`woodencog_fix`、`tfcorewashing`、`tfc/remove` 的讲台、木齿轮、洗矿、矿脉正则不覆盖四个重点模组。`tfc/remove.js` 的 `minecraft:smithing` **不等于** `simulatedhoses:netherite_fluid_backtank` 的 `minecraft:smithing_transform` 或 `_from_netherite` 的 `simulatedhoses:fluid_keeping_smithing`；KubeJS build.381 `TypeFilter.test` 比较 `KubeRecipe.kjs$getTypeKey` 的 `serializerKey`。不据注释判误删，不另加平行配方。
- **上游件**：`aerospace.js` 删 `simulated:red_portable_engine` 后 `kubejs:crafting/red_portable_engine` 补回，`create:crafting/kinetics/white_sail` 同 ID 重做；未删 `simulated:{rope_coupling,rope_winch,rope_connector,swivel_bearing,physics_assembler,navigation_table,auger_shaft,redstone_magnet}`、`offroad:borehead_bearing` 或 `create:{crafting/curiosities/minecart_coupling,crafting/materials/transmitter,industrial_iron_block_from_ingots_iron_stonecutting}`。`redstone.js` 补回指南针、侦测器、比较器、拉杆、中继器、标靶、避雷针；`tags/item.js` 补 `c:ingots/iron`、`c:storage_blocks/iron`，也将双锭锻铁薄板加进 `c:plates/iron`，故不能把宽标签视为 F032 工业板。`create/create.js` 有一锻铁锭拆九粒。
- **不是删配方**：`misc.js` 全局石头/木棍替换涉及 `markerblock/mapblock`。OEI `tfc_unification.json` 15 条中直接涉及 heavyanchor 铁锭、synaxis 紫水晶，不含黄铜锌。`recipe_viewer_hide.js`、`jei_cleanup.js` 没有整族藏 C3；客户端 `hide.js` 的把手列表在块注释中，不启用。`jei_cleanup.js` 藏干海带却仍有上表三模组六个 ID 要它，属于**输入断链风险**，并非同名配方误删。以上是静态候选审查，不是运行所有动态 JS、枚举所有同形组合或实机 JEI/EMI 结果。
- **续批**：优先六处干海带、地图桌灯笼、索道赭金石/羊毛、工业板和定死的锌黄铜，再验夹具染色与背罐升级、核 FML 例外。检查点前尚未写 C3 语言；可选 `createodometer, ballastmod, airshiptimetable, maptablesable, heavyanchor, genviewermarker`（均在 5–120 英语键范围，缺中西），保留占位符和 § 色码。不要把 C2 的天平或管理工具提示计作 C3 完成。

## 给 Kimi · 同步、取舍与最小验收

**暂勿上线。** 先停服/退出、备份完整世界和双方发行快照，保留成套回滚。先按 A/B 与 C1 报告执行基线迁移，确认旧车清货和旧井存量。新旧区块、原有尸体及邮箱队列不可简单回滚。以下是本批**精确增量**，无 C3 游戏文件，docs 和 README 不用同步。所有配置按键合并，不覆盖本地其余键；`*-server.toml` 逐档检查 `<世界>/serverconfig/` 同名覆盖（包括单机 saves 和官服 level-name），如有 defaultconfigs 模板同步相应键。整套重启，勿仅热重载。

- 双端 `mods/tfcr-fixes-1.7.15.jar` 替换旧版，只保留一份。源 `E:/KimiData/kimi/tasks/2026-12-23/22-45-38-2921d7b7/tfcr-fixes/build/libs/tfcr-fixes-1.7.15.jar`，55780 B，SHA-256 `d5b3d3eb3200d367f728aa9f205a346708bdfd2725bd9f59e16a5cde65fe15d2`。实例清单还是 1.7.7；继承中间版本，不跳过 A/B/C1 回归。

双方公共配置（properties 重启加载）：

```text
config/freeze_staff-common.toml
config/tfcbutchery.properties
config/untamedwilds-common.toml
```

官服/单机，发行客户端也随包携带：

```text
config/firmapost-server.toml
config/handson_tfc_fishing-server.toml
config/sablefinder-server.toml
kubejs/data/ahandfulofacorns/tags/block/able_to_use_secateurs.json
kubejs/data/c/tags/item/foods/cooked_meat.json
kubejs/data/c/tags/item/foods/raw_meat.json
kubejs/data/cdgoillakes/worldgen/configured_carver/oil_cave_large.json
kubejs/data/cdgoillakes/worldgen/configured_carver/oil_cave_small.json
kubejs/data/createdieselgenerators/tags/worldgen/biome/oil_biomes.json
kubejs/data/firmapost/tags/item/unmailable.json
kubejs/data/tfcblacksmithsblueprint/recipe/blacksmith_design_desk.json
kubejs/data/tfcbutchery/recipe/crafting/portion_bison_loin.json
kubejs/data/tfcbutchery/recipe/crafting/portion_bison_ribs.json
kubejs/data/tfcbutchery/recipe/crafting/portion_bison_shank.json
kubejs/data/tfcbutchery/recipe/crafting/portion_venison_loin.json
kubejs/data/tfcbutchery/recipe/crafting/portion_venison_ribs.json
kubejs/data/tfcbutchery/recipe/crafting/portion_venison_shank.json
kubejs/data/tfcbutchery/recipe/heating/cooked_bison_loin.json
kubejs/data/tfcbutchery/recipe/heating/cooked_bison_ribs.json
kubejs/data/tfcbutchery/recipe/heating/cooked_bison_shank.json
kubejs/data/tfcbutchery/recipe/heating/cooked_venison_loin.json
kubejs/data/tfcbutchery/recipe/heating/cooked_venison_ribs.json
kubejs/data/tfcbutchery/recipe/heating/cooked_venison_shank.json
kubejs/data/tfcscraping/recipe/anvil/metal/scraping_knife_blade/bismuth_bronze.json
kubejs/data/tfcscraping/recipe/anvil/metal/scraping_knife_blade/black_bronze.json
kubejs/data/tfcscraping/recipe/anvil/metal/scraping_knife_blade/black_steel.json
kubejs/data/tfcscraping/recipe/anvil/metal/scraping_knife_blade/blue_steel.json
kubejs/data/tfcscraping/recipe/anvil/metal/scraping_knife_blade/bronze.json
kubejs/data/tfcscraping/recipe/anvil/metal/scraping_knife_blade/copper.json
kubejs/data/tfcscraping/recipe/anvil/metal/scraping_knife_blade/red_steel.json
kubejs/data/tfcscraping/recipe/anvil/metal/scraping_knife_blade/steel.json
kubejs/data/tfcscraping/recipe/anvil/metal/scraping_knife_blade/wrought_iron.json
kubejs/data/untamedwilds/loot_table/entities/aardvark.json
kubejs/data/untamedwilds/loot_table/entities/bison.json
kubejs/data/untamedwilds/loot_table/entities/boar.json
kubejs/data/untamedwilds/loot_table/entities/camel.json
kubejs/data/untamedwilds/loot_table/entities/catfish.json
kubejs/data/untamedwilds/loot_table/entities/terror_bird.json
kubejs/data/untamedwilds/loot_table/entities/trevally.json
kubejs/data/untamedwilds/loot_table/entities/wildebeest.json
kubejs/data/untamedwilds/recipe/heating/food_bear_cooked.json
kubejs/data/untamedwilds/recipe/heating/food_pachyderm_cooked.json
kubejs/data/untamedwilds/recipe/heating/food_turtle_cooked.json
kubejs/data/untamedwilds/recipe/items/food_pemmican.json
kubejs/data/untamedwilds/recipe/items/food_soup_turtle.json
kubejs/data/untamedwilds/tfc/food/food_bear_cooked.json
kubejs/data/untamedwilds/tfc/food/food_bear_raw.json
kubejs/data/untamedwilds/tfc/food/food_pachyderm_cooked.json
kubejs/data/untamedwilds/tfc/food/food_pachyderm_raw.json
kubejs/data/untamedwilds/tfc/food/food_pemmican.json
kubejs/data/untamedwilds/tfc/food/food_turtle_cooked.json
kubejs/data/untamedwilds/tfc/food/food_turtle_raw.json
kubejs/data/untamedwilds/tfc/food/food_turtle_soup.json
kubejs/server_scripts/event/firmapost.js
kubejs/server_scripts/recipes/freeze_staff.js
kubejs/server_scripts/recipes/handson_fishing.js
kubejs/server_scripts/recipes/westernpump.js
```

客户端资源：

```text
kubejs/assets/firmapost/lang/en_us.json
kubejs/assets/firmapost/lang/es_es.json
kubejs/assets/firmapost/lang/ru_ru.json
kubejs/assets/firmapost/lang/zh_cn.json
kubejs/assets/freeze_staff/lang/en_us.json
kubejs/assets/freeze_staff/lang/es_es.json
kubejs/assets/freeze_staff/lang/ru_ru.json
kubejs/assets/freeze_staff/lang/zh_cn.json
kubejs/assets/tfc_scales/lang/es_es.json
kubejs/assets/tfc_scales/lang/zh_cn.json
```

### 待用户拍板

1. 拾样自动标点建议可选，地形定位可留；硬核服若拒自动记矿点，移出客户端发行清单需授权。定位器与冻结杖建议仅管理，若双人权限测试不通过，先暂停整套上线，是否随包发布再定。
2. 旧井有值但无实体油体、旧档未生成海岸不足时，选拓展新区、保留历史区，还是另做存量迁移；不要自动清数据。若不希望从虚拟油田变成实体采空，应单独决定地下油藏去留。
3. UW 是否要显式开放少数 TFC 栖息地、是否保留尸体错工具收益、蓝图自动品质与淡季钓鱼，均以隔离服统计决定。邮政当前折中为信件和最多六份单件文档；可改纯信件，不建议开放货运。

### 已做的静态验证与实机清单（均未实机执行）

按预研 §4，JDK 21、Gradle 9.6.0 `clean build --console=plain` 成功，5 项执行、`test NO-SOURCE`，旧便携引擎有弃用提示；编译目标 NeoForge 21.1.152，快照 21.1.268。检查产物 CRC、版本、无嵌套 JAR、30 个 Mixin 类、两个目标签名及 `playToServer` 六处调用描述符。主仓增改 JSON 无 BOM 可解析，TOML `tomllib`、4 份 JS `node --check`、`git diff --check`，逐项打印核实 24 个删除/覆盖/定向输入目标确在 JAR，另 9 条加热为新 ID。核对新标签成员、叶方块 loot、群系、语言占位符，算术验证满额分切上下界；Node 模拟 80 组邮寄物品/数量/已有禁令组合，非实际插件测试。`tools/check-pack-mods-c.py`、`tools/check-pack-harness.py ../staging-mods/create-animal-harness-0.2.0.jar` 均过（45 SNBT、755 任务、763 依赖、1943 四语在用键），未改校验器。

1. 单机、双人隔离专服各冷启新档及旧档副本；确认 Ballast 依赖、owo 选择、Mixin、各脚本及 FirmaPost 插件已加载，查缺失注册/空标签/配方/错误数、重载、四语、EMI/JEI。非 OP、2 级、3 级及开屏后撤权分别测查询权限、旧杖、转交、冻结、重启、单独解冻与延迟 tick；邻车、绳连车不得受影响。只用无货测试载具。
2. 用两种工业铜板各合一次加油机并以 TFC 锻板作负例，测拉断和 C1 双端油量。天平测 10/20/30、总量 100、铜锡及含锡铅青铜、未知物。相同种子比较旧井、旧海岸、新四群系及内陆，定位真实油块高度；比较扫描值和管底接触、断油、跨区卸载和重启前后实抽液量，不以扫描值推算守恒。箱取矿样与现场拾取各一次。
3. 正常击杀/捕食/幼体/错刀/双人同点及中途重登，分别核死亡、各阶段、全分切、骨皮脂总量、腐败日期和熟制；有鞍箱的驴和已套牛牦牛测队伍解绑与装备守恒。固定面积比较本土和 UW 数量。验秋季 AFC 采集、松果替代入口；普通/专用刀核格数、损耗、回熔。淡盐水、淡旺季、小饵与强钩大饵，验证上限 4、旧竿不丢。
4. 手打、换人、错目标、低级砧、冷坯、纸耗、复制、杵锤耐久及品质与原生对照。邮寄信件和单文档，拒绝堆叠、背包、矿物、整车；量 100 格约 1400 tick，满箱/队列/卸载/重登/跨维分别核消耗和到账，复查 F121，不复用旧存档直接试验。
5. C3 续批后逐条实做首件与关键前置，测里程/配重、站台排队和地图权限、相机与声音、索道跨区、重锚、背罐与软管余液、传动断开与重连、转向架卸载、实体跟踪、对接帧时间。若复制、丢失、越权、注入失败或错误显著增加，停止并整套回滚，保留日志和复现步骤。
