# F131 玩家内存修复 JAR 评估（A/B 实测）与 F028 地窖 0°C 保鲜根因核查

## 1. tfcnotrottenfix-1.0.0.jar（玩家提供）

- 基本信息：`tfcnotrottenfix` 1.0.0，16,650 B，SHA-256 `84e734bf95623c83c21210b933ebdc7d21c9a673083c7af2023d046bf7891b7f`，`neoforge.mods.toml` 声明 MIT、`side="BOTH"`，TFC 为 optional 依赖。
- 实现（javap 全读字节码）：
  - `IngredientMixin`（`@Mixin(Ingredient.class)`）在 `getItems()` 和 `getStackingIds()` HEAD（cancellable）拦截 `customIngredient` 精确类名为 `NotRottenIngredient` 的实例，返回 `NotRottenSharedCache` 内两个静态 `AtomicReference` 持有的**唯一一份** `ItemStack[]` 与 `IntList`。数组构建走 `BuiltInRegistries.ITEM` 默认栈 → 非空 → `customIngredient.test` → 反射 `PreciseIngredient.modifyStackForDisplay`（虚调用到 `NotRottenIngredient` 的 `setInvisibleNonDecaying`）→ `ItemStackLinkedSet` 去重。`test()` 完全未改。缓存跨会话常驻不清空，正好避免重进时重新分配多代全表数组（物品注册表本身不变）。
  - `LegacyWorldCleanup` 挂 `Minecraft.setLevel` HEAD（旧 level 非空且新 level 为 null 时跑 client-disconnect，否则 client-level）和 `MinecraftServer.stopServer` TAIL（外加 `ServerStoppedEvent`，因此 server 清理每次跑两遍，均为幂等 clear/null）。反射清理 TFC 太阳能桥（含 `tfcr_fixes$` 字段，正确处理原始类型默认值，安全使 `tfcr-fixes` 缓存失效）、赛博护目镜 tooltip、Levitite 着色器、Cold Sweat `CAP_CACHE`/`TEMP_MODIFIER_IMMUNITIES`、Patchouli 多方块 `world`/`teCache`、Create `WorldAttached.allMaps`、BadPackets 通道、Create 红线/Create Connected 链接、IE 电网、`CriteriaTriggers` 内部 `players` 监听 Map 等。异常在 `run` 层 catch `Throwable` 记 DEBUG，外层打 INFO 步骤计数。
  - 小瑕疵：`ClientEvents.onLoggingOut` 未注册到事件总线（死代码），但 `setLevel(null)` Mixin 已覆盖退出世界；`cleanupServer` 跑两遍；反射字段不存在时静默跳过，外层 INFO 步数不等于每个内部字段都存在。
- 与包内已有 KubeJS F131 修复（`TFC.ingredient.and` + `not_rotten_display.js`）**互补不冲突**：KubeJS 让那些配方不去枚举 `not_rotten` 子项；玩家 JAR 兜住其它所有直接对 `NotRottenIngredient` 调 `getItems()` 的来源，并做跨会话残留清理。

### 沙盒 A/B 实测（两组均用 tfcr-fixes 1.7.17，-Xmx4G，Voxy 关）

| 指标（全 GC 后 `jcmd`） | A：不加玩家 JAR | B：加玩家 JAR | 差值 |
|---|---:|---:|---:|
| `in_world_ready` 存活 `ItemStack` 实例数 | 5,056,626 | 645,783 | **-87.2%（-4,410,843 个）** |
| 同点 `ItemStack[]` 数组数 | 92,887 | 92,567 | -320（数组字节 22.30MB → 4.66MB） |
| 同点 G1 堆 used | 3,943,600K | 3,546,035K | **-397,565K（约 388 MB）** |
| 第二采样点 G1 堆 used | 3,855,670K | 3,468,618K | -387,052K（约 378 MB） |

B 组 3 个 Mixin 全注入成功、0 `MixinApplyError`；清理 INFO：`client-level` 5 步、`client-disconnect` 3 步、`server` 8 步均执行，`tfcnotrottenfix` 0 报错/0 警告；两组均正常 `Stopping server` 并以 `rc=0` 退出、无新崩溃报告。组合下 KubeJS 启动 6/6、客户端（含沙盒探针共 7）、服务端 94/94 全部 0 错 0 警，`0 failed recipes`，0 失效标签。

注意边界：以上是一个存档单次会话内的存活对象/堆对比；多轮重连、换世界、换维后的多代引用留存未做长时全协议压测（台账 F131 仍保留 `test_queued` 待完整协议）。存活对象在单次运行两个采样点之间基本持平（A：5,056,626 → 5,056,669；B：645,783 → 645,783）。裸机 4G 堆下 A 组跑到约 3.86–3.94GB 仍偏紧，发布建议分配内存提醒保留。

## 2. 顺带抓到并修掉的独立 P0 崩溃：AllTheLeaks × JEI 19.76

- JEI `19.76.1.484` 的 `RecipeTransferManager` 已删除 `unsupportedContainers` 字段。AllTheLeaks `1.1.12` 的非 required Mixin `main.accessor.RecipeTransferManagerAccessor` 报 `InvalidAccessorException` 失败后仍把接口挂上类、没生成方法体（`debug.log` 有原话）。
- `dev.uncandango.alltheleaks.leaks.client.mods.jei.UntrackedIssue001.clear()` 调用该方法，只 catch `Exception`；在 `LevelEvent.Unload`（`Minecraft.setLevel`，如重生/切维 `handleRespawn`）且 JEI runtime 活着时抛 `AbstractMethodError`（`Error` 非 `Exception`），直接崩客户端并**中断后续所有 `LevelEvent.Unload` 监听器**，导致其它模组该次卸载清理也被跳过。
- 沙盒 A 组（未装 1.7.17 防护时）真实复现 `crash-2026-12-24_17.35.17-client.txt`（堆栈 `ClientboundRespawnPacket.handle` → `Minecraft.setLevel:2114` → `UntrackedIssue001.clear`）。
- 修复：`tfcr-fixes` **1.7.17**（`main` commit `9dd354fac696015b925f59cf99db76da5abda67b`）新增客户端 Mixin `JeilegacyTransferCleanupGuardMixin`，在 `UntrackedIssue001.clear()` HEAD 直接 `ci.cancel()`（该字段在 JEI 19.76 已不存在，清空本身就是无意义的；全 ATL JAR 确认无其它调用方）。正常退出关卡实测 Mixin 打印了取消日志、0 崩溃、干净退出。双端仍需装 1.7.17（客户端必须，服务端换 1.7.17 保持一致，服务端不加载该 client Mixin）。

## 3. F028 地窖 0°C 保鲜倒退：字节码级确诊（未改运行代码）

出处：`firmalifehardcore-neoforge-0.3.4-beta-tfc4.2.16-fix.jar`（包内受保护的本地修正 JAR）。

- 配置 `config/firmalifehardcore-server.toml` 意图：`tier1=16.0 → SHELVED`、`tier2=8.0 → SHELVED_2`、`tier3=0.0 → SHELVED_3`。
- `CellarInventoryHelper.tierFromTemperature` 返回 `1`（≤16°C）/`2`（≤8°C）/`3`（≤0°C）/`0`（>16°C）；`CellarTracker.broadcastToContainers` 用 `tier > 0` 作 `valid` 后调用 `ClimateReceiver.setValid` 传档位给食品架/挂架/大缸。
- 三处消费者 `CellarInventoryHelper.traitForTier`、`FoodShelfBlockEntityMixin.onGetFoodTrait`、`HangerBlockEntityMixin.onGetFoodTrait` 的 `lookupswitch` **只写了 `1` 和 `2` 两个 case**：`1 → SHELVED_2 (0.35)`、`2 → SHELVED_3 (0.25)`，其余（含 `3`）落 `default → SHELVED (0.40)`（挂架为 `HUNG_2 0.30` / `HUNG_3 0.25` / `default HUNG 0.35`）。衰减系数来源 Firmalife `FLFoodTraits$Default`。
- 结果：8~16°C 是 0.35，0.1~8°C 是 0.25（最强），**降到 ≤0°C 反而跳回基础 `SHELVED` 0.40**（比 1°C 时腐败快 1.6 倍，比 8~16°C 还快 0.40/0.35 倍），完美解释 P203–P206 反馈。典型作者按 0 基索引写 switch 而温度函数返回 1 基索引导致少写 `case 3` 并错位。
- 正确修法（待批准后实施）：三处 switch 改为 `1 → SHELVED`/`HUNG`，`2 → SHELVED_2`/`HUNG_2`，`3 → SHELVED_3`/`HUNG_3`。可在我方 `tfcr-fixes` 用 Mixin 覆盖这三处小方法（无需重编 HardCore JAR，保住本地修正 JAR 完整性），再用 1°C / 0.5°C / −1°C 同批食物实测特质与实际剩余寿命。本次未改代码。
