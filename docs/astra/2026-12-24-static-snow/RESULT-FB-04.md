# FB-04 · Discord D01–D29

起点 `b771b12`，仅 `astra/static-snow-20261224`。按[当前实例清单](context/environment/CURRENT-ENVIRONMENT.json)（1.21.1、NeoForge 21.1.268、262 个顶层包、TFC 4.2.16、Create 6.0.10、KubeJS 2101.7.2-build.381）审查。[历史反馈](context/feedback/1.1.0-discord-astra.md)和[英文原文](context/feedback/discord-feedback-assets/)给出复现线索，不证明该实例或官服仍有、或已经修好相同问题。仓库配置不全是本地最新副本；服务端生效值要单独取证。

- 对照 [F 表](context/feedback/1.1.0-feedback.md)，先在 `7843fd6` 建 D→F 关联。[台账](ledger/feedback-ledger.json)只改 D。关联表示有共同的具体材料、任务、设备或核对路径，**不自动等于同一根因**。先前已处理的部分不再打补丁。
- 下文的“改”均指分支静态修改。未同步到实例或官服，未验收整包冷启动、旧档、客户端或联机。实测先备份，用实例副本、同构隔离服，不把旧官服当同版本对照。对外只给脱敏摘要。

## D01

**跨维保护部分修正 `593c567`；航行越界窒息未证实修复，须联机复现。** 9 月回复没有对应构建号。要区分四层：

1. [World Border 6.0](https://modrinth.com/mod/world-border/version/R3jNUpbW)（[源码](https://github.com/Serilum/World-Border/tree/734ba00e4c459e81e96812a9c47c438fea3a8ddc/Common/src/main/java/com/serilum/worldborder)及同哈希发行包）和 Collective 9.7：[仓库旧键](../../../config/worldborder.json5)关闭主世界自定义边界和循环，回推 10。`ConfigHandler` 注册 `Util.addOldBorderSettings`，没有 `borders` 时按开关迁移，预期仅下界 X ±5000 / Z ±2500、末地两轴 ±5000。**不是**主世界 ±5000，也不把新版默认当实测。`BorderEvent` 按维度表执行；非下界优先找表面、下方为空则退到当前 Y，`teleportInside` 会卸乘。核对两端迁移后 `config/worldborder.json5` 的 `borders`、`shouldLoopToOppositeBorder`，不强开第二个绕行器。
2. [worldborder.js](../../../kubejs/server_scripts/event/worldborder.js) 仅在原版直径仍约 59999968 时设中心 0,0、直径 84000；旧档实读中心和直径。原版边界不是携船绕行。
3. [Eratosthenes 4.0.1](https://github.com/trygve55/tfc_eratosthenes/blob/43ee1096a16ce68ac03191d7ab2746bd5dcfcfa5/src/main/java/net/trygve55/eratosthenes/PlayerEventHandler.java) `EntityTickEvent.Pre`：服务端主世界、TFC 生成器、`crossing180MeridianTeleport` 开启时才走。设 **H** 为当前纬度半周长，**G** 为宽限距离（默认 40）。非极区每 23 tick 检查，`H+G < |x| ≤ H+2G` 向对侧传，根载具与乘客先分离再尝试重骑，保留各自 Y、Z，**没有检查目标碰撞**；更远直接同侧回推。南北极区是推回，不是对侧绕行。[Real World 4.2.3](https://modrinth.com/mod/tfc-real-world/version/LWkWg2Yq) 配置 `DEFAULT:FULL_EQUAL_EARTH`、40000/20000；[Eratosthenes common](../../../config/tfc_eratosthenes-common.toml) 写 CRASTER，不能代替世界实际投影。需 `config/tfc_eratosthenes-server.toml`、存档 `serverconfig/tfc_eratosthenes-server.toml`（若有）、生成器和启动日志 `Half meridian set to ...`，按纬度定 H，不能固定用 X=39900。此直接 `teleportTo(x,y,z)` 不经跨维事件；不加每 tick 猜测/二次搬船逻辑。
4. [跨维回程脚本](../../../kubejs/server_scripts/event/eratosthenes_portal_clamp.js) 独立存在静态缺陷。NeoForge `EntityTravelToDimensionEvent.getDimension()` 是 ResourceKey；KJS `LevelKJS.getDimension()` 已是 ResourceLocation，不能再 `.location()`；`UtilsWrapper` 无 `getServer()`。改从 ServerPlayer 取服，用 `getStringUuid/getYaw/getPitch` 映射及 `teleportToLevel`，同 UUID 同步重入保护、finally 释放。保留原 8:1 / 1:1 预测与 ±19500 **保护阈值**，不改有效范围。超限才加载目标列，查 `WORLD_SURFACE`、原版边界、建筑高度、脚/头两格和脚下熔岩，找不到则取消并给四语提示，不再从 Y=260 扫描或盲落 Y=80。只处理玩家返回，不是水面安全、所有地块危害或载具保障。

**隔离服矩阵**：新档/旧档副本，先管理员勘查再两客户端（驾驶者+观察/乘客）。东西两边 × 赤道/中纬 × 水到水/水到高岸/陆到陆 × 步行或游泳/单人船/双人船，含冷区块和已加载；分别越过 G、2G。南北两边测陆地、水面/船及极区回推；另测原版四边和启用自定义边界的维度。跨维另测下界 ±2437.5 内外、其它维度 ±19500 内外、山顶高于 260、无落点、管理员小边界、正常短程与重复返回。按 tick 记维度、坐标、H/G、碰撞箱/脚头方块、乘客/船标识与速度、氧气/伤害源、是否反跳及重登结果。判据为只触发预期路径一次、无卡墙/窒息、船乘员不丢不重、正常回程不干预；不符保留首次前后记录并停测。

## D02

**独立问题，缺证，不改实体数据。** [TFCHorse](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/entities/livestock/horse/TFCHorse.java) 存取调用父类；1.21.1 `AbstractHorse` 从 `SaddleItem` 恢复时检查 `Items.SADDLE`。`Leashable` 分围栏结坐标与持有者 UUID，后者未恢复且实体 tickCount >100 可掉绳，不能解释装备一起消失。[马配置](../../../config/tfc-server.toml)主要是熟悉度、生长和繁育；AstikorCarts Redux / TFCAstikorCarts 1.2.4 看拉车、载客、断距；Towed 1.2.0 `max_ropes_per_entity=2` 管牵引绳。Carry On 禁搬绳结，不是卸载修复。未找到卸载删鞍脚本；[定时清理](../../../kubejs/server_scripts/cleaner_360.js)仅清地面物品。

先补 `horse chairs` 实物、马和绳结 ID。`tfc:horse` / 原版马、原版鞍 / 报告装备、拴栏同区块 / 跨区块 / 玩家持绳 / 另测挂车，各对照原地等候、卸载再加载、重登和停服重启。清理时点前后分别记同一实体 UUID 的 `leash`、`SaddleItem`、身体装备、乘客、绳结、物品实体与两端 GUI；区分掉出再清理、重载不认和客户端不同步。没有对应记录不归责某模组。

## D03

**静态补齐 `2715a35`，待整包加载与风扇实测。** TFC 4.2.16 `#tfc:ore_deposits` 是四矿 × 21 岩性；并非 [Create 脚本](../../../kubejs/server_scripts/recipes/create/create.js) 的 `#c:gravels`（普通砂砾 → 燧石、10% 小褐铁矿），也不是 F111 全部石材兼容问题。TFC 的 `data/tfc/tfc/deposit/` 供淘盘/溜槽查战利品表。TFC Ore Washing 1.1.7 及[包内脚本](../../../kubejs/server_scripts/recipes/tfc/tfcorewashing.js) 已有小矿压制、Rocky Chunks 再洗、净矿块粉碎成脏矿粉及矿粉水洗，不提供这一步。检查通用、Create、TFC 删除和脏粉重建规则，不恢复被删的序列压制。

[四个配方](../../../kubejs/data/kubejs/recipe/splashing/gravel_deposit) `kubejs:splashing/gravel_deposit/<矿种>` 各只用一个[物品标签](../../../kubejs/data/kubejs/tags/item/gravel_deposits) `#kubejs:gravel_deposits/<矿种>`，按 [Create 6.0.10](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/main/java/com/simibubi/create/content/kinetics/fan/processing/SplashingRecipe.java) `ingredients[].tag`、`results[].id/count`，不扩大全局砂砾标签。

| 输入 `tfc:deposit/<矿种>/<岩性>` | 首洗唯一产物（各 1） | 再洗主产物（各 1） |
|---|---|---|
| native_copper | `tfcorewashing:rocky_chunks_copper` | `tfcorewashing:chunks_copper` |
| cassiterite | `tfcorewashing:rocky_chunks_cassiterite` | `tfcorewashing:chunks_cassiterite` |
| native_silver | `tfcorewashing:rocky_chunks_silver` | `tfcorewashing:chunks_silver` |
| native_gold | `tfcorewashing:rocky_chunks_gold` | `tfcorewashing:chunks_gold` |

首洗不附送小矿或副产物。TFC 花岗岩样本的 alternatives 首项 50% 小矿，包内每小矿压 2 多石矿块；1 块是保守的单步量，不是照搬溜槽概率。**次洗**已有同 ID 两份来源：[仓库数据](../../../kubejs/data/tfcorewashing/recipe/rocky_chunks/splashing)有 60% 安山岩、30% 白云岩、0.1% 蛋白石；发行包另有 15% `dirty_pile_*`。隔离探针包序中后者胜出，四种主产物一致；整包须查实际优先级，不为次洗另加配方。实测 JEI/EMI 逐种查 ID，分开收集两次水洗，换岩性与普通砂砾反测；与 D07 掉落物分测。

## D04

**有多套温度，未认定“最高温倒不出”已修；保留数据，待测。** [TFC+IE 2.2.0](https://modrinth.com/mod/tfc-ie-crossover/version/HvvVI1ak) 原生铝为 1740°C，[流体热定义](../../../kubejs/data/tfc_ie_addon/tfc/fluid_heat/aluminum.json)与[锭回熔](../../../kubejs/data/tfc_ie_addon/recipe/heating/ingots/aluminum.json)覆盖为 **1550°C**，普通铝是 `tfc_ie_addon:metal/aluminum`，比热 0.0042857146。锭/铝土矿原生物品热容 1.4285715/0.5714286，1044/1392 是锻、焊温度。矿料脚本另有 [650 常量](../../../kubejs/server_scripts/const/tfc.js)，如矿团/压块产液 20/80 mB；能生成流体不等于达到流动温度。另查 `tfc_alloy_ext:metal/inferior_aluminum`（1653°C），不要混用。

- [CrucibleInventory.isMolten](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/blockentities/CrucibleBlockEntity.java) 对有热定义的液体要求 **严格大于** 熔点，物品加热配方及 `Mold.isMolten` 是 ≥。没看到另设 1550 的坩埚/铸造硬顶。TFC `HeatCapability.targetDeviceTemp` 风箱最多加 min(600, 基温/2)，雨减 300；原生木炭 1350、附属焦炭 1550，干燥充分鼓风理论目标 1950/2150，不是实测坩埚读数。查实际加载的温度文件，不能拿温色或任务字样代替。
- 隔离服干燥、有/无持续风箱，分别一锭和五矿团凑 100 mB，查坩埚实际液名、余量及 1549/1550/1551°C 附近和稳定高温的读数。空普通、耐火锭模各测，`#tfc:usable_in_ingot_mold` 引 `#tfc:molten_metals`，附属已加普通铝。满 100 mB 冷却应得 `immersiveengineering:ingot_aluminum`。若不流，分查原生 1740 是否压过覆盖、劣质成分、输出槽、残液和 D06 步长；不凭 650 常量统一降温。

## D05

**黄铜与 F032 同题，前序只做特定工业板输入；回熔与 F049 关联。维持分材，不改全局标签。**

TFC 原生锭、镐/斧及头为铸铁；[Alloy Extension](https://modrinth.com/mod/tfc-alloy-extension/version/cCQwW1AJ)（文件名 0.1.0-beta，声明 0.0.1）有同路径资源。下表为 `data/tfc/recipe/heating/metal/<形态>/wrought_iron.json` 的覆盖候选（1535°C），并非断言当前服的包序：

| 形态 | 来源 | 液体 mB |
|---|---|---|
| `ingot` | Alloy Extension 同 ID 覆盖 | `tfc:metal/wrought_iron` × 100 |
| `double_ingot` | Alloy Extension 同 ID 覆盖 | `tfc:metal/wrought_iron` × 200 |
| `pickaxe` | TFC | `tfc:metal/cast_iron` × 100（按耐久折算） |
| `pickaxe_head` | Alloy Extension 同 ID 覆盖 | `tfc:metal/wrought_iron` × 100 |
| `axe` | TFC | `tfc:metal/cast_iron` × 100（按耐久折算） |
| `axe_head` | Alloy Extension 同 ID 覆盖 | `tfc:metal/wrought_iron` × 100 |
| `chestplate` | Alloy Extension 同 ID 覆盖 | `tfc:metal/wrought_iron` × 800（按耐久折算） |

- `tfc_aeronautics:alloy/andesite_alloy` 要 95–98% `tfc_aeronautics:molten_magmatite` + 2–5% `tfc:metal/cast_iron`，不是通用铁标签。100 mB 普通/耐火模出 1 合金。锻铁余液另有 100 mB 两种锭模回铸锻铁路线（TFC 与扩展发布数据均有）；余量不足先分存/同液补足，另见 D06。[扩展配置](../../../config/tfc_alloy_ext-server.toml) `enableIronInferiorSystem=false`，不能指望混液自动转铸铁。先在干净坩埚分别回熔上表新件及半耐久工具，记录配方来源、流体及 mB；再对比两种铁 95:5，验回铸及搅拌，成本见 D20。若决定兼容，只评审局部合金路线，不把所有锻铁回熔改为铸铁。
- [OEI 1.0.10 配置](../../../config/oei/common.json) 开 Lite、关 Deeper_Replace；[统一表](../../../kubejs/data/oei/replacements/tfc_unification.json) 有锻铁锭/块等替换目标，未见黄铜或安山合金条目。例如 `minecraft:iron_ingot` → `tfc:metal/ingot/wrought_iron`，物品替换不能说明两种铁液通用。
- [9 月 18 日原文](context/feedback/discord-feedback-assets/discord-sep12-27.txt) 两处都写 Create brass，需截图与机器 ID。两种锭原生都入 `#c:ingots/brass`；若指 `create:crafting/kinetics/smart_chute`，原方要 `#c:plates/brass`（Create 加 `create:brass_sheet`）、溜槽、电子管，**不是锭**。本包锭粒互换指定 TFC 锭 ↔ 9 Create 黄铜粒，存在有意删除。用两种锭分别测标签输入/拆粒，板和薄板分别测智能溜槽，记录 OEI 替换前后 ID、最终配方与实耗；不泛化触媒，不回退 F032。

## D06

**发现静态步长风险，未改倍率，不能解释全部残量。** TFC `Mold.isMolten` 要模内实温 ≥ 对应流体熔点，`IMold.drain` 拒绝冷模。[坩埚](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/blockentities/CrucibleBlockEntity.java) 加热输入格；`FluidHelpers.transferExact` 只有源和目标模拟转移量都等于请求量才执行。普通/快速倒入间隔配置 4/1 tick。当前扩展 `CruciblePourSpeedMixin` 重定向输入 transferExact 和输出 drain，`pourSpeedMultiplier=4` 将 1 mB 请求变成 4；没有发现仓库 JS 操作这段转移。

- 若该重定向生效，即使模已熔、坩埚有空间，**2 mB 无法一次给 4，14 可能剩 2；84 能整除 4**，后者须另查。反向 `Helpers.mergeOutputFluidIntoSlot` 先实际填，再按余量决定扣源，尤其要查接收空间仅 1–3 mB 时两侧总量。不要脚本清空或生成补偿金属。
- 只在备份副本比默认 4 与倍率 1（不是已发布更改）。铜/铝、普通/耐火锭模，0、2、14、84、100 mB，冷态、刚达熔点、热态，空坩埚/同液有余量/将满，输入回热和输出补满分测。逐步记两侧量、温度、残液、冷却取锭、重登，合计守恒且热模可排空才算通过。若仅 1 可行，评审全局降速的代价；检查点未启用新修复。

## D07

**独立，待复现。** [SluiceBlockEntity](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/blockentities/SluiceBlockEntity.java) 在水路完整时每 20 tick 收物，按 `sluiceTicks=100` 周期消耗并在出水口生成物品实体。以 `tfcorewashing:dirty_dust_copper` 为例，发行包 `tfc/deposit/dirty_dust/copper.json` 指向 `tfcorewashing:deposit/dirty_dust/copper`，并非看到 `tfc:sluicing/deposits/...` 文件就一定会走它。核对实际输入与选中表，不用 F048 的白沙概率代替。相同批量，出口空箱无吸取/漏斗接空箱，立即和延时清点，记录入槽、产出 tick、流向、实体 Age/寿命、卸载、满箱及清理广播。[清理脚本](../../../kubejs/server_scripts/cleaner_360.js) 每 144000 tick 清已加载的物品实体（F097 记录），仅是对照，不认定为根因。

## D08

**独立，缺同刻采样。** 9 月 23 日只有请求重启，不归并 F122、雪或截图中的碰撞/坍塌。补服务器、时区、版本、人数、视距、加载区块、活动和天气；隔离服同人数分别空闲/复现/恢复各 120 秒，用 spark 1.10.124 对齐 TPS、MSPT 中位和 P95、主线程热点、GC，另记两客户端 RTT/帧时间。同刻主线程持续超 50 ms 才沿超预算路径追，只有客户端卡则分查网络/渲染。

## D09

**独立，证据不足。** `SINYTRA CONNECTOR IS PRESENT!` 只是提示，缺约 10 KB 的 `message.txt`。快照文件 `connector-2.0.0-beta.17+1.21.1-full.jar`，历史能进游戏不证明该崩溃已修。补原始构建、触发步骤、首个异常和完整因果链及同刻脱敏日志，在同版副本复现后再隔离相关 Fabric 附属，不凭横幅移除 Connector。

## D10

**当前脚本已替换，不重复改。** [Create 原方](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/generated/resources/data/create/recipe/crafting/kinetics/goggles.json) `create:crafting/kinetics/goggles` 有两个 `#c:glass_blocks`，本包 [create.js](../../../kubejs/server_scripts/recipes/create/create.js) 已对该 ID 换 `tfc:lens`，保留 `#c:strings`、`#c:plates/gold`。TFC `glassworking/lens`：`tfc:silica_glass_batch` 吹→拉伸→滚→锯，1 透镜。实做两次，查 JEI/EMI 最终两个镜片位、出 1 护目镜及重登，不能只凭 4.1.23r 回复验收。

## D11

**复核 [FB-03](RESULT-FB-03.md#d11) `bd74e1f`，无二次修改。** `27E7D972AE5F15B2`、`35EDA0570B25B5B7` 已检查 `c:glass_blocks/cheap`；`77D3DFE790706C4E` 接受山羊毛皮外套或羊毛上衣，`08C79C6017BF4193` 有羊毛布替代。F016 是吹制配方冲突，不是同一任务谓词。沿用黄沙橙玻璃、玻璃板反测、两套衣物与旧队伍领奖测试。

## D12

**沿用 FB-03 缺证。** [Feytey 9 月 24 日 16:07](context/feedback/discord-feedback-assets/discord-sep12-27.txt#L92) 的四图仍为占位。要原图、两项任务/工具 ID、来源、前置和队伍进度，不猜测、不改判定。

## D13

**已定位，检查点未实施矿脉翻译。** [Create Ore Excavation 1.6.8](https://modrinth.com/mod/create-ore-excavation/version/tivxiPTo) `item.createoreexcavation.vein_finder`、`tooltip.coe.vein_finder.filtered` 已有中英俄西，聊天用 `chat.coe.veinFinder.*`；不能靠重写探矿杖物品名解决。包内 `create.js` 的 `oreVeins` 循环 `vein(Text.of(name), icon)` 和远古残骸、石英两个单独调用都传中文常量。后续应将这些功能性名称改传翻译组件，按 `create:vein/<id>` 对应一组四语键，不改配方 ID、顺序、盐值、放置或产出。核对杖聊天、图鉴和配方页，原图缺失时不把所有中文专名、装饰强行重译。

## D14

**维持机制，采纳使用指引。** [Create SawBlockEntity](https://github.com/Creators-of-Create/Create/blob/mc1.21.1-6.0.10/src/main/java/com/simibubi/create/content/kinetics/saw/SawBlockEntity.java) 保存 `RecipeIndex`，按 `outputMatchesFilter` 和输入筛选；无过滤多结果时不能依赖首轮。把目标轴杆直接放进锯的过滤槽，或放只允许轴杆的 List Filter，勿放输入材料，不必拆锯。对照无过滤/两种过滤，连续投同料、卸载重进再投；若锁定后仍错，补输入与命中的两个配方 ID。不改过滤逻辑。

## D15

**原物品不明，未见所查鲜果静态错分。** TFC 4.2.16 `data/c/tags/item/foods/fruit.json` 有 `tfc:food/` 下 blackberry、blueberry、bunchberry、cloudberry、cranberry、elderberry、gooseberry、raspberry、snowberry、strawberry、wintergreen_berry，`data/tfc/tfc/food/` 各给 fruit 0.8–1.1。`#tfc:foods/jam` 食物定义 fruit 0.8，FirmaLife `toast_with_jam` fruit 0.75 + grain 1。不能外推到所有加工物。补灌木掉落 ID、界面、营养组件和运行时标签，用同一角色分别测鲜果、果酱及制品的实际变化；不碰腐败匹配和 F131。

## D16

**两项独立待测，不调热容或扩容。** TFC `item_heat/native_copper` 单份热容 1.1428572，TFC Ore Washing `item_heat/pellet_briquet/copper` 矿团与压块同为 2.857；`HeatCapability.addTemp` 升温项与热容成反比。单件差约 2.5 倍有数据依据，不代表同量金属耗时。包内普通铜矿、铜矿团各 20 mB，压块 80 mB。固定初温、炉温和风箱，分别测单件及 4 普通矿/4 矿团/1 压块到同温与出液的 tick，记录容器和装载方式。

[VesselItem](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/items/VesselItem.java) 小陶罐 4 格，每格上限 16，另受实际堆叠和体积限制；[配置](../../../config/tfc-server.toml) ≤ SMALL、液体 3000 mB。`tfc_aeronautics:powder/magmatite` 每份 5 mB、1250°C，95 mB 要 19 份，至少两格，另需 5 mB 铸铁来源。先核物品大小与是否有可达温的适量铁料，再分 16+3、单独铁料检验；不要把液体容量等同于能塞入的固体或保证陶罐能熔铁。与 F041 压制冲突分开。

## D17

**延期换光影。** 与 F099 都涉及 Bliss 夜景，9 月转发只有图片占位，不能认定为同一星点故障或 F052 编译报错。保留现状；补 GPU、驱动、光影版本及预设，同坐标/时刻/天气拍无光影、Bliss 和玩家已有的 Complementary，干湿地表、夜间曝光与远景开关分列。

## D18

**延期改色及调音。** 裸枝与秋叶发绿未锁定资源包；当前有 Roxy 和 Ecliptic Seasons Voxy Compact 0.2.14-alpha-v3-2。固定树种、季节、光照，原/现资源包交叉测近景、旧 LOD 和新建副本重建后的 LOD。Cacophony 0.1.0 独立收地点、声源、频次及静区录音；没有具体样本不改季节或音效设置。

## D19

**维持现状并补文档。** 环境清单有 `voxy-0.2.16-beta+1.21.11.jar`、Roxy 0.4.2.1、LOD Server Support 0.14.0+1.21.1；[Voxy](../../../config/voxy-config.json) `enabled=true`、[Roxy](../../../config/roxy-compat.json) `tfc=true`，与[交接记录](context/HANDOFF-KIMI-20261223.md)一致。客户端默认开启，不是仅服务端，也不是旧反馈中的关闭。先确认本地文件版本、开关与加载日志，再对同一路线开关 LOD 查巨块；F052 冷启动、F105 导入命令分测。暂不叠加 Distant Horizons；分发先核作者渠道、许可和哈希，不推荐旧聊天转发包。

## D20

**延期调成本。** 按 [create.js](../../../kubejs/server_scripts/recipes/create/create.js) 与 Create 6.0.10 `mixing/andesite_alloy{,_from_zinc}`，对齐 **1 个成品**：

| 路线 | 金属成本 | 其它输入/步骤 |
|---|---|---|
| 搅拌 | 铁粒或锌粒 1，即 1/9 锭 ≈ 11.11 mB 等价 | 安山岩石子 1，需要搅拌机；不是每次吃一整锭 |
| 手工 | 铁粒 2，约 22.22 mB 等价 | 每 2 个用 4 石子、4 铁粒、1 石英，锌手工禁用 |
| 坩埚 | 铸铁液理论 2–5 mB（95+5 是一组可核算的量） | 岩浆岩料液 95–98 mB，制粉、熔化、配比、浇模、处理余液，见 D05 |

一锭拆 9 粒，搅拌每份铁耗是 5 mB 参照的约 2.22 倍；同一粒若出 2 个降为约 5.56 mB/个。粉替粒需先确定粉种、单份回熔量、加工损耗及是否绕过锻铁，不能按名称直接等价。不改产量或铁液兼容。

## D21

**延期放宽锤级。** `create:sequenced_assembly/wrought_iron` 3 轮、`steel` 5 轮，均锤—压—锤，分别指定锻铁锤和钢锤，脚本均 `.keepHeldItem()`。若采纳只向低阶增加钢锤，不能反向放低钢线。先测两锤 × 两条线、循环传送带重进和每轮耐久，避免无意改磨损。

## D22

**延期燃料分级，采纳记录数值温度的建议。** D04 给出供热公式；钢/红蓝钢脚本熔温 1540°C，木炭有风箱理论可达。F030 已补焦炭块入炉，不是改成必需。暂不要求彩钢前用焦炭，也不把钛改成焦炭门槛。先记录钛实际配方、IE 电弧炉与木炭炉产能、煤耗和多人可再生供应，另核客户端数值显示方式；未改热源/UI。

## D23

**延期风扇降温，采纳农田对照测试。** 当前已有 Cold Sweat 2.4.5、Create Cold Sweat 1.1.2，不能把风扇加工等同于降低体感。固定锻炉、距离、风向记录体感；飞艇作物以 F057 地面同土为对照，与组装停驻、飞行三组比较，同气候/时段对照自然降雨和定量灌溉，记根部湿度、方块坐标、长势与重载。温室/园艺玻璃罩是另一套路径，不证明载具补水正常。

## D24

**延期 Boat Sprint PURE 与 Simple Voice Chat。** 当前顶层包未列这两项。先过 D01 高速跨界、多乘员同步和区块加载测试；语音另需服务端端口、峰值带宽及管理政策。私服选择不转成全包依赖。

## D25

**延期仓储和扩林。** 已有 Functional Storage 1.5.8、Create 物流及精妙背包；Tom’s 与 TFC 兼容附属需先测阶段、腐败组件、跨区块库存和多人负载。旧维护回复指出 Regrowing Forests 默认扩散过快；先测树种、树苗掉率、限速试验林的扩散和 MSPT。遗留配置不能当安装证据。

## D26

**截图频道已采纳；MapFrontiers 延期。** [历史记录](context/feedback/1.1.0-discord-astra.md)确认频道已建，不需要仓库操作。当前有 JourneyMap 6.0.11、JM Shared Maps 1.8、FTB Chunks；先界定私人/队伍/公开标区、权限、配额和撤销，不默认全服共享。

## D27

**维持现状并补文档。** 清单是 [TFCR 定制高炉 2.0.0](https://github.com/GranniXXie/tfcbetterbf-TFCR/releases/tag/1.21.1-2.0.0-TFCR)，并非仅比较原版 TFC 版本。[F045](RESULT-FB-02.md#f045) 已处理保温板热容，`tfc:heating/insulation` 回收 600 mB 铸铁；F064 已区分 20 板任务和实际结构成本，保温板另列可选。删除前须盘点配方/任务、旧档结构、方块与库存并设计迁移，不在正式存档试删。

## D28

**维持奶酪布消耗并补文档；进食动画延期。** [FirmaLife 3.0.16](https://github.com/eerussianguy/firmalife/blob/v3.0.16/src/generated/resources/data/firmalife/recipe/barrel_sealed/food/mozzarella.json) 密封 1000 mB `tfc:milk_vinegar` + 1 `firmalife:cheesecloth`，duration 1000，产 1 马苏里拉，未见返布字段。实测封桶/开桶和自动取出总量，回收与洗布成本要另决，不套用 F005/F006 的工作台返桶。动画附属需与现有森罗料理、第一人称渲染及食物组件单独验兼容。

## D29

**采纳启动器取证，延期归因。** 原文说重建的是独立旧 3.1.2 profile，存档仍在 4.1。备份后记录 CurseForge 版本、实例根路径、旧 profile 标识、同步/自启动、重建前后时间戳及脱敏日志，比较仅重开启动器与重启系统。不删存档、不改旧 manifest。

## 验证与交接

- **台账**：`count=len(items)=160`，F001–F131、D01–D29 唯一。对照起点，131 条 F 完全未改，D11/D12 复核保留原状态与实现记录。29 节与证据路径逐一核对，无新增 `test_passed`。
- **检查点范围**：游戏文件仅 D01 跨维保护与两条四语消息、D03 四标签四配方；D04–D29 为取证、复核或建议。D13 矿脉翻译未提交，D06 未改倒液速度，D01 同维落点没有修复声明。保留全部把手解禁、F131 和前序修复，未开其它批次。
- 静态检查：严格 JSON、10 份相关 TOML、旧 World Border JSON5 去行注释解析、10 个相关 JS `node --check`。四语新增键一致；D01 用 Node 模拟 15 例（包括判界、山顶、无净空、重入和异常释放）。D03 对照 77 个同 SHA-256 顶层包样本及仓库数据，另参照 Wooden Cog 1.2.18 TFCR 公开包（不是本机重编件）；检查输入、标签、路径、ID、产物与删除规则。不是全 262 包冲突证明。
- **隔离类/数据验证，不是游戏验收**：NeoForge 21.1.268 `forgejunitdev`，9 个同哈希顶层样本（TFC、Patchouli、KubeJS、Rhino、KubeJS TFC/Create、Create、TFC Ore Washing、Create Ore Excavation）。D01 选择性加载脚本并检查 Rhino 映射、事件目标键和 BlockPos；未触发真实玩家传送。D03 用 `TagLoader`、`Recipe.CODEC`、`SplashingRecipe.matches` 对 7489 项注册表逐项比对（跳过空气），84 项各中一次，普通砂砾排除，检查 4 个唯一主产物、数量、概率与下游。探针完成，选载 KJS 脚本 0 错误；隔离环境另有 `RuntimeDistCleaner` 尝试在 DEDICATED_SERVER 加载客户端 `Button` 的 ERROR，未归因，不称启动日志干净。
- 同步前备份。冷启动复核脚本、配方与标签错误、实际数据包优先级和四语显示，再跑对应小节的单人/联机矩阵；只有实测证据才能更改通过状态。
