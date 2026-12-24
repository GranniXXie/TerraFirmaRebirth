# TFCR2 1.1.0 · 实例变更与启动记录

## Ecliptic Seasons 远景积雪 · 2026-12-23 17:55

tfcr211 安装 Ecliptic Seasons 0.15.6.2、TFC Repair 0.1.6-beta 和 Voxy Compact 0.2.14-alpha-v3-2（1.21.1 NeoForge），保留 Voxy 默认开启及 Roxy 0.4.2.1。当前共 262 个顶层 JAR。三个文件均已校验哈希和压缩包完整性。TFC Repair 0.1.6 发布说明以 TFC 4.2.13 为基准，核对了当前 TFC 4.2.16 的天气方法仍存在。启动、旧存档和实际渲染待验证。

先用新建单人世界比较近景和 LOD 的降雪、停雪及回暖融化。查过境时有无颜色或雪线突变，后续复查雪球获取、雪层减速和服务端负载。TFC Repair 会拦截原版 TFC 实体雪层的自动生成。官服迁移需单独验证客户端与服务端的配置一致性。

[变更前配置与两个存档的备份](../instance-backups/before-ecliptic-seasons-20261223-175519/) · [Ecliptic Seasons](https://www.curseforge.com/minecraft/mc-mods/ecliptic-seasons/files/10399774) · [TFC Repair](https://www.curseforge.com/minecraft/mc-mods/ecliptic-seasons-tfc-repair) · [Voxy Compact](https://www.curseforge.com/minecraft/mc-mods/ecliptic-seasons-voxy-compact/files/9527249)

## Voxy 默认开启 · 2026-12-23

当前 tfcr211 使用 Voxy 0.2.16-beta、Roxy 0.4.2.1 和 TFC 4.2.16。已重新启用 `config/voxy-config.json` 的 `enabled`，远景渲染和采集仍开启。Roxy 的 `config/roxy-compat.json` 已确认启用 `tfc`。打包时以当前实例的配置为准。

Roxy 已知远景积雪无法自动刷新。Ecliptic Seasons 的 TFC repair 会将原有实体雪层换成视觉雪，可能涉及实际玩法，本轮采用现有 Roxy 路线。开启后的冷启动、近景与远景交界及下雪／融雪表现尚需进游戏验证。[Roxy 版本说明](https://modrinth.com/mod/roxy/version/JJlkgYxJ) · [TFC repair 说明](https://www.curseforge.com/minecraft/mc-mods/ecliptic-seasons-tfc-repair)

[修改前配置备份](../instance-backups/before-voxy-default-on-20261223-173727/)

## 首次实机结果与 10:15 崩溃

2026-12-23 已启动并进入世界。10:15:01 客户端在 JEI 加载 Create 工作盆配方界面时崩溃。变更后仅做静态复核，等待手动重试。[崩溃原文](../.minecraft/versions/TerraFirma%20Rebirth%202/crash-reports/crash-2026-12-23_10.15.01-client.txt) 仅供本地查阅。

### 温度显示类型变更

TFC 4.2.9 的 TemperatureDisplayStyle 在 4.2.16 已分成 ItemTemperatureDisplayStyle 和 ClimateTemperatureDisplayStyle。woodencog.mixins.json 中的 jei.MixinBasinCategory.draw 引用了旧类，Mixin 在加载阶段报错。整包静态扫描另找到 7 处同源引用。

| 本地变更 | 影响 | 复查 |
| --- | --- | --- |
| Wooden Cog 1.2.18 TFCR 本地重编 1 个类 | [项目源码](https://github.com/GranniXXie/woodencog-TFCR/blob/main/src/main/java/net/chauvedev/woodencog/mixin/jei/MixinBasinCategory.java) 对 4.2.9 编译结果与原类字节一致。改用 4.2.16 编译后，类型转换和 formatColored 的接收类型改成物品温度 | 先看 JEI 中加热、超级加热与无需加热的工作盆配方 |
| [Beneath 2.0.4 → 2.0.5](https://www.curseforge.com/minecraft/mc-mods/beneath/files/9399641) | 上游已更新 HellforgeScreen | 地狱锻炉 |
| [TFC Sophisticated Backpacks Upgrade 0.3.1 → 0.4.1 Beta](https://www.curseforge.com/minecraft/mc-mods/tfc-sophisticated-backpacks-upgrade/files/9678922) | 上游已更新两种温度提示 | 旧背包的坩埚与烤炉升级 |
| Cast Iron Grill 3.1 本地修正 2 个类 | 两种烤架界面使用物品温度 | 普通和炉灶烤架 |
| FirmaLifeHardCore 0.3.4-beta 本地修正 2 个类 | 作物和温度计提示使用气候温度 | 切换摄氏与华氏，检查作物、温度计的范围 |

共 223 个顶层 JAR。修后重新扫描主模组之外的模组、内嵌 JAR 和 KubeJS 脚本，旧温度类直接引用已清零。检查了 JAR 完整性、声明依赖和改动方法签名。三个本地修正的 JAR 以 -tfc4.2.16-fix.jar 结尾，内部版本号不变。后续再替换这三个模组时需复查修正是否保留。未上传 GitHub，未改服务端和原发行 ZIP。[本次备份及变更哈希](../instance-backups/before-temperature-fix-20261223-1015/changes.json)

### 远景与其他日志

原 1.0 发行 ZIP 和本次首次启动均为 Voxy 开启。现已将实例 config/voxy-config.json 的 enabled 改为 false，保留渲染与采集子选项，方便玩家主动开启。下次打包需包含此配置，并在出包前复核。Roxy 和 Voxy 仍会加载，Roxy 的硬件警告单独检测，未隐藏警告，未更改系统环境变量或强制所有显卡切换后端。[Roxy 警告说明](https://www.curseforge.com/minecraft/mc-mods/roxy/files/8811340) 与 [Mesa 驱动说明](https://www.curseforge.com/minecraft/mc-mods/roxy/files/8655926)

首次日志还报告非致命数据错误，含 carryon:block_blacklist、create:non_movable 和 create:safe_nbt 的缺失引用。Carry On 原有 TOML 禁搬列表仍在，新版本仍读取该字段。需要另查标签和实机搬运。已移出的过山车仍有旧任务引用。候选项目见[可勾选模组清单](1.1.0-optional-mods.html)。

## 首轮模组调整

2026-12-23　·　TerraFirma Rebirth 2　·　Minecraft 1.21.1　·　首次启动前的 29 项升级

直接更新本机实例。顶层模组从 222 个变为 223 个，更新 29 个、新增 4 个、移出 3 个。WATUT 和 CoroUtil 与原文件哈希相同。原服务端、原发行压缩包及存档未改。配方、任务与气压延后，主菜单启动成功也不能说明这些内容已经兼容。

## 启动环境

NeoForge 从 21.1.248 升至 [21.1.262](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.262/)，FML 从 4.0.43 升至 4.0.45。Sable 2.0.7 对 Sodium 设了最低版本，选用的 Sodium 0.8.15 要求 NeoForge ≥ 21.1.262 且与 Iceberg < 1.3.3 冲突。同步升级了两个 Sodium 选项附属。原 NeoForge 库仍在本地。

安装前校验下载文件长度和 SHA-1，写入后核对 SHA-256。已检查 223 个顶层 JAR 的 CRC、运行库、NeoForge 声明和内嵌依赖。旧版与新版都出现的三条 Minecraft 1.21 范围由 FML 的 1.21.1 兼容规则覆盖。Connector 与实际 Mixin 注入仍须启动验证。

## 新增

- [createdieselgenerators-1.21.1-1.3.16.jar](https://www.curseforge.com/minecraft/mc-mods/create-diesel-generators/files/9739370)
- [simurail-0.1.11-mc1.21.1.jar](https://www.curseforge.com/minecraft/mc-mods/create-simurail/files/10520816)
- [advanced_tfc_info-1.2.0-1.21.1.jar](https://www.curseforge.com/minecraft/mc-mods/advanced-tfc-info/files/9373901)
- [tfc-scales-0.1.0.jar](https://www.curseforge.com/minecraft/mc-mods/tfc-scales-alloy-calculator/files/9398870)

模拟铁道 0.1.11 为 Beta。

## 移出

- simulatedcoasters-0.1.5.jar
- jei_swift_copy-1.0.0-1.21.1.jar
- chatanimation-neoforge-1.3.1+mc1.21.jar

旧存档需要先迁移过山车方块和物品。本轮保留了原任务和脚本，过山车三项任务暂时缺少对应物品。

## 已更新

| 模组 | 原版本 | 当前版本 |
| --- | --- | --- |
| Farmers TFC | 2.1.7 | [2.1.8](https://www.curseforge.com/minecraft/mc-mods/farmers-tfc/files/9573212) |
| FirmaLife | 3.0.14 | [3.0.16](https://www.curseforge.com/minecraft/mc-mods/firmalife/files/9399547) |
| FancyMenu | 3.8.1 | [3.11.2](https://www.curseforge.com/minecraft/mc-mods/fancymenu/files/10203525) |
| TerraFirmaCraft | 4.2.9 | [4.2.16](https://www.curseforge.com/minecraft/mc-mods/terrafirmacraft/files/9569280) |
| TFC Eratosthenes | 4.0.0 | [4.0.1](https://www.curseforge.com/minecraft/mc-mods/tfc-eratosthenes/files/9628261) |
| TFC Glass Workshop | 0.0.2 | [0.0.3](https://www.curseforge.com/minecraft/mc-mods/tfc-glass-workshop/files/9375542) |
| Climbable Ropes for Create Aeronautics | 2.1.1 | [2.2.3](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-climbable-ropes/files/9733043) |
| Create Aeronautics | 1.3.1 | [1.3.3](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics/files/9711672) |
| Create Aeronautics: Throwable Rope Connector | 0.4.3 | [0.5.1](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-throwable-rope-connector/files/9781672) |
| Create Cosmonautics | 26.08.307 | [26.12.310](https://www.curseforge.com/minecraft/mc-mods/create-cosmonautics/files/10195088) |
| Sable | 2.0.5 | [2.0.7](https://www.curseforge.com/minecraft/mc-mods/sable/files/10459668) |
| Roxy | 0.2.0 | [0.4.2.1](https://www.curseforge.com/minecraft/mc-mods/roxy/files/9739751) |
| Kaleidoscope Contraption | 1.0.3 | [1.0.4](https://www.curseforge.com/minecraft/mc-mods/kaleidoscope-contraption/files/9043908) |
| Kaleidoscope Cookery | 1.4.1 | [1.7.0](https://www.curseforge.com/minecraft/mc-mods/kaleidoscope-cookery/files/9788736) |
| Kaleidoscope TFC Cookery | 1.2.5 | [1.4.1](https://www.curseforge.com/minecraft/mc-mods/kaleidoscope-tfc-cookery/files/9115679) |
| Carry On | 2.2.6.13 | [2.2.8](https://www.curseforge.com/minecraft/mc-mods/carry-on/files/10506458) |
| Cold Sweat | 2.4.2 | [2.4.5](https://www.curseforge.com/minecraft/mc-mods/cold-sweat/files/9391557) |
| Cold Sweat: Altitude | 0.7.0 | [0.8.2](https://www.curseforge.com/minecraft/mc-mods/cold-sweat-altitude/files/9409293) |
| KubeJS TFC | 2.0.2 | [2.1.0](https://www.curseforge.com/minecraft/mc-mods/kubejs-tfc/files/8841292) |
| TFC + IE Crossover | 2.1.3 | [2.2.0](https://www.curseforge.com/minecraft/mc-mods/tfc-ie-crossover/files/10107768) |
| TFC Cold Sweat | 2.1.2 | [2.1.3](https://www.curseforge.com/minecraft/mc-mods/tfc-cold-sweat/files/9339538) |
| TFC Ore Washing | 1.1.4 | [1.1.7](https://www.curseforge.com/minecraft/mc-mods/tfc-ore-washing/files/10073964) |
| Create Aeronautics: Automated Logistics | 0.6.2 | [0.7.0](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-automated-logistics/files/9184782) |
| Create Aeronautics: Transmission & Linkage | 0.2.7 | [0.2.9](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-transmission-linkage/files/9392020) |
| TFC Sable Rivers | 0.1.0 | [0.1.1](https://www.curseforge.com/minecraft/mc-mods/tfc-sable-rivers/files/9024819) |
| Reese's Sodium Options | 2.2.3 | [2.2.9](https://www.curseforge.com/minecraft/mc-mods/reeses-sodium-options/files/10158855) |
| Sodium | 0.8.13-beta.1 | [0.8.15](https://www.curseforge.com/minecraft/mc-mods/sodium/files/10139633) |
| Sodium Extra | 0.9.3 | [0.9.7](https://www.curseforge.com/minecraft/mc-mods/sodium-extra/files/10140836) |
| Iceberg (Neo/Forge) | 1.3.2 | [1.3.3](https://www.curseforge.com/minecraft/mc-mods/iceberg/files/10170717) |

## 备份

[原文件和变更清单](../instance-backups/before-1.1.0-20261223-1004/changes.json) 中记录有前后文件名与校验值。备份目录含本次替换及移出的 32 个原 JAR、原版本 JSON、PCL 设置、options.txt、config 与 kubejs。未改动的模组保留在实例中。
