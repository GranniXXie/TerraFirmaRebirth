# 群峦重生 2 · 1.1.0 新增模组选型

2026-12-23　｜　Minecraft 1.21.1　｜　NeoForge 21.1.248　｜　调研稿，未改实例

**原首批 3 项保留，物理列车另设验证组。** 柴油动力负责中后期工业，原首批另外两项分别解决找不到资源和算错合金的问题。若群峦主模组升级暂缓，就先测柴油动力和旧版信息附属。保留 1.0 存档副本作为对照。

> **航空学补充调研**　优先试 [Simurail 与自动物流 0.7.0](1.1.0-physical-rail.md)。新版飞艇站已能显示站况与排队，独立飞艇时刻表仅在需要预计到站分钟数时再试。

| 顺序 | 选项 | 新玩法与价值 | 入包条件 |
| --- | --- | --- | --- |
| 必加 | [机械动力：柴油动力 1.3.16](https://www.mcmod.cn/class/10727.html) | 让油田、炼厂和载具形成一条运输线。用柴油为偏远矿区和港口提供旋转动力 | 先验证固定设备、容器和热源。大型引擎装上物理载具要另过稳定性测试 |
| 首测 | [Advanced TFC Info 1.2.0](https://www.curseforge.com/minecraft/mc-mods/advanced-tfc-info/files/9373901) | 客户端增加矿脉、作物气候、淘洗、灯油和饮品信息。优先核对玩家问过的可可、工业大麻、黄铁矿、白沙 | 要求 TFC ≥ 4.2.12。对照服务器实际数据、JEI 及 EMI，看不到或误导则不放行 |
| 首测 | [TFC Scales 0.1.0](https://www.curseforge.com/minecraft/mc-mods/tfc-scales-alloy-calculator/files/9398870) | 青铜天平放入九组矿料，预估比例和产量，适合把经验传给新玩家 | TFC ≥ 4.2.11 且 < 4.3。检查 100 mB/锭、贫富矿和自定义合金。原配方要黄铜机件、链及双层青铜薄板，需决定能否提前到更有用的阶段 |
| 备选 | [Create: Airship Timetable 0.2.0](https://www.curseforge.com/minecraft/mc-mods/create-airship-timetable) | 在飞艇站用显示链接和翻板显示器报到站时间。沿用包内 Automated Logistics 0.6.2，不再加一套运输系统 | 早期 Beta，物流附属缺少官方 API。核对等货时的最早到达提示、班次恢复、/airships 可见范围和服务器耗时 |

### 一条值得做的任务线

**海岸油田 → 内陆炼厂 → 飞艇补给站**。第一座油井先靠现有生物柴油或机械传动启动，避免“要油才能采第一桶油”。玩家在海岸找到储量，装船或空运原油，把柴油送去矿场，汽油集中储存并安排消耗出口。最后一站接上现有物流飞艇，显示下一班到站时间。先用现有泵、储罐、流体接口与红石做停机坪，验证能否可靠补给。若接驳操作仍然麻烦，再考虑加油机。

建议保留两条各有用途的能源路线。农业线沿用沉浸工程的可再生生物柴油，高功率燃料保留专属用途。石化线强调高输出和远距离补给。不要直接让普通汽油成为超级加热燃料。首批任务可做勘测、首桶蒸馏、停机再启动、往返补给四步，优先奖励显示链接或管件。

## 柴油动力的接入重点

[CurseForge 文件 9739370](https://www.curseforge.com/minecraft/mc-mods/create-diesel-generators/files/9739370) 与 [Modrinth 文件 yzsE99E2](https://modrinth.com/mod/create-diesel-generators/version/yzsE99E2) 的文件摘要一致。选用 2026-11-21 的 1.21.1-1.3.16。JAR 声明 NeoForge ≥ 21.1.174、Create ≥ 6.0.7 且 < 6.1.0。本包 Create 6.0.10 在范围内。两端未见柴油动力主 JAR，但都留有三份配置和相关配方脚本。用新版默认配置与旧值做差异核对，尤其是可燃物爆炸、油量和引擎设置。

| 优先级 | 查到的具体情况 | 处理建议 |
| --- | --- | --- |
| P0 | 新模组的 compacting/plant_oil 和[本包电力学脚本](https://github.com/GranniXXie/TerraFirmaRebirth/blob/aa3bdb285538ac4e21471b9449abe24d81ed6270/kubejs/server_scripts/recipes/electroenergetics.js#L22-L29)都用 c:seeds 压出 100 mB 油，却输出不同流体 | 只保留现有沉浸植物油输出。核对两端运行时标签、JEI 和实际压盆结果，保留旧桶和存量油消耗路径 |
| P0 | 柴油动力搅拌用 100 mB 植物油和 100 mB 乙醇产 200 mB 自有生物柴油。[本包炼油厂](https://github.com/GranniXXie/TerraFirmaRebirth/blob/aa3bdb285538ac4e21471b9449abe24d81ed6270/kubejs/server_scripts/recipes/ie/biodiesel.js#L27-L36)脚本是 8 + 8、硝石粉催化、产出 16 × 20 mB，单位原料产量相差 20 倍 | 保留原包炼油厂作为生物柴油主入口，先关闭重复搅拌路线。查新发酵乙醇接入 c:ethanol 后的产能，再测每桶总做功。倍率需实测，不能靠同名流体推算 |
| P0 | [便携引擎脚本](https://github.com/GranniXXie/TerraFirmaRebirth/blob/aa3bdb285538ac4e21471b9449abe24d81ed6270/kubejs/server_scripts/portable_engine_fill.js)有自己的燃料表和点火逻辑，另有两份燃料数据映射 | 若开放新油，脚本和 engine_fuel、super_engine_fuel 同步复核。先测普通柴油，不给超级模式。测灌入、扣油、停机、重登、物理化和拆解，排除双扣或无耗运转 |
| P0 | [上游 #362](https://github.com/george8188625/Create-Diesel-Generators/issues/362) 和 [#379](https://github.com/george8188625/Create-Diesel-Generators/issues/379) 是 1.3.14、1.3.15 搭配 Sable 2.0.3 的移动结构崩溃反馈。当前包为 Sable 2.0.5 | 在独立服分普通、模块化、大型三类测，含装配、转向、卸载重载、长途飞行及回收。若大型引擎失败，保留地面炼化，先限制问题组合。与 F008 蓝图缺块分开验证 |
| P0 | [#412](https://github.com/george8188625/Create-Diesel-Generators/issues/412) 报告 1.3.16 中植物油异常超级加热工作盆。[#416](https://github.com/george8188625/Create-Diesel-Generators/issues/416) 报告同版模块扩建时燃油消失 | 分别比对红石、阀门与锅炉热源，核对 F022。记下扩建前后所有油箱总量。旧版报告和当前版报告均未在本包实测 |
| P1 | [默认富油群系](https://github.com/george8188625/Create-Diesel-Generators/blob/1.21.1/src/main/resources/data/createdieselgenerators/tags/worldgen/biome/oil_biomes.json)列 16 个原版群系。[储量逻辑](https://github.com/george8188625/Create-Diesel-Generators/blob/1.21.1/src/main/java/com/jesz/createdieselgenerators/world/OilChunksSavedData.java)还会计算普通区块，不能推断群峦世界无油 | 在同种子旧区块、新区块，分别对照海岸、深海、内陆各一组。先用默认值测有油率和无限油占比，再试 tfc:coastal_dunes 与 tfc:deep_ocean。不要先把全部海洋设为富油区 |
| P1 | 100 mB 原油在普通加热下给柴油、汽油各 50 mB，超级加热各 75 mB。两个出口任一堵塞都值得测 | 对照满罐、断电、重启、自动输出和副产物处理。检查高温收益是否绕过燃料科技，持续运行观察 MSPT |
| P1 | 普通柴油机指定磨制黑石台阶，扫描器和蒸馏控制器使用原版时钟。电力学和沉浸工程都带铜线切割兼容配方。[现有脚本](https://github.com/GranniXXie/TerraFirmaRebirth/blob/aa3bdb285538ac4e21471b9449abe24d81ed6270/kubejs/server_scripts/recipes/fluid_bucket_fixes.js#L15)已尝试移除压模铁桶 | 从生存材料反查首台机器，复核 F032、F033、F062 和铜板去向。只补实际断点。验证木桶、钢桶、油罐和注液器的余量及返还容器 |

## 四语、性能与升级顺序

- **先定基线。** 记录 1.0 的服务器 MSPT 与客户端 JEI 启动情况。柴油动力先单独上副本，TFC 升到 4.2.16 后再逐项试信息附属与天平。若确实需要预计到站分钟数，再测独立飞艇时刻表。已有[反馈清单](1.1.0-feedback.md)的冬季卡顿、F122 自动化掉 TPS 各自测，避免把原有问题误算成新增模组造成。
- **客户端数据需要对照。** [Advanced TFC Info](https://www.curseforge.com/minecraft/mc-mods/advanced-tfc-info)按本地数据展示，不能保证反映服务器专属覆盖。核对 F107 可可、F120 工业大麻、F110 黄铁矿和 F048 淘洗，分别检查 JEI 与 EMI 下配方是否可见。若主模组不升，[Modrinth 1.1.0](https://modrinth.com/mod/advanced-tfc-info/version/9mFGf5dM)要求 TFC ≥ 4.2.8，可作旧版对照，两个版本绝不能并装。
- **天平先测已知结果。** 用黄铜等简单合金核对矿量，再测贫矿、富矿、锭和扩展合金。确认未知材料、取出与重登无损。天平不能代替 F108 的中文手册修正，尤其不要预设它能模拟所有二次合金。
- **按四语发包。** 前三项按模组英文语言文件对照，暂缺中文 12、俄文 58、西文 356 个对应键。若再加时刻表，三种语言分别多 10 个键。已有翻译也须校对，另查硬编码、思索和手册。中英俄西四份任务 3DD999F93EBE72F0 都需检查，中文当前写生物柴油是最强液体燃料，调整为用途说明。
- **官服放行。** 固定区块、玩家数、天气与产量，记录空载、生产、移动、停机恢复时的 MSPT 中位数及 P95。先测一台，再测多人同场。发生崩溃、吞物、复制或停机仍有动力时，停止该组合测试并保留日志。

## 其他有意思的选择

- **工坊传承。** [铁匠蓝图](https://www.curseforge.com/minecraft/mc-mods/tfc-blacksmiths-blueprint)可以让玩家设计、记录和复用锻造步骤，但还要 [TFC ForgeMemory](https://www.curseforge.com/minecraft/mc-mods/tfcforgememery)。留到二期，避免同时引入天平、工艺记录和锻造自动化。
- **聚落邮政。** [Firma Post](https://github.com/Travelboy22/FirmaPost)适合官服的订单和书信。可优先试只传订单、货物仍由飞艇运输的玩法。需要确认能否限制包裹及跨区配送。
- **轻量导航。** [GenViewer Marker](https://github.com/Travelboy22/GenViewerMarker)给原有世界预览加自身位置和朝向。已安装的 GenViewer 2.1.2 满足声明要求。若当前主要靠 JourneyMap 找路，可跳过。
- **暂不加天气、地下油藏和新行星。** [天气系统](https://modrinth.com/mod/tfc-weather-systems-realistic-weather-for-terrafirmacraft)会增加冬季排障变量，[地下油藏](https://www.curseforge.com/minecraft/mc-mods/createundergroundoildeposits)涉及旧档资源分布。先确认航空学与宇航学的高度过渡 F123，再评估太空扩展。工具焊接修复 Q04 也更适合先做本包配方原型。

## 候选文件核对表

检索截至 2026-12-23。以近几个月为主，也保留少数较早的对照项。按 1.21.1 和 NeoForge 筛选，CurseForge 经 CurseTools 索引得到 1082 个站内不同项目，Modrinth API 得到 533 个。关键词含 TFC、TerraFirmaCraft、FirmaLife、Diesel、Aeronautics、Sable、Cosmonautics。检索命中含无关条目、已装项目和跨站重复。通过 MC 百科核对[柴油动力](https://www.mcmod.cn/class/10727.html)、[航空学](https://www.mcmod.cn/class/26350.html)及中文名称，结合 GitHub 开源仓库、上游问题和主仓库脚本筛选。

下表精查了 30 个候选项目的 31 个版本。链接指向具体版本。语言栏为**中 / 英 / 俄 / 西**四语与英文基准交集的键数，0 也可能代表没有标准语言文件。文件大小、依赖声明和资源检查无法证明实际性能、存档兼容或翻译质量。

| 建议 | 候选与上游文件 | 语言键数 | 取舍理由 |
| --- | --- | --- | --- |
| 必加 | [Create: Diesel Generators 1.21.1-1.3.16](https://modrinth.com/mod/create-diesel-generators/version/yzsE99E2) | 293/293/286/0 | 保留采油、蒸馏、发动机。统一植物油与生物柴油，查移动结构和热源。 |
| 首测 | [Advanced TFC Info 1.2.0-1.21.1](https://www.curseforge.com/minecraft/mc-mods/advanced-tfc-info/files/9373901) | 51/51/0/0 | 优先用这个 CF 版本。客户端的 JEI 类别能回应找矿、种植和淘洗问题，需 TFC 4.2.12 以上。 |
| 首测 | [TFC Scales (Alloy Calculator) 0.1.0](https://www.curseforge.com/minecraft/mc-mods/tfc-scales-alloy-calculator/files/9398870) | 0/12/12/0 | 配矿变成工作台上的操作。测试自定义合金与取放数据。要求 4.2.11 至 4.3 之前。 |
| 备选 | [Create: Airship Timetable 0.2.0](https://www.curseforge.com/minecraft/mc-mods/create-airship-timetable/files/10363582) | 0/10/0/0 | 现有物流站加到站板。测试停靠排队、非定时等候、跨区块和非管理员的信息可见范围。 |
| 可选替补 | [GenViewer Marker 1.0.0](https://www.curseforge.com/minecraft/mc-mods/genviewer-marker/files/10077137) | 0/42/0/0 | 复用已有 GenViewer 2.1.2。仅在玩家确实用它看地形且找不到自身位置时加。 |
| 可选替补 | [Create: Western Pump 0.0.14](https://modrinth.com/mod/create-western-pump/version/IG2fg4Dn) | 0/47/0/0 | 实体加油机很应景。先试 Create 原生泵管。配方写死机械动力黄铜锭、铜板和干海带块，关联 F032。 |
| 二期 | [TFC Blacksmith’s Blueprint 0.1.0](https://www.curseforge.com/minecraft/mc-mods/tfc-blacksmiths-blueprint/files/9302672) | 30/30/0/0 | 绘制锻造步骤图再交给杵锤，有传承感。Beta，另需 TFC ForgeMemory。测锻造加成、耐久和生产速度。 |
| 二期 | [TFCForgeMemery 1.1.1](https://www.curseforge.com/minecraft/mc-mods/tfcforgememery/files/9302806) | 2/2/0/0 | 记录已经锻过的步骤。对应蓝图前置，单装前先确认是否显著减少重复劳动。 |
| 二期 | [A handful of acorns 1.21.1-1.2](https://modrinth.com/mod/a-handful-of-acorns/version/jyT5XPcO) | 24/24/0/0 | 季节采集有特色。先验证 AFC 树种、腐败和料理用途，若只增加食材条目则不加。 |
| 二期 | [Firma Post 1.0.0](https://www.curseforge.com/minecraft/mc-mods/firma-post/files/10292113) | 0/160/0/0 | 适合聚落通信。包裹可能弱化飞艇货运，且 F121 待查。优先考虑只用书信或限制货物。 |
| 二期 | [Hands-On TFC Fishing 1.3.2](https://www.curseforge.com/minecraft/mc-mods/hands-on-tfc-fishing/files/10459743) | 0/236/231/0 | 有手作鱼竿和抛钓过程。需要 Diegesis 与 TFC 4.2.16，先解决水域、附属和本地化成本。 |
| 二期 | [Simulated: Hoses 0.1.8c-beta](https://www.curseforge.com/minecraft/mc-mods/simulated-hoses/files/10117984) | 0/86/0/0 | 动态油管很适合停机坪。版本为 Beta，移动接头、断开和跨区块都要测。先试静态补给。 |
| 二期 | [Create Aeronautics: Compact Controls 1.0-pre-release](https://modrinth.com/mod/create-aeronautics-compact-controls/version/o6WSuJTg) | 0/118/0/0 | 小驾驶舱有价值。属预发布，先盘点现有驾驶、仪表和控制方块。 |
| 二期 | [tfc scraping knives 2.0.0](https://modrinth.com/mod/tfc-scraping-knives/version/jqmOjXSW) | 0/22/0/0 | 加快刮皮。先确认前期耗时真的集中在刮皮，再评估专用工具是否值得一项新依赖。 |
| 管理测试 | [Create Aeronautics: Freeze Staff 1.0.4](https://modrinth.com/mod/create-aeronautics-freeze-staff/version/Le0rbuZ0) | 0/17/0/0 | 暂停载具逻辑，不能据此认定能修复蓝图。观察解冻后动力、燃料、区块恢复和使用权限。 |
| 性能对照 | [Sable: Optimized Entities 0.1.1](https://modrinth.com/mod/sable-optimized-entities/version/hdCG5PKa) | 0/0/0/0 | 只有采样指向 Sable 实体追踪时才做服端 A/B。不能代替融雪与灌装机采样。 |
| 管理测试 | [sableFinder 1.3.11](https://modrinth.com/mod/sablefinder/version/Do5zL35S) | 0/198/0/0 | 查找遗失载具，需 owo。先评估权限、隐私和搜索范围，避免公布全服坐标。 |
| 旧版对照 | [Advanced TFC Info 1.1.0-1.21.1](https://modrinth.com/mod/advanced-tfc-info/version/9mFGf5dM) | 51/51/0/0 | 这是 Modrinth 上查到的 1.1.0。若保持 TFC 4.2.9 可试，同一 mod ID 只选一个版本。 |
| 互斥选项 | [TFC Ore Tooltips 4.3.0](https://modrinth.com/mod/tfc-ore-tooltips/version/252yxVOl) | 6/19/19/19 | 仅需矿石提示时选。中译键不齐。与 Advanced TFC Info 在找矿上重叠。 |
| 互斥选项 | [TFC Info Integration 1.21.1-0.1.0-beta.2](https://modrinth.com/mod/tfc-info-integration/version/Ulyoguvl) | 170/170/0/0 | 信息显示的另一方案。先比较本包 JEI 与 EMI 的实际展示，不叠信息模组。 |
| 暂缓 | [JEI Plugin for TFC 0.1.0-beta](https://www.curseforge.com/minecraft/mc-mods/jei-plugin-for-tfc/files/10350934) | 0/4/0/0 | 功能和 Advanced TFC Info 重叠。需 JEI 19.64.0.455 以上，本包 19.44.0.401 未达标。 |
| 暂缓 | [TFC Ore Waypoint 1.0.0](https://www.curseforge.com/minecraft/mc-mods/tfc-ore-waypoint/files/9460293) | 0/0/0/0 | 自动打点挤占手动勘探和地图记录玩法，优先提供地质线索。 |
| 暂缓 | [Create: Aeronautical Diesel 1.1.0](https://www.curseforge.com/minecraft/mc-mods/aeronautical-diesel/files/8884266) | 0/14/0/14 | 独立供油组件与现有便携引擎附属、脚本职责重叠。若要换架构再单独比较。 |
| 暂缓 | [Create Diesel Compat (IE Diesel Generator) 1.0.0](https://www.curseforge.com/minecraft/mc-mods/create-diesel-compat-ie-diesel-generator/files/8394202) | 0/0/0/0 | 主要通过流体标签和发电机配方实现，优先沿用本包数据包统一定价。 |
| 暂缓 | [Create: Underground Oil Deposits 3.0.0](https://www.curseforge.com/minecraft/mc-mods/createundergroundoildeposits/files/10364089) | 0/0/0/0 | 引入地下油藏生成。旧地图和 TFC 地质都要验证，第一版用主模组区块储量。 |
| 暂缓 | [Aeronautics Hot Air Burner Fuel 0.1.1](https://modrinth.com/mod/aeronautics-hot-air-burner-fuel/version/30ZhrtMW) | 0/0/0/0 | 热气球改用燃料有趣，但本包已有热气球修正，F123 高空物理需先确立基线。 |
| 暂缓 | [CreateSable Optimization 0.1.3](https://modrinth.com/mod/createsableoptimization/version/MOg2732P) | 0/0/0/0 | 侧重对接系统的齿轮兼容，依赖 Simulated 1.3.2 与 Sable 2.0.5 的窄版本范围。不是通用性能修复。 |
| 暂缓 | [Epic Map Table-Create Aeronautics 1.21.1.7](https://modrinth.com/mod/epic-map-table-create-aeronautics/version/FkKUqiaz) | 0/5/0/0 | 舰桥实体地图好看，但已有 JourneyMap、共享地图和 GenViewer。先评估渲染开销。 |
| 暂缓 | [TFC: Field Butchery 0.1.0-beta](https://www.curseforge.com/minecraft/mc-mods/tfc-field-butchery/files/10383411) | 0/50/0/0 | 野外屠宰很契合主题，但还要 Untamed Wilds，牵涉肉食、制革、屠宰掉落和腐败。 |
| 暂缓 | [TFC Heat Treatment 1.1](https://modrinth.com/mod/tfc-heat-treatment/version/JnTwoCvr) | 38/38/0/0 | 淬火和回火会牵动属性与锻造奖励。玩家 Q04 需要耐久修复，热处理解决不了这个需求。 |
| 暂缓 | [TFCreate Compat 1.0.1](https://modrinth.com/mod/tfcreate-compat/version/Kzhwzley) | 0/55/0/0 | 包内已有 C2TFC 和大量配方脚本，先核对缺口再决定是否引入另一整套兼容。 |
