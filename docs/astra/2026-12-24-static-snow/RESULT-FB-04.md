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
