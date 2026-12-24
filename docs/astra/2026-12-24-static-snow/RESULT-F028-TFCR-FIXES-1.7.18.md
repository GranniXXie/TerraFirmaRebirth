# F028 · 地窖 0°C 保鲜档位倒退修复 · tfcr-fixes 1.7.18

**结果：0°C（含）以下取第三档，两类衰减系数均为 0.25。** 修复在整包沙盒的集成服务端通过 7 组、668 次检查。移除诊断后用交付 JAR 再启动，四个 Mixin 均加载，正常进服和退出。

- 分支 `astra/f028-cellar-1.7.18-20261224`；任务基线 `74bce1452eb7d44750ad5b74d003d289be165e4e`；代码提交 `22c242f9f87c0214912bb9dca53de14ffbd4cc31`（本报告单独跟随提交）。
- `build/libs/tfcr-fixes-1.7.18.jar`，60,407 字节，SHA-256 `07497a40e2f18314a3995b7ccf8f8a20ae8e5c022d3fa34ed339a2c8da31647c`。二进制不入 Git，`sandbox1/mods` 仅保留此版 tfcr-fixes，逐字节相等。
- `gradle.properties` 升版；沿用已有 compileOnly。未改任务书、1.7.17 的 JEI 防护、原模组或正式实例。只读实例、`libs/`、沙盒中三组 JAR 的 SHA-256 分别一致：HardCore 0.3.4-beta-tfc4.2.16-fix `1453158acd34…`，Firmalife 3.0.16 `1c632109b408…`，TFC 4.2.16 `6ba2f29803a2…`。

## 1. 根因和注入顺序

用 JDK 21.0.12 `javap -p -s -c` 复核发行类，`-v` 读 HardCore 注解及实际导出的合并类。`CellarEventHandler` 由服务端 tick 驱动 tracker，读写空间、标记重算，本身不遍历食物。`CellarTracker.broadcastToContainers` 对有效温度调用 `tierFromTemperature(F)I`，以 `space.valid && tier > 0` 向地窖接收器发送有效性与档位。原三个 switch 却把 1 当第二档、2 当第三档、3 当默认。**未改测温、阈值、广播或衰减配置**：

|有效温度（本包配置）|档位|食品架 / 容器|挂架|
|---|---:|---|---|
|8 < t ≤ 16°C|1|SHELVED 0.40|HUNG 0.35|
|0 < t ≤ 8°C|2|SHELVED_2 0.35|HUNG_2 0.30|
|t ≤ 0°C|3|SHELVED_3 0.25|HUNG_3 0.25|
|t > 16°C|0|广播失效，清除架藏档|广播失效，清除悬挂档|

四类均在 `com.tfcr.tfcrfixes.mixin`，注册到 `tfcr_fixes.mixins.json` 公共列表；`remap=false`，保留 `defaultRequire=1`、默认 priority 1000。以下偏移来自通过断言的合并类，不是硬编码注入点。

1. **CellarInventoryHelperMixin** → HardCore `CellarInventoryHelper.traitForTier(I)Lnet/minecraft/core/Holder;`：可取消 `HEAD` 按上表返回；直接传 0 或非法值仍是非空 `SHELVED`。`getCellarTrait(Level,BlockPos):Holder` 本可返回 null，但对结构有效且过热的空间会把 0 直接传给该兜底。扫描只读包 263 个顶层 JAR 及 jarjar 内嵌（共 365 个归档）的类/JS、沙盒 KubeJS，未见外部直接调用 `getCellarTrait`，不能排除动态调用。仅在该查询内用 `@WrapOperation` 包住这一次调用，非正档返回 null，正档走原调用。合并类查询偏移 54 进入保护，直接映射偏移 13 进入新回调。
2. **FoodShelfCellarTierMixin** → Firmalife `FoodShelfBlockEntity.getFoodTrait()Lnet/minecraft/core/Holder;`；**HangerCellarTierMixin** → `HangerBlockEntity` 自己覆写的同签名方法。HardCore 两个 `onGetFoodTrait` 都是可取消 `HEAD`，有效时会绕过原返回点。首轮试验的双 HEAD 方案（1100）未通过：字节码偏移 13 先调 HardCore，44 才到试验回调，实测 1 档仍是 `shelved_2`。已弃用。

   最终用 MixinExtras `@WrapMethod` 包住真实 getter，不依赖回调生成名或同优先级排序。两个公开入口都在偏移 7 调本修复；HardCore 回调只在 `getFoodTrait$mixinextras$wrapped$…` 内。仅气候有效且 `CellarTierAccessor.firmalifehardcore$getCellarTier()` 为 1–3 时短路：食品架复用 helper，挂架选 HUNG 系列。其余调用 `original.call()`，保留 HardCore 和 Firmalife 的回退，包括无效气候时按平均温度求值。挂架从父类继承接口及更新逻辑。

## 2. 换档、读档与互斥

- 正常 `CELLAR` 广播时，HardCore 在 `FoodShelfBlockEntity.setValid` 开头记录档位，有效时先调 `updatePreservation(false)`；Firmalife 再设有效性并调 `updatePreservation(valid)`。false 分支按虚调用 `getPossibleTraits()` 移除全族（食品架三种 SHELVED、挂架三种 HUNG），true 分支只添加当前特质。TFC 的 `applyTrait` 防同名重复，不负责互斥。
- 读档时 HardCore 跳过 `onLoadAdditional` 的刷新，存下来的食物特质可能与尚未恢复的瞬时档位不同。其 `use` 重定向还错误地指定 `removeTrait` 返回 `V`，实际 TFC 返回 `ItemStack`。因此 **FoodShelfCellarTierMixin** 还在 `updatePreservation(Z)V` 与 `use(ItemStack,Player):ItemInteractionResult` 的 `FoodCapability.applyTrait` 前，以及 `use` 两处 `removeTrait` 前以 `@ModifyArg(index=0)` 清掉本族其他档位，保留原调用处理当前档。合并后添加前分别在 28、62，手中余量及取出物移除前在 123、208。仅针对该族，不重写食品日期，不删盐渍等其他特质。
- **LargeVesselCellarTierMixin** → TFC `LargeVesselBlockEntity`。HardCore 只在 `onSeal` 尾部添加、`onUnseal` 尾部 `clearCellarTraits` 清除三档，封存期间 `setValid` 只改字段，会留旧档。在 `onSeal()V` 用 `@ModifyArg` 清理将传给 TFC 的栈副本（58），随后 TFC 加 `PRESERVED`（62），HardCore 用修正的 helper 加地窖档（96）。
- 对 HardCore 合入的公共 `ClimateReceiver.setValid(Level,BlockPos,boolean,int,ClimateType):void` 用 `@Dynamic` 标明来源、`@Inject(TAIL)` 追加刷新，不钩私有 handler。合并类偏移 10、24 写有效性和档位，36 才调刷新。只处理服务端已封口大缸的 `CELLAR` 通知；原生气候站可能传 `valid=true,tier=0`，不强改此类无有效档位的通知。复用 `normalizeTraits` 遍历 `ALL_SHELVED`，移除非目标再补缺；失效或腐烂时目标为 null，避免给腐烂物反复尝试上档。所有槽处理后有变更才同步一次。开封仍用原清理。

## 3. 构建及真实运行时断言

JDK 21、Gradle 9.6.0 直接执行 `gradle jar --offline --console=plain` 成功。核验 ZIP、全部 Mixin 注册与 class、`META-INF/neoforge.mods.toml` 版本 1.7.18。相对本地 1.7.17 旧 class 无变更或删除，只增四类。MixinExtras 编译 0.4.1，沙盒 0.5.5。

采用任务书允许的整包集成服务端测试。临时诊断副本只追加登录事件探针及无处理器的 `@Debug(export=true)` 导出 Mixin，交付包 40 个 class 均与通过断言的副本逐字节相同。对真实合并类比较注册 Holder 身份与衰减值；用固定温度的临时 `CellarSpace` 测位置查询（空位置、finally 移除），反射调用包私有温度函数。库存测试使用未放置的方块实体，抑制同步/计数，直接调 `setValid`、真实 NBT 读写、FakePlayer 交互和封缸/开缸；逐栈计数六个特质并核对 `SALTED` 和 `PRESERVED`，大缸含首尾槽、空槽、非食物、腐烂样本。以下为第二轮 18:40:27 服务端输出（去日志前缀，none 表示无地窖特质或查询为 null）：

```text
START integrated server / registered holders + real TFC stacks
tier=1 helper/shelf/hanger=shelved/shelved/hung decay=0.4/0.35 invalid(detached)=shelved/hung
tier=2 helper/shelf/hanger=shelved_2/shelved_2/hung_2 decay=0.35/0.3 invalid(detached)=shelved/hung
tier=3 helper/shelf/hanger=shelved_3/shelved_3/hung_3 decay=0.25/0.25 invalid(detached)=shelved/hung
tier=0 helper/shelf/hanger=shelved/shelved/hung decay=0.4/0.35 invalid(detached)=shelved/hung
tier=-1 helper/shelf/hanger=shelved/shelved/hung decay=0.4/0.35 invalid(detached)=shelved/hung
tier=4 helper/shelf/hanger=shelved/shelved/hung decay=0.4/0.35 invalid(detached)=shelved/hung
PASS helper+mapping
tierFromTemperature [-1.0, 0.0, 0.01, 1.0, 8.0, 8.01, 10.0, 16.0, 16.01] -> [3, 3, 2, 2, 2, 1, 1, 1, 0]
getCellarTrait -1.0:shelved_3,0.0:shelved_3,0.01:shelved_2,1.0:shelved_2,8.0:shelved_2,8.01:shelved,10.0:shelved,16.0:shelved,16.01:none
invalid (level, avg=-6, stale=3) = shelved_2
invalid (level, avg=-6, stale=3) = hung_2
PASS boundaries+getCellarTrait
setValid shelved->shelved_2->shelved_3->shelved_3->shelved_2->shelved->none; seeded triple -> one, direct refresh, greenhouse and clear OK
PASS shelf transitions
setValid hung->hung_2->hung_3->hung_3->hung_2->hung->none; seeded triple -> one, direct refresh, greenhouse and clear OK
PASS hanger transitions
NBT shelved_3 + transient tier=0: use before broadcast -> taken=none, remaining=shelved, next=shelved_2
use insertion: stale hand -> shelved_2 only, partial insert -> remainder=none
PASS shelf extraction
NBT hung_3 + transient tier=0: use before broadcast -> taken=none, remaining=hung, next=hung_2
use insertion: stale hand -> hung_2 only, partial insert -> remainder=none
PASS hanger extraction
vessel open=none, seal=3, sealed=3/2/2/1/none/none/3, unseal=none, invalid seal=PRESERVED only; changes=4
PASS vessel seal, broadcast, invalidate, unseal
DONE passedChecks=668 failedGroups=0
```

## 4. 无探针交付包复测与边界

在本 worktree 运行下列命令（三轮均用相同参数）：

```sh
python -u E:/KimiData/kimi/tasks/2026-12-23/22-45-38-2921d7b7/build_mc_launch.py --game-dir "E:/TFCR2 1.1/KIMI/sandbox1" --mode client --quickplay sandboxworld --run-seconds 170 --settle-seconds 25 --xmx 4G
```

- 最后一轮 PID 19108，Voxy `enabled=false`。`debug.log` 18:43:20–18:43:34 明确记录上述四个 `Mixing ... from tfcr_fixes.mixins.json into ...`；18:44:36.341 `AstraTester joined the game`；18:45:02.163 旧 JEI 防护触发；18:45:02.348 `Stopping server`；启动器 `[135s] Settle complete`、`Closed cleanly, final poll rc= 0`。
- `logs/kubejs/{startup,client,server}.log` 错误均为 0。`debug.log` / `latest.log` 无 tfcr_fixes 相关 `MixinApplyError`、`InjectionError`、`InvalidMixinException` 或探针输出。非全包零报错：全局 ERROR 行数与启动前各为 104，可见 OptiCore 缺失 Mixin 和 Sodium 注入描述符告警，不属本补丁。崩溃报告新增 0，只有原有 `crash-2026-12-24_17.35.17-client.txt`。无遗留沙盒 Java 进程或 `zz_*` 脚本，探针与临时导出不在交付物内。
- **未覆盖**：自然地窖搭建、环境温度实际跨阈值和定时重算广播全链路，长时腐败计时、区块卸载重进、多玩家独立服务端及真实网络同步。建议实机放同批食物，按 −1 → 1 → 10 → 超过 16°C 复测，分别检查架、挂架和保持封口的大缸。未部署正式实例或官服。
