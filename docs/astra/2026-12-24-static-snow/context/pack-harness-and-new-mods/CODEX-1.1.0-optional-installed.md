# TFCR2 1.1.0 · 本轮模组安装记录

## 当前实例 tfcr211 · 2026-12-23 13:17 崩溃跟进

NeoForge 21.1.268，现有 256 个顶层 JAR。所选 29 项保留 28 项。单人世界玩家移动时，13 号 Sable Drydock 4.288 注入 Sable 碰撞方法的代码触发 VerifyError。用户确认移出 13 号后可进世界、走动和跳跃。已删除隔离的干船坞 JAR 与 tfcr211 中的两个专用配置。保留模拟铁道和载具传动所需的 Synaxis。见 [PCL 106 项更新评估](1.1.0-pcl106.html)。

[崩溃报告](../instance-backups/disabled-drydock-20261223-1317/crash-2026-12-23_13.17.23-server.txt) · [改动前的存档备份](../instance-backups/disabled-drydock-20261223-1317/saves/)

## 原安装记录

2026-12-23　·　TerraFirma Rebirth 2　·　Minecraft 1.21.1　·　NeoForge 21.1.267

已将清单中的 29 项和 6 个依赖直接安装到本机实例，移出 Advanced TFC Info 1.2.0。223 个顶层模组文件变为 257 个。WATUT、CoroUtil 和关闭的 Voxy 总开关均保留。本轮未启动游戏，原发行包及服务端未修改。

## 需要实测的地方

- 10 重锚和 Untamed Wilds CE 1.2 都要求 NeoForge 21.1.267，已按[官方安装器](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.267/)升级。原 21.1.262 运行库仍在。
- 41 上游 [0.1.3](https://modrinth.com/mod/createsableoptimization/version/MOg2732P) 的范围只允许 Sable 2.0.5 和 Simulated 1.3.2。使用[该项目源码](https://github.com/TeutonStudio/CreateSableOptimization/tree/0a9a8bff347b0ed5f2db04fa50da3f90de1a66f4)，针对本包 Sable 2.0.7、Simulated 1.3.3 和 Create 6.0.10 本地重编为 0.1.3-tfcr.1，固定对应的物理依赖版本，保留原作者与许可证。上游三个接口测试通过，尚需实测对接齿轮传动、脱离与重连。请勿将本地版本误标为官方发行版。
- 02 压舱物的 NeoForge 原始范围为 [21.0.0-beta,21.1.227)。FML 4.0.45 的 VersionSupportMatrix 在 MC 1.21.1 上额外匹配 21.0.166。保留原 JAR，需在实际客户端确认配重方块正常。AstikorCarts、Iris、JEI 仍沿用 1.21 兼容规则。
- 检查了 JAR 完整性、文件摘要、顶层模组 ID、嵌套依赖和版本声明。声明检查不能保证 Mixin、脚本、世界生成和旧存档兼容。优先新建测试世界，进入后复查加热工作盆的 JEI 页面，再看油藏和动物生成。

## 已安装的项目

| 编号 | 选项与来源 | 实际文件 |
| --- | --- | --- |
| 01 | [航程表](https://www.curseforge.com/minecraft/mc-mods/create-odometer/files/10530550) | create-odometer-neoforge-1.21.1-1.3.0.jar |
| 02 | [分层压舱物](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-ballast/files/8870309) | ballastmod-0.1.1.jar |
| 03 | [航空电子设备](https://modrinth.com/mod/create-avionics/version/QTGboHDn) | create_avionics-neoforge-1.21.1-0.8.3.jar |
| 05 | [飞艇时刻表](https://www.curseforge.com/minecraft/mc-mods/create-airship-timetable/files/10363582) | airshiptimetable-0.2.0.jar |
| 06 | [远程摄像机](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-camera/files/10351029) | create-aeronautics-camera-neoforge-1.21.1-0.1.0.jar |
| 07 | [汽笛与喇叭](https://modrinth.com/mod/create-horns-n-whistles/version/ew6Nr8Ci) | horns-and-whistles-neoforge-0.3.0-beta.2.jar |
| 08 | [山地索道](https://www.curseforge.com/minecraft/mc-mods/create-cablecars/files/9849211) | cablecars-1.1.2.jar |
| 09 | [舰桥地图桌](https://modrinth.com/mod/epic-map-table-create-aeronautics/version/FkKUqiaz) | maptablesable-1.21.1.7.jar |
| 10 | [重锚](https://www.curseforge.com/minecraft/mc-mods/create-heavy-anchor/files/9827431) | heavyanchor-1.2.5.jar |
| 12 | [载具传动](https://www.curseforge.com/minecraft/mc-mods/create-powertrain/files/10143346) | createpowertrain-0.3.1-release.jar |
| 13 | [载具干船坞](https://www.curseforge.com/minecraft/mc-mods/sable-drydock/files/9647637) | sable-drydock-4.288.jar |
| 14 | [实体加油机](https://modrinth.com/mod/create-western-pump/version/IG2fg4Dn) | westernpump-0.0.14.jar |
| 15 | [动态软管](https://www.curseforge.com/minecraft/mc-mods/simulated-hoses/files/10117984) | simulatedhoses-0.1.8c-beta.jar |
| 16 | [航空柴油供油](https://www.curseforge.com/minecraft/mc-mods/aeronautical-diesel/files/8884266) | aeronautical_diesel-1.1.0.jar |
| 17 | [沉浸柴油发电兼容](https://www.curseforge.com/minecraft/mc-mods/create-diesel-compat-ie-diesel-generator/files/8394202) | dieselcompat-1.0.0.jar |
| 18 | [地下油藏](https://www.curseforge.com/minecraft/mc-mods/createundergroundoildeposits/files/10364089) | cdgoillakes-3.0.0.jar |
| 19 | [铁匠蓝图](https://www.curseforge.com/minecraft/mc-mods/tfc-blacksmiths-blueprint/files/9302672) | tfcblacksmithsblueprint-0.1.0.jar |
| 20 | [锻造记忆](https://www.curseforge.com/minecraft/mc-mods/tfcforgememery/files/9302806) | tfcforgememory-1.1.1.jar |
| 21 | [橡果与季节采集](https://modrinth.com/mod/a-handful-of-acorns/version/jyT5XPcO) | ahandfulofacorns-1.21.1-1.2.jar |
| 22 | [聚落邮政](https://www.curseforge.com/minecraft/mc-mods/firma-post/files/10292113) | firmapost-1.0.0-1.21.1.jar |
| 23 | [手作钓鱼](https://www.curseforge.com/minecraft/mc-mods/hands-on-tfc-fishing/files/10459743) | handson_tfc_fishing-1.3.2-1.21.1.jar |
| 24 | [刮皮刀](https://modrinth.com/mod/tfc-scraping-knives/version/jqmOjXSW) | tfcscraping-2.0.0.jar |
| 25 | [野外屠宰](https://www.curseforge.com/minecraft/mc-mods/tfc-field-butchery/files/10383411) | tfc-field-butchery-1.21.1-0.1.0-beta-gpl.jar |
| 29 | [地形预览定位](https://www.curseforge.com/minecraft/mc-mods/genviewer-marker/files/10077137) | genviewermarker-1.0.0-1.21.1.jar |
| 33 | [矿石自动标点](https://www.curseforge.com/minecraft/mc-mods/tfc-ore-waypoint/files/9460293) | tfc_sample_tracker-1.0.0.jar |
| 38 | [载具冻结杖](https://modrinth.com/mod/create-aeronautics-freeze-staff/version/Le0rbuZ0) | freeze_staff-1.0.4.jar |
| 39 | [遗失载具定位](https://modrinth.com/mod/sablefinder/version/Do5zL35S) | sablefinder-1.3.11.jar |
| 40 | [Sable 实体追踪优化](https://modrinth.com/mod/sable-optimized-entities/version/hdCG5PKa) | sable_optimized_entities-0.1.1.jar |
| 41 | [Sable 对接兼容优化](https://github.com/TeutonStudio/CreateSableOptimization/tree/0a9a8bff347b0ed5f2db04fa50da3f90de1a66f4) | CreateSableOptimization-0.1.3-tfcr.1.jar |

## 配套依赖

| 名称与来源 | 用途 |
| --- | --- |
| [synaxis-1.7.0.jar](https://www.curseforge.com/minecraft/mc-mods/synaxis/files/10238295) | 12 载具传动与 13 干船坞 |
| [diegesis-neoforge-1.21.1-1.0.0-beta.28.jar](https://www.curseforge.com/minecraft/mc-mods/diegesis/files/10422014) | 23 手作钓鱼 |
| [UntamedWilds-CE-1.2.jar](https://www.curseforge.com/minecraft/mc-mods/untamed-wilds-ce/files/10530073) | 25 野外屠宰的动物来源 |
| [owo-lib-neoforge-0.12.15.6-beta.1+1.21.jar](https://modrinth.com/mod/owo-lib/version/wbdHEItB) | 39 遗失载具定位 |
| [kotlinforforge-5.13.0-all.jar](https://modrinth.com/mod/kotlin-for-forge/version/9ZlVvei8) | 41 对接兼容的 Kotlin 加载器 |
| [citadel-2.7.1-1.21.1.jar](https://www.curseforge.com/minecraft/mc-mods/citadel/files/8458935) | Untamed Wilds CE 的依赖 |

## 回退依据

[备份清单](../instance-backups/before-optional-29-20261223-1132/changes.json) 包含调整前后全部顶层 JAR 的 SHA-256 和新增文件的来源。备份文件夹另存有 saves、config、kubejs、options.txt、原加载配置、移出的模组和 [41 号的测试记录](../instance-backups/before-optional-29-20261223-1132/cso/junit.log)。需要回退时，先关闭游戏并保全测试期间新产生的进度。
