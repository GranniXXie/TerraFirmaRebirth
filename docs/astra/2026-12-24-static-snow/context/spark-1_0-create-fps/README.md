# 玩家反馈：1.0.0 机械动力／机器密集区客户端严重掉帧（sparkc 证据包）

## 来源与链接勘误

- 玩家/用户转述链接末尾是小写 `l`：`https://spark.lucko.me/Z5kGP8SMpl`，数据端返回 `404 Invalid path`。
- 对照截图逐字符核对，正确 ID 末尾是**大写 `I`**：
  - 公开查看页：<https://spark.lucko.me/Z5kGP8SMpI>
  - 原始二进制：<https://spark-usercontent.lucko.me/Z5kGP8SMpI>（请求头需带 `Accept: application/x-spark-sampler`，`application/x-spark-sampler` 类型，4,561,352 字节）
- 这是 **`/sparkc` 客户端采样，且只采集了 `Render thread`**，不是服务端 TPS 报告。服务端 MSPT 中位数仅约 3.21–3.35 ms（最大 9.69–16.41 ms），因此本次“卡”主要是客户端渲染/帧时间，不是机器服务端 tick 爆炸。
- 本目录**不上传** 4.5MB 原始 `.sparkprofile`，只提供脱敏聚合证据 `spark-evidence.json` 与本地 1.1 配置只读快照 `config-snapshot/`（不含玩家名、UUID 或凭据）。

## 统计口径（重要：避免重载方法重复累加）

原始 proto 是一棵严格树（30,131 个节点、单根、除根外入度全为 1），所有节点自身耗时 `own_ms` 之和精确等于 Render 线程总时长 **196,604 ms**（窗口 `[59976, 60000, 60000, 16628]` ms，`interval = 4000µs`，`number_of_ticks = 3932`）。

- `StackTraceNode.times` 是**包含子调用的 inclusive 时间**，且同名重载方法在树中会连续嵌套（例如 `SodiumWorldRenderer.renderBlockEntities` 两层同名重载、`BaseDrawerRenderer.render` 两层同名重载）。若直接把所有同名节点 inclusive 相加，会把 `renderBlockEntities` 算成约 95.6s（48.6%）这种虚高值。
- 本证据包所有 `inclusive_ms` 均按**每条调用路径首次匹配（同名祖先已激活则不再重复计入）**统计，表示真实覆盖的墙钟时间占比。不同行之间存在包含关系（例如 `renderBlockEntities` 包含抽屉渲染，抽屉渲染又包含 `ItemRenderer`），**不可跨行相加**。
- `self_ms`（自身耗时）互不重叠，可以相加。

## 精确结果（Render 线程 196,604 ms）

### 主干分支（互不重叠）
| 分支 | inclusive ms | 占 Render 线程 |
|---|---:|---:|
| `GameRenderer.render` 总计 | 156,388 | 79.54% |
| └ `GameRenderer.renderLevel` | 135,260 | 68.80% |
| 　└ `LevelRenderer.renderLevel` | 125,116 | 63.64% |
| 　　├ `SodiumWorldRenderer.renderBlockEntities` | **53,760** | **27.34%** |
| 　　├ 地形 `renderSectionLayer`（在 `renderLevel` 直接子项中） | 20,404 | 10.38% |
| 　　├ `ClientHooks.dispatchRenderStage`（`renderLevel` 内合计 18,328） | 18,328 | 9.32% |
| 　　└ Flywheel `beforeBlockEntities` 钩子 | 11,616 | 5.91% |
| `Minecraft.tick`（客户端逻辑 tick，其中 `Level.tickBlockEntities` = 8,924 ms / 4.54%） | 15,664 | 7.97% |
| `Window.updateDisplay`（其中 `glfwSwapBuffers`/`flipFrame` = 15,432 ms，JNI `invokePV` 自身 10,440 ms） | 15,448 | 7.86% |
| `Gui.render`（HUD；其中 TFC `renderThirst` → Cold Sweat 测温链 = 4,396 ms / 2.24%） | 13,044 | 6.63% |

### 方块实体渲染内部（`renderBlockEntities` = 53,760 ms / 27.34%）
- `BlockEntityRenderDispatcher.render` 覆盖 **52,628 ms（26.77%）**。
- 按 `setupAndRender` 直接子渲染器统计 inclusive：
  - **Functional Storage 抽屉 `BaseDrawerRenderer.render`：22,548 ms（11.47%）** —— 其中 `DrawerRenderer.renderItems` = 18,864 ms（9.59%，主要是 `render4Slot` 15,172 ms 与 `render1Slot` 3,596 ms），`renderUpgrades` = 2,736 ms（1.39%）。这是最大的单一应用侧 BER 渲染器。
  - Create 体系 `SafeBlockEntityRenderer.render` 合计 11,544 ms（5.87%）：其中 `BeltRenderer.renderSafe`（皮带上的物品/展示）4,420 ms（2.25%），航空学 `HologramTableRenderer.renderSafe` 3,020 ms（1.54%），其余 SmartChute / ChainConveyor 等均 < 0.4%。
  - 方块实体光照查询：`LevelRenderer.getLightColor`（首次匹配）6,124 ms（3.11%），其中 Sable 注入的 `BlockEntityRenderDispatcher.redirect$hpd000$sable$getLightColor` = 4,520 ms（2.30%）。
  - `liubai` 方块实体剔除钩子 `cullAfterVanillaChecks` 3,852 ms（1.96%）；`liubai` 所有类在**整个 Render 线程的总自身耗时**为 **6,632 ms（3.37%）**（含实体剔除 `shouldSkipEntity` 2,792 ms 与 `RenderPolicyManager.decide`、遮挡射线扫描 `VisibilityService.traceStrongOccluders`）。同时本地 `liubai-client.toml` 把 `disabledNamespaces` 设为 `["create", "flywheel"]`，即最占资源的 Create 方块实体反而不被它剔除。
- 下游物品绘制放大器：
  - `ItemRenderer.render`（首次匹配）23,872 ms（12.14%），`ItemRenderer.renderStatic` 20,148 ms（10.25%），`renderBakedItemQuads` 17,636 ms（8.97%），Sodium `BakedModelEncoder.writeQuadVertices` 12,924 ms（6.57%，自身 6,272 ms），`MatrixHelper.transformNormal` 全线程自身 6,592 ms（3.35%）。
  - `ItemColors.getColor` 4,980 ms（2.53%）。抽屉物品渲染还放大了 `ItemColors` / 模型查找 / `IdentityHashMap.containsKey`（全线程自身 2,360 ms）等逐物品开销。
- 其他渲染/驱动开销：
  - GL/驱动类自身耗时：绑定 FBO `glBindFramebuffer` 7,100 ms（3.61%，含 KubeJS `HighlightRenderer$ShaderChain.clearDepth/clearInput/copyDepthFrom` 合计约 2.6s 自身）、`nglDrawElements` 5,776 ms（2.94%）、`glUseProgram` 4,288 ms（2.18%）、`glFenceSync` 4,248 ms（2.16%，来自 Voxy `DownloadStream`/`UploadStream`、Sodium postRender fence、Flywheel staging flush）、`nglBufferSubData` 3,704 ms（1.88%）。
  - Voxy 相关钩子（`glFenceSync` 1,560 + `HiZBuffer.buildMipChain` 的 `glDrawArrays` 1,300 等）与 Iris 批渲染器开销存在，需和 Voxy 远景配置/渲染距离一起评估。
  - KubeJS `dev.latvian.mods.kubejs.client.highlight` 全部类自身耗时合计 **4,408 ms（2.24%）**，由 `KubeJSClientEventHandler.clientTick` 触发；仓库 `kubejs/` 内未 grep 到显式 highlight 脚本调用，需 Astra 核查是模组调用 KubeJS highlight API 还是 KubeJS build.368/381 内部行为。
  - `simulatedcoasters`（过山车，1.0 中存在）在 `RenderLevelStage` 的 `onRenderLevelAfterBlockEntities` 中有 `FullyBufferedMultiBufferSource.endBatch` → `VertexBuffer` 上传/绘制开销（单路径可见约 1.7–3s 量级）；**当前 1.1 已移除 `simulatedcoasters`**，该部分在 1.1 预期消失。
  - Cold Sweat HUD 链：`IngameOverlays.renderThirst`（4,452 ms / 2.26%）→ `WorldHelper.getTemperatureAt`（4,396 ms / 2.24%）与 `getInsulationAt`（3,060 ms / 1.56%），内部反复扫描方块实体（`LevelChunk.getBlockEntity` 自身 1,444 ms）与 `BlockTempModifier.calculate`。这是与“机器区卡”无关但真实存在的每帧 HUD 固定成本，可作为顺带低风险项评估（但注意 tfc_coldsweat 对 TFC 口渴显示的既有设计，不要直接关掉 TFC 口渴条）。

### 内存与 GC（附注）
- 采样时 heap used 约 3.99 GB，committed 约 5.13 GB，max 10 GB；G1 Young GC 1,321 次（平均 ~6.7 ms，间隔约 2.66 s），累计约 8.9 s（约占 4.5%）。GC 有开销但远小于方块实体/物品渲染热点，不能据此宣称内存泄漏导致掉帧。

## 1.0 采样环境与当前 1.1 环境的差异

采样来自玩家 **1.0.0**（NeoForge 21.1.248，TFC 4.2.9，Create 6.0.10，FunctionalStorage 1.21.1-1.5.4，`liubai` 1.0.1，`createbetterfps` 1.1.4，Sable 2.0.5，Voxy 0.2.15-beta，Aeronautics 1.3.1，Cold Sweat 2.4.2 + `tfc_coldsweat` 2.1.2，KubeJS build.368，含 `simulatedcoasters` 0.1.5）。

当前 1.1 实例已升级到 NeoForge 21.1.268、TFC 4.2.16、Sable 2.0.7、Voxy 0.2.16、`functionalstorage` 1.5.8、`liubai` 1.0.3、`createbetterfps` 1.1.6、KubeJS build.381，移除了 `simulatedcoasters`。精确版本一律查 `context/environment/CURRENT-ENVIRONMENT.json`（以及把对应本机配置值核对清楚）。

特别注意：`createbetterfps` 的 Mixin 只有 `ShadedBlockSbbBuilderMixin`、`SuperBufferFactoryMixin`、`SuperByteBufferBuilderMixin`，只优化 Flywheel `SuperByteBuffer` 几何构建，**不会减少方块实体遍历、抽屉 `ItemRenderer.renderStatic` 或模型 quad 写入**。

## 本地 1.1 当前配置快照（`config-snapshot/`）

- `functionalstorage-client.toml`：`DRAWER_RENDER_RANGE = 16`（默认 16，抽屉内容物渲染距离 16 格），`DRAWER_RENDER_THICKNESS = 0.125`。
- `liubai-client.toml`：`enabled = true`、`targetFps = 60`、`adaptiveMode = true`、`blockEntities = true`、`occlusion = true`、`occlusionMode = "AUTO"`、`checksPerFrame = 32`、`budgetMicros = 900`、`minimumProjectedRadius = 1.25`、`adaptiveLimiter = true`、`disabledNamespaces = ["create", "flywheel"]`。
- `flywheel-client.toml`：`backend = "DEFAULT"`、`limitUpdates = true`、`lightSmoothness = "SMOOTH"`。
- `create-client.toml`：`filterItemRenderDistance = 10.0`、`fanParticleDensity = 0.5`。
- `voxy-config.json`：`enabled = true`、`section_render_distance = 32.125`、`service_threads = 1` 等。

`config-snapshot/` 是当前 1.1 本地配置，**不代表 1.0 玩家的配置**，需要分别说明通用优化与 1.1 验证项。
