# CREATE-FPS-SPARK · F132：跑进机械动力机器密集区时严重掉帧

**只改抽屉面板的客户端显示距离，16 → 10 格。** 玩家 [1.0.0 的 sparkc](https://spark.lucko.me/Z5kGP8SMpI) 中，最大的单个方块实体渲染器是 Functional Storage 抽屉，不是 Create 机器逻辑。此改动针对有抽屉墙的进厂路线，不保证在纯皮带区、贴脸看抽屉或受限于 GPU 时提帧。

状态：分支 `astra/static-snow-20261224`，基线 `c001f94`，配置提交 `f528cf97ad2c9ce8df35f03a342b5c0121162152`。**仓库静态验证通过；未写入实例、未出包、未改服、未重启验证加载、未实机测帧。** 台账用现有 `commit_shas` 记录关联提交，`committed_partial_fix` / `not_tested`，不关闭反馈。

## 打包进 1.1 的修改与本地实例同步清单

唯一需同步的游戏文件（仓库相对路径 = 实例相对路径）：[`config/functionalstorage/functionalstorage-client.toml`](../../../config/functionalstorage/functionalstorage-client.toml)，在 `[FunctionalStorageClientConfig]` 内：

```diff
- DRAWER_RENDER_RANGE = 16
+ DRAWER_RENDER_RANGE = 10
```

- 整合包维护者：退出客户端，在 `instance-backups/` 留时间戳备份及哈希，向 `tfcr211` **副本**同步上面这一个文件（有定制值则仅合并该键），再打入 1.1 客户端。不要把证据快照拷回去。没有游戏 JSON、KubeJS、服务端或 JAR 补丁。`# Default: 16` 是上游默认值注释；厚度 `0.125`、`functionalstorage-common.toml` 的容量、存储与合成规则不动。
- 新安装要实际带上该文件才有新默认值。**Git 提交、更新服务器、重新进服均不会替存量玩家改本机配置。** 抽屉显示、`liubai-client.toml`、`create-client.toml`、`flywheel-client.toml`、`voxy-config.json` 都由玩家客户端决定。细节：两版抽屉的 `@ConfigFile` 只给出文件名，所查 Titanium 4.0.45 / 4.0.57 的 `ConfigFile.type` 默认是 `COMMON`，但这个键由客户端渲染器消费；NeoForge `ConfigSync.syncConfigs()` 下发的是 `SERVER`，不是这种本机公共配置或 `CLIENT`。勿放到存档 `serverconfig/` 指望同步。

## 给存量玩家 / 1.0.0 反馈玩家的手动指引

1. 完全退出游戏，打开启动器里**正在玩的版本的游戏目录**（隔离实例是 `.minecraft/versions/<实例名>/`，1.1 工作实例名为 `tfcr211`），备份 `config/functionalstorage/functionalstorage-client.toml`，记下原值。未生成时先用本版本启动、退出；仍无同名键则先报版本，不混拷整份 1.1 配置。
2. 在已有 `[FunctionalStorageClientConfig]` 下把 `DRAWER_RENDER_RANGE` 改成整数 `10`，只保留一行。已是 10 或更低的不必调高。保存、重启，确认未报配置修正、未被启动器还原。1.0 的 **1.5.4** 与 1.1 的 **1.5.8** 都有此键；不需要换 JAR 或换存档。
3. 走近应能读到物品、数量与已启用的升级图标；走远后面板会提前消失，抽屉方块和库存仍在。需要跨厂房读数、发现近处显示异常或实测变差：退出后恢复备份或原值（本仓库改前为 `16`），重启。请按下文回传两组数据。

## 证据复核：1.0.0 采样 ≠ 1.1 现状

正确 ID `Z5kGP8SMpI` 末尾是**大写 I**，不是小写 l。依据[原说明](context/spark-1_0-create-fps/README.md)、[聚合数据](context/spark-1_0-create-fps/spark-evidence.json)，按 [spark protobuf](https://github.com/lucko/spark/blob/master/spark-common/src/main/proto/spark/spark_sampler.proto) 在内存中复算线程树。只取线程、类/方法、时间和子引用，不存原始二进制。4 ms 间隔，30,131 节点，唯一根 30,130，其余入度全为 1；四窗 `59,976 + 60,000 + 60,000 + 16,628 = 196,604 ms`。每条路径同一统计目标首次命中就取整棵子树、不再下钻；自身 = 节点时间减所有直接子节点时间，自身之和等于总时长。JSON 的 34 项方法覆盖时间全部吻合。**下表是重叠的 inclusive，不可相加或当作可省帧时间。**

| Render thread 路径 | 1.0.0 覆盖时间 | 判断 |
| --- | ---: | --- |
| `SodiumWorldRenderer.renderBlockEntities` → `BlockEntityRenderDispatcher.render` | 53,760 ms (27.34%) → 52,628 ms | 含同名重载，不重复累计。客户端 `Level.tickBlockEntities` 8,924 ms 是另一条路径。 |
| `BaseDrawerRenderer.render` → `DrawerRenderer.renderItems` | 22,548 ms (11.47%) → 18,864 ms | `render4Slot` 15,172、`render1Slot` 3,596；另有 `renderUpgrades` 2,736 ms。末窗仅 16,628 ms，抽屉就覆盖 5,868 ms (35.29%)；没有位置数据，不能据此反推玩家距离。 |
| `ItemRenderer.render` / `renderStatic` | 23,872 / 20,148 ms | 限在抽屉子树，`renderStatic` **17,580 ms**（占全线程该方法的 87.25%），`BakedModelEncoder.writeQuadVertices` 9,036、`ItemColors.getColor` 3,408 ms。缩短显示距离能直接少走这些路径。 |
| Create 家族 `SafeBlockEntityRenderer.render` | 11,544 ms (5.87%) | `BeltRenderer.renderSafe` 4,420、`rocketnautics` 的 `HologramTableRenderer.renderSafe` 3,020 ms。不能把整个包装器都算成 Create 自身，更不是服务端机器 tick。 |
| `LevelRenderer.getLightColor` / Sable 调度重定向 | 6,124 / 4,520 ms | 重定向内 **4,512 ms** 是原 `getLightColor` 子调用，重定向自身 8 ms。不能把 2.30% 都算成 Sable 新增成本。 |
| `Window.updateDisplay` → `RenderSystem.flipFrame` | 15,448 → 15,432 ms | 后者分为 `glfwSwapBuffers` 10,440 和 `pollEvents` 4,992 ms。全线程 `glFenceSync` 自身 4,248 ms，涉及 Voxy、Sodium、Flywheel。驱动、帧率上限、垂直同步和光影需单独控制。 |

**原说明两组耗时的口径更正**（不改历史证据）：按类名前缀统计，`com.yelle233.liubai.` 的 **6,632 ms (3.37%)** 和 `dev.latvian.mods.kubejs.client.highlight.` 的 **4,408 ms (2.24%)** 是各自含下游的覆盖时间；包内类的**自身**分别是 **3,324 ms (1.69%)** 和 **4 ms**，与 JSON `extra_subtree_and_hook_metrics` 一致。后者的入口实际是 `worldRender` 下 1,632 + 2,772 ms、`clientTick` 下 4 ms。`glBindFramebuffer` 在高亮子树内就有 2,964 ms 自身耗时，不能再加到 4,408 ms 上。

仅采了 Render 线程，窗口 MSPT 中位 3.21–3.35、最大 9.69–16.41 ms，实体 80–92；没有机器服务端 tick 爆炸的证据。spark 客户端有自己的 `ClientTickEvent` 统计，这不是服务端主线程采样，也不能据此保证服务器 TPS。

[1.1 环境清单](context/environment/CURRENT-ENVIRONMENT.json)（MC 1.21.1，262 顶层 JAR、48 条内嵌记录）与本机本批涉及的 JAR 做 SHA-256 核对后，用 JDK 21 `javap -p -c/-v` 只读核对配置定义和消费点。旧实例仅用对应版本交叉核对配置键，**不是玩家机器**。

| 组件 | 1.0.0 样本 | 1.1 `tfcr211` |
| --- | --- | --- |
| NeoForge / TFC / KubeJS | 21.1.248 / 4.2.9 / build.368 | 21.1.268 / 4.2.16 / 2101.7.2-build.381 |
| Functional Storage / liubai / Sodium | 1.5.4 / 1.0.1 / 0.8.13-beta.1 | 1.5.8 / 1.0.3 / 0.8.15 |
| Create / Flywheel / createbetterfps | 6.0.10 / 1.0.6 / 1.1.4 | 6.0.10 / 1.0.6 / 1.1.6 |
| Sable / Aeronautics / Voxy | 2.0.5 / 1.3.1 / 0.2.15-beta | 2.0.7 / 1.3.3 / 0.2.16-beta（Roxy 0.4.2.1 适配） |
| Cold Sweat / tfc_coldsweat / simulatedcoasters | 2.4.2 / 2.1.2 / 0.1.5 | 2.4.5 / 2.1.3 / 已移除 |

1.0 `renderLevel` 内 `dispatchRenderStage` 18,328 ms 包含过山车 `onRenderLevelAfterBlockEntities` 批绘制/上传；1.1 预期不再有该模组的路径，不能扣掉整个阶段或把升级收益记在本补丁上。[配置快照](context/spark-1_0-create-fps/config-snapshot/) 是 **1.1 改前值**，不是 1.0 玩家当时设置。快照中 liubai 比仓库多 `[culling] spectatorMode = false`（1.0.3 新键，默认 false；1.0.1 未见），不向旧版补键。其余五份与基线对应文件解析值一致，包括**根目录已跟踪**的 [`config/sodium-options.json`](../../../config/sodium-options.json)。

## 为什么只改这一项

**距离门槛。** 两版 `FunctionalStorageClientConfig.DRAWER_RENDER_RANGE` 都是 `int`、默认 16、`@InRangeInt(min=1)`，10 合法。两版 `BaseDrawerRenderer` 和独立的 `FluidDrawerRenderer` 都把该字段作为 `getViewDistance()`。常规世界中 Sodium 调用原调度器，`BlockEntityRenderer.shouldRender` 以相机到方块中心的三维距离 `< range` 判断，早于 `setupAndRender` 的取光与面板绘制。于是 **10 ≤ 距离 < 16** 的抽屉可跳过整段面板工作，包括额外取光、升级、`renderItems → renderStack → renderStatic` 和文字；不会消除 Sodium 遍历或皮带渲染。普通、压缩、末影及流体面板都要检查，边界有突然显隐；船上相机变换、虚拟世界或其他渲染路径仍需观察。

静态几何例子：正对 17×5 整面墙，中心偏移 `x=-8…8, y=-2…2`，正距 9，按 `x²+y²+9² < range²` 计数，16 / 10 / 8 格分别允许 **85 / 41 / 0** 个面板。10 保留中距离正前方读数，8 在此处已全部隐藏。仅是距离门槛示例，未计视锥、遮挡或实际布局，不是 FPS 预测。

### 不随包变更的方向

- **liubai**：保留 `disabledNamespaces = ["create", "flywheel"]`。两版 `ClientHooks` / `RenderPolicyManager` 先做检查和类型/边界处理，豁免的实体和方块实体不进通用遮挡判定，不代表钩子零成本，也不保护所有附属命名空间。1.1 未装独立 `entityculling`，`AUTO` 走内建后端（不是 Sodium 的 `use_entity_culling`）。`cullAfterVanillaChecks` 覆盖 3,852 ms，`VisibilityService.process` 2,632 ms，其中 `traceStrongOccluders` 2,020 ms；采样看不见已省掉的绘制，无法判定净收益。`checksPerFrame=32` 在相机位移平方 > 0.04 时可翻倍，`budgetMicros=900` 限队列处理而非全部策略，超时延后；砍预算可能增加未判定、过期遮挡或补绘。`safeDistance=8` 也不是遮挡硬豁免，射线另看 `occlusionMinDistance=4`。保留两次确认、`targetFps=60` / `adaptiveMode=true`（压力目标，不是锁帧）。Sable 桥对动态子世界旁路，桥失败保守回退，Iris 阴影通道也有保护；不能保证普通移动结构、机械臂、跨块皮带的视觉都落在通用包围盒内，不扩大剔除范围。
- **Create / Flywheel**：`filterItemRenderDistance=10.0` 由 `FilteringBehaviour.getRenderDistance` 和 `LinkRenderer` 用于过滤槽及链路频率物品；虚拟方块有旁路。`FilteringRenderer.renderOnBlockEntity` 仅 1,036 ms，其中物品绘制 760 ms；调小会损失读图距离，**不管** `BeltRenderer.renderItems → renderItem` 的运送物。也不缩短全息台轨道预测。`beforeBlockEntities` 11,616 ms 不等于改后端就能省掉；保留 `backend="DEFAULT"`、`limitUpdates=true`（`BandedPrimeLimiter`）和 `lightSmoothness="SMOOTH"`（着色器编译选项，非原版取光缓存）。liubai 的 `adaptiveLimiter=true` 独立支持 6.0.10 / 1.0.6，航空学动态子世界活动时保留原限频。`createbetterfps` 三个 Mixin 只针对 `SuperByteBuffer` 构建，不处理抽屉物品。
- **Sable 2.0.7**：`BlockEntityRenderDispatcherMixin.sable$getLightColor` 查 `getContainingClient`、调用原取光、子世界才 `scaleLightColor`。`ClientSubLevel.latestSkyLightScale` 缓存天光比例，不缓存每个 BER 的取光。`sub_level_dynamic_shading` 管方向明暗，`sub_level_skylight_shadows` 已关，均不是该重定向开关；不牺牲船体光照或水面遮挡。
- **Voxy / Sodium**：`section_render_distance=32.125` 不是 32 个原版区段或约 512 格。`HierarchicalOcclusionTraverser.uploadUniform` 写入 `(值 × 16 × 32)²`，跟踪器坐标右移 9 位，Roxy 的雾距也乘 512；名义半径为 **16,448 格 = 1,028 区块**，非全部实际加载。对照 [0.2.15-beta 发行版](https://modrinth.com/mod/voxy/version/kXDwnTBz) 也有同键和换算。缩短可能减少远景节点和上传，但 HiZ 建链、同步也受屏幕及驱动影响，不能据此把 fence 全归因于视距。保留远景、`service_threads=1` 和 Sodium 已开的实体、雾、方块面剔除，不统一缩短远景。
- **KubeJS**：build.368 / .381 的 `LevelRendererMixin` 加载高亮链；`clientTick → tickPre` 处理 Kubedex 按键并派发 `ClientEvents.HIGHLIGHT`。`worldRender` 在 `AFTER_SKY` 清世界和 GUI 输入，`AFTER_ENTITIES` 才按目标是否为空决定绘制，`AFTER_LEVEL` 先清深度、世界链 `copyDepthFrom`，再由 `draw` 看 `renderAnything`。即使目标为空，只要链已加载也会有上述 GL 清理/绑定。仓库脚本没有显式调用，扫描 1.1 其他顶层 JAR 及其 `META-INF/jarjar` 一层内嵌类也未见对该包或事件的直接引用，不需要假设外部模组触发。无可用客户端空闲跳过键；解绑按键不能省这段，不删高亮、不用 JS 置空渲染链。可将空闲帧跳过清理/拷贝的需求交上游，须兼顾 GUI、重新激活及资源重载。
- **TFC / Cold Sweat**：1.0 `renderThirst` 4,452 → `getTemperatureAt` 4,396 → `getInsulationAt` 3,060 ms。1.1 `PlayerInfoMixin.getThirstContributionFromTemperature` 仍查精确温度；2.4.5 `applyHearthInsulation → getHearthsAffectingPos(..., 2)` 对维度/位置有 **20 tick** 炉灶列表缓存，未命中仍扫周围 5×5 区块，非 `getRoughTemperatureAt` 整体温度缓存。`coldsweat/client.toml` 的平滑与 HUD 项不控制它。`main.toml` 的 `"Modifier Tick Rate"=1.0`、`world.toml` 的 `"Block Range"=7` 属 `COMMON` 且由模组 `addSyncedSetting(BOTH_WAYS)` 管理，影响实体刷新或热源作用范围；精确查询 `Temperature.apply(..., true)` 还绕过倍率。没有找到单独调整此 HUD 扫描的合法客户端键，不改服务端 `enableThirstOverheating` 或客户端 `enableThirstBar`。

## 两版分别做 A/B，不跨版本相减

1. **环境**：各版本内部使用同一个存档的备份副本，不拿 1.0 原档升版。固定同机、分辨率、FOV、视距/模拟距离、光影预设、Voxy 缓存、垂直同步、帧率上限、天气时刻、HUD、生产线转速和物品量。用生存非旁观视角；重启预热至少 60 秒，等区块与 LOD 上传稳定。若怀疑锁帧，另做两边都解除限制的一对，不只改 B。
2. **只改一个键**：1.1 在副本还原 A=`16`，B=随包 `10`；1.0 先记录玩家真实值，A=原值，B=`10`（若原值已 ≤10，不建议调高；如需标准比较仅在副本另测 16/10）。每次退出改值重启。记录相机位置及朝向，沿同一路线跑进工厂、在距满载四格/单格墙约 12–14 格处同角度停留；固定各段时长。另用相同设置做近景 6 格和无抽屉的纯机器区对照。交替 A/B 并回测 A，条件允许每组至少三轮。
3. **采样**：按 [spark 命令文档](https://spark.lucko.me/docs/Command-Usage) 及本机 1.10.124 `NeoForgeClientSparkPlugin` / `SamplerModule` 核对，玩家聊天框运行 `/sparkc profiler start --timeout 120`，默认客户端游戏线程、4 ms 间隔；等 120 秒自动停止上传。或 `/sparkc profiler start` 后等同样时长运行 `/sparkc profiler stop`。不使用服务端 `/spark`、全线程或分配采样。复制聊天里新生成的查看链接，保留大小写，不只发上传成功截图。没法采样则用 **F3+2** 的 FPS/帧时间图，同一显示状态记录尖峰；能导出帧时间时比较中位、P95/P99，不从截图编造分位数。
4. **判据**：按相同首次匹配口径对比 `renderBlockEntities`、`BaseDrawerRenderer.render` / `DrawerRenderer.renderItems`（尤其 `render4Slot`）、`renderUpgrades` 及下游 `ItemRenderer.render`，同时看 `SafeBlockEntityRenderer.render`（皮带/全息台）、`getLightColor`、liubai 包自身与 `VisibilityService.process`、`flipFrame` / `glFenceSync`。记总时长、帧数和占比，有帧数时换算每帧采样 ms，不能只比两份总 ms。预期中距抽屉路径及长帧下降，重复效果超过 A 自身波动；近景、无抽屉区不应明显退化。若仅抽屉成本下降、帧时间不变，只记局部减负，继续查同步/驱动；若基线无此热点则另找瓶颈。
5. **画面和玩法**：走过 9/10/11 格、转头和换层，检查抽屉物品/数字/升级/流体近看恢复，存取、自动输入输出、重登不变。再看穿墙转角、运动皮带货物、机械臂、移动结构、船体子世界的显隐及光照，确认口渴条和高亮正常。异常即回滚并记录距离。
6. **仍卡时才做独立诊断，不是发布项**：每次从完整 A 基线重新开始。有同名键时，仅改 `config/liubai-client.toml` 的 `[culling] blockEntities = false` 对照 `true`（保留实体策略、命名空间和限频），同时看省下的检查与多画的 BER；另起一对，仅在原值较大时将 `config/voxy-config.json` 的 `section_render_distance` 试为 `16.0`（8,192 格），预热后比较 HiZ、上传、fence 与远景损失。每次试完恢复原值，不叠改。

回传：版本及实际 A/B 值、分辨率/光影/视距/限帧、场景和相对距离、每轮 **A/B 完整链接**、帧时间与视觉异常。先检查分享内容，勿附账号、私服信息、存档、整份日志或二进制。

## 静态验证与台账边界

- `tomllib` 解析客户端配置、抽屉 common 和相关 TOML，`json.load` 核对环境、证据、Sodium、Voxy 及台账。与 `c001f94` 比较，游戏层只变上述一个整数；`kubejs/`、配方、任务及历史快照未动，保留全部把手解禁、F131 `not_rotten`、F005/F006。检查 `git diff --check`。
- 检索[反馈表](context/feedback/1.1.0-feedback.md)与[台账](ledger/feedback-ledger.json)标题/摘要，未见同一机器区采样。F026 是地上背包掉帧，F027 是地点相关分配率/长时衰退；F122 是自动化服务器 TPS，D08 是多人同时卡顿。只作鉴别关联，不合并或改写旧记录。新增 F132，原 160 项不变，合计 161 项；等待新客户端对照及重启结果。
