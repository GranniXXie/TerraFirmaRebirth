# 当前运行实例精确环境（Astra 必读）

> 这是从用户本地 `tfcr211` 只读扫描得到的当前事实，不是 `main` 或 `manifest.json` 的 1.0.0 状态。处理任何配方、标签、配置、兼容或崩溃问题前必须先读 `CURRENT-ENVIRONMENT.json`。

## 核心版本

- Minecraft：**1.21.1**
- NeoForge：**21.1.268**（FML 4.0.45，NeoForm 20240808.144430）
- 顶层模组 JAR：**262 个**；另检出 Jar-in-Jar 内嵌 JAR 记录 **48 条**。

## 关键 modId 声明版本（从当前 JAR 内 `neoforge.mods.toml` 提取）

| modId | 当前版本 | 来源 |
|---|---|---|
| `tfc` | `4.2.16` | `TerraFirmaCraft-NeoForge-1.21.1-4.2.16.jar` |
| `create` | `6.0.10` | `create-1.21.1-6.0.10.jar` |
| `kubejs` | `2101.7.2-build.381` | `kubejs-neoforge-2101.7.2-build.381.jar` |
| `kubejs_tfc` | `2.1.0` | `kubejs_tfc-1.21.1-2.1.0.jar` |
| `sable` | `2.0.7` | `sable-neoforge-1.21.1-2.0.7.jar` |
| `aeronautics` | `1.3.3` | `create-aeronautics-bundled-1.21.1-1.3.3.jar :: META-INF/jarjar/dev.eriksonn.aeronautics.aeronautics-neoforge-1.21.1-1.3.3.jar` |
| `simulated` | `1.3.3` | `create-aeronautics-bundled-1.21.1-1.3.3.jar :: META-INF/jarjar/dev.simulated_team.simulated.simulated-neoforge-1.21.1-1.3.3.jar` |
| `rocketnautics` | `26.12.310` | `cosmonautics-26.12.310.jar` |
| `immersiveengineering` | `12.4.2-194` | `ImmersiveEngineering-1.21.1-12.4.2-194.jar` |
| `carryon` | `2.2.8` | `carryon-neoforge-1.21.1-2.2.8.jar` |
| `firmalife` | `3.0.16` | `Firmalife-NeoForge-1.21.1-3.0.16.jar` |
| `woodencog` | `1.2.18` | `woodencog-1.2.18-1.21.1-TFCR-tfc4.2.16-fix.jar` |
| `eclipticseasons` | `0.15.6.2` | `EclipticSeasons-1.21.1-neoforge-0.15.6.2.jar` |
| `estfc` | `0.1.6-beta` | `estfc-0.1.6-beta.jar` |
| `eclipticseasons_voxycompact` | `0.2.14-alpha-v3-2` | `EclipticSeasons-VoxyCompact-1.21.1-neoforge-0.2.14-alpha-v3-2.jar` |
| `tfc_eratosthenes` | `4.0.1` | `tfc_eratosthenes-NeoForge-1.21.1-4.0.1.jar` |
| `simurail` | `0.1.11+mc1.21.1` | `simurail-0.1.11-mc1.21.1.jar` |

## 本地重编译／修正 JAR（不能被旧上游 JSON 覆盖判断）

- `CastIronGrill-NeoForge-1.21.1-3.1-tfc4.2.16-fix.jar`：本地重编 TFC 4.2.16 温度接口修正；SHA-256 `d3a0ebf73ae36ad086cba2d904f8e21fdcaa64850cb6b71ad764c37980424e1c`
- `CreateSableOptimization-0.1.3-tfcr.1.jar`：本地针对 Sable 2.0.7 / Simulated 1.3.3 / Create 6.0.10 重编；SHA-256 `56ed50a5a52897ea2002a2e10e4b6db926a9a43c27a5951bb99a110f9ea62650`
- `firmalifehardcore-neoforge-0.3.4-beta-tfc4.2.16-fix.jar`：本地重编 TFC 4.2.16 温度接口修正；SHA-256 `1453158acd3438e2cdc1ad6a6bd54dafb72ba2ee29a98e41a909949f5d958a53`
- `woodencog-1.2.18-1.21.1-TFCR-tfc4.2.16-fix.jar`：本地重编 JEI 温度类修正；SHA-256 `5c41d934847a09fea50cf3c60342d5224c274849485402fe04872d9107d6ae6b`

## 已移除／被拒绝模组（不属于当前 262 JAR 状态）

- simulatedcoasters：模拟过山车 0.1.5 已移出；任务和残留清理仍未做
- jei_swift_copy：JEI Swift Copy 已移出
- chatanimation：Chat Animation 已移出
- Advanced TFC Info：后从可选批次移出
- sable-drydock：13:17 碰撞 VerifyError 后移出，不是当前包组成部分

## 已发生的重要版本变化与安装事实

- NeoForge 已从仓库 manifest 中的 `21.1.248` 升到本机的 **`21.1.268`**。
- TFC 已从 4.2.9 升到 **4.2.16**；Create 为 **6.0.10**；Sable 为 **2.0.7**；Create Aeronautics 为 **1.3.3**。
- KubeJS 本机 JAR 为 **`kubejs-neoforge-2101.7.2-build.381.jar`**，KubeJS Create 为 `2101.3.1-build.18`，KubeJS TFC 为 `2.1.0`。
- 已安装 Carry On 2.2.8、FirmaLife 3.0.16、IE 12.4.2-194、柴油动力、Simurail，以及 Ecliptic Seasons 三件套等；准确版本以 JSON／文件名清单为准。
- Carry On 黑名单已在本地应用；气压、板材此前只是试验包，但已在 FB-01 的 GitHub 分支落地，尚未同步本地实例。
- Ecliptic 只保留雪景是用户拍板方向；旧的“只解禁铁把手”已被用户后续决定覆盖为**全部把手解禁**。

## 使用纪律

1. 不能用 `main` 的 KubeJS、`manifest.json` 或旧配置推断当前模组版本；分支 `kubejs/` 与当前本地内容一致，但只代表脚本开发层。
2. 修改模组原生配方／组件／标签前，必须按 JSON 里的精确版本查该版本源码或发布 JAR。不能把新版文档套到旧 JAR，也不能把 1.20.1 配方格式套到 1.21.1。
3. 本仓库没有这 262 个 JAR。需要本机 JAR 内配置、标签或类文件时，在 RESULT 中列出精确文件路径和需要检查的内容，交给本地执行者提供；不要猜。
4. 官方服务端未同步当前实例，`Sable_Cleanup_0.4.0.jar` 与官服旧协议不兼容。不要把客户端通过当成服务端可同步。
