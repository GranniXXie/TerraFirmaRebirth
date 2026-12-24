# QUEST-MANUAL-1_1 · 1.1.0release 检查点

**分支 `astra/quest-manual-1_1-20261224`，基线 `2fe763f`。** 按用户预算检查点收口，非全部需求完结。`da9cda256f19601e149737fd42da78c58d527538`（任务、四语、Sputnik）及 `e0bee9733d8cef6380b432e8cc3e3d1110403a81`（关联手册、版本、打包说明）已推送。本轮未实机进游戏验收，需外部执行者合并后启动客户端验证。没有部署实例、官服、世界或 JAR，也没有改 tfcr-fixes、配方或保温数值。

## 设计判断

问题不只是字少：有些任务看似有目标却永远匹配不到，有些实操只有一句“自己找教程”，有些说明挂在与目标无关的支路。最影响信任的是玩家做对了也拿不到进度。先修判定、断点、导航，再给新系统一条能跟着走的短链。对可检测物品做自动非消耗检测；对操作结果不谎称能自动判定。可选课不挡原主线，细节、示意和失败诊断留在随时能翻的手册。不用数十个“已读”换奖励。

`Q = config/ftbquests/quests`，`B = kubejs/assets/tfc/patchouli_books/field_guide/<locale>/entries`。核对快照与实例：MC 1.21.1，NeoForge 21.1.268，FTB Quests 2101.1.42，FTB Library 2101.1.41，FTB Filter System 21.1.5，KubeJS build.381。本书没有内联 title/description。`QuestObjectBase` 和 `Quest.getRawDescription` 经 TranslationManager 取 `Q/lang/{zh_cn,en_us,ru_ru,es_es}.snbt` 的 `quest.<ID>.title/quest_desc/quest_subtitle`、`task.<ID>.title`。未写标题的物品节点可继承任务物名，无需造缺键。章节用正数 16 位十六进制字符串、`type: "item"` 配 `item: { count: 1, id: "..." }`、`checkmark`；保留原有 advancement 等类型，未虚构 event。

## 本轮落地

- **F126/F127**：`Q/chapters/770B76471F7F0E60.snbt`，从物理装配器 `0E9454F2656BBB89` 向右 `x=3` 新开 `6A11B10000000001` 至 `6A11B10000000005`。拍摄 → 选手稿和备片 → 打印机贴箱报价、取成片确认 → 幕布/定位块/放映机 → 试投并检查姿态。7 个物品子项、2 个确认项，只有最后给 20 XP。手稿复用，空片和成片同 ID，不能仅据物品名判打印成功。`1F67CB96F0EF37A2` 指路，`5A304CBBF873084F` 静态建筑蓝图与航空摄影双向跳转。
- 四语 `B/tfcr/flight_plans.json` 每语 8 页，7 个原生 spotlight 加排障页，3×3 示例只需 8 幕布+1 定位块，但合成定位块还用一块幕布。厚一格、满矩形、等高直射。`config/sable_schematic_api-server.toml` 和 `sable-schematic-api-projector.toml` 为 4096 块、射线 256 格，不是边长 4096。红石暂停、输出受阻、定位/锥角/移动/胶卷、一整架载具净空、竖向姿态均有提示。投放前 FAILED 与投放成功后缺块 F008 分开，未声称修好物理问题。没用 QQ 截图，后续可补无水印自摄 UI。`kubejs/assets/sable_schematic_api/lang` 每语 76 键，中文仓库已有部分补丁，把“胶片”统一为“胶卷”，空片单独提示，补齐相关状态与按钮。
- **配方界限**：Sable Photomancy 1.0.1 的 10 个 shaped JSON：手稿（纸+Create 空白蓝图）、胶卷（纸/金板/磨制玫瑰石英，一次 8）、照相机/打印机/放映机（精密构件、黄铜板）、底座（安山脚手架/机壳）、幕布（青色陶瓦/黄铜板/框架玻璃板，一次 8）、定位块（幕布/发射器等）、蜂蜜焊枪（电子管、链等）这 9 项要求 Create，包内有 6.0.10；另一个 `sable_schematic_api:blueprint_table` 原料含原版工作台、平滑石，不是打印机。`2fe763f` 实改 `tfcblacksmithsblueprint:blacksmith_design_desk`，不是这两台。`recipes/ender_purge.js` 单独把照相机、放映机、定位块的末影之眼换成恶魂之泪。未见直接移除这十个配方；不要据此保证所有材料可得。尤其独立蓝图桌原版材料、焊枪的链、主线恶魂之泪、自动替换与最终配方图还需 EMI/生存核实；前两件不设任务门槛。
- **D12**：矿工指南 `5F52D8A9F8E1917A`，超级铲 `5262E6B3F0A4C72F` / `14C79DDE3155505E`、大锤 `3BD5B18C86A48A8F` / `485DA4F1CA0F35A1`。`ModFilter.test` 只读 `ResourceLocation.getNamespace()`，旧 `mod(tfcsuperhammer.metal.supershovel)` 和 `mod(tfcsuperhammer.metal.superhammer)` 不可能匹配 `tfcsuperhammer`。改 `item_tag(tfcsuperhammer:supershovels)` 和 `item_tag(tfcsuperhammer:superhammers)`。1.0.5 的 18 个成员均有 `tfc:advanced_shaped_crafting` 的 `result.stack.id`，排除工具头；`copy_forging_bonus` 不要求同组件。全书未见额外 `match_components`、`only_from_crafting` 条件，ItemTask 默认 NONE。原附件缺失，确定修复的是两个有独立证据的坏谓词，不能断言原图就是这两项。
- **F084/F087**：三旧 ID `7C0A57E11B3D9A24 / 3F9D2B44C6E87A15 / 5E1C8A072D4F6B93` 已由 [FB-03CLEAN](RESULT-FB-03CLEAN.md) 删，本轮核验零残留；清除旧过山车配置、JEI 排序、Carry On 旧条目、音效及 modlist 项。Astikor 两旧命名空间不在任务、脚本或必需资源包。Tracks Plus 1.0.6b2 实有小履带，不误删。`081A4C6416F8C6F4` 车站 `086DCB92F2D515AC` → Simurail 物理转向架 `7FB7DE2F975A4095` → 直轨试刹 `4C3A07A84F7C25FE` 可选且与旧链无依赖。P147 未给唯一入口。重写航空和电力 `075AE6BBAE11F698` 开头，说明把手全开放；钛锭 `34FFDE76B445328D` 去掉光影 `3BE8BA6DBF8C0672` 错误门槛，仍需宇航学开篇。移除隐形无条件 1000 XP 占位 `258B0BB6F1CA1F1B`，修复 `tavern.snbt` 三个 `missing_item` 葡萄/酒图标（尾号 03、04、0A）及篝火标题。没重置旧队、换号或自动补奖。
- **链接**：`TextUtils.parseRawText` 需要 SNBT 解码一次后就是合法组件 JSON；去掉多余转义，保留 `clickEvent.open_url` 及 `change_page`（`QuestDescriptionTextField` → OPEN_QUEST，`ID/1`）。`BV1FA411r7GX` 是作曲中文演示（外语 CurseForge），`BV1ck3p6AEDY` 是电力，`BV1y8dZBVEEX` 是航空。QQ 文档与 Discord 按语言保留，mcmod、合集、光影、网易云等 URL 未删改；未请求外站，不保证在线。各语删除 59/61 个无对象键及占位标题，清理双重转义。
- **F129**：`cosmonautics-26.12.310.jar` 的 `SputnikBlock.appendHoverText` 仍有四条 `Component.literal`。`kubejs/client_scripts/sputnik_tooltip.js` 用 `modifyTooltips` 只为 `rocketnautics:sputnik` 注册 `dynamic`，再由 `dynamicTooltips` 对 `event.lines` 按原文替换为四语 `Text.translate`，不按行号清空，不覆盖其它扩展行。F128 原配方 4 避雷针、铁锭和铁块另有 OEI 映射，未提价，待核首次飞控需求、避免循环。
- **版本及蜂箱**：`manifest.json` 仅顶层 version，README 顶部、`modlist.html`、FancyMenu `customization/fance.txt`、首次登录 `event/start.js`、任务欢迎及性能说明、四语 `tfcr/welcome` / `tfcr/pack_changes` 同步 `1.1.0release`，保留历史语义。旧 manifest 的文件和 loader 列表不是 1.1 锁文件。更新摘要收录 Animal Harness 熟悉度与认主、把手、铁路、蓝图、温室蜂箱和抽屉；老客户端关游戏后检查 `config/functionalstorage/functionalstorage-client.toml` 中 `DRAWER_RENDER_RANGE = 10`，更低可保留。
- **打包**：`fl_beehive_greenhouse-1.21.1-1.3.6.jar` 9789 B，SHA-256 `56509a187ec2967048cb06611f1b78877592c92ded92a21526cf8c90d9179568`。见 [local-mods](../../../local-mods/README.md) 和 modlist；MIT 原版权与许可声明须随包（JAR 未附独立声明，分发前向作者获取，不把 `you` 当署名），`overrides/mods/`，双端必装，不入 manifest 或 Git。HardCore 接收标签加木制/野生蜂箱；封闭温室内用室温，不叠加气候站奖励。花、蜂群和其它产蜜条件仍要满足。锄头/Jade 读数滞后可近身 `/flbg refresh`（半径 12，反馈中文）。没有修改实例。

## 复核与未完项（不要二次报修或当作已验收）

- D11：`27E7D972AE5F15B2`、`35EDA0570B25B5B7` 基线已用 `c:glass_blocks/cheap`。按 [FB-03](RESULT-FB-03.md) 该 NeoForge 公共标签有 17 个目标，本次 TFC 产物索引也有玻璃和 16 色染色玻璃。NeoForge 本体不在 mods 扫描集，须进游戏核最终标签。`77D3DFE790706C4E` 接受 `cold_sweat:goat_fur_chestplate` 或 `tfc_coldsweat:wool_chestplate`，`08C79C6017BF4193` 接受毛皮/羊毛布。只发现这两种相应上衣，没有额外 TFC 多种毛皮派克 ID；保留条件并更新副标题。F023 `426E11D4D6257FD2` 已覆盖 `rnr:sett_road_items` 21 个成员及红砖路三件，EMI 的 `tfc:block_mod` 搜索仍待验。
- [FB-03R](RESULT-FB-03R.md) 已处理 F106 铜器 `69A8552ABEA84FCD` 预告，坩埚 `0AD32C7C666A7387` 仍依赖 `008E955FDCA4F0CB`。F115 两个链接 `59F2A555A0BAD713`、`7676D2D8284AF7A7` 均指风箱 `7AD5BC6414AFE439`。F064 `6B782E8668D1B1DC` 等用量沿用前批核对：20 是单板任务目标，不是整炉最低耗材。炉体 8 双板、鼓风口另 1 双板；普通烟囱最少一层 8 单板，每增一层 +8，保温方案每层 12。未实搭。F107 `706A3B314141D990` 已写平均 20–35°C、地下水 220–400 和森林随机条件；`2A25AFA7C429656D`、`36A613F0590DA6C6` 指向烤炉和刀切。
- F108 `metalworking/steel` 第 8 页中文覆盖为纹银，英俄原页也是 Sterling Silver / Стерлинговое серебро。核 `data/tfc/recipe/alloy/weak_blue_steel.json`：黑钢 50–55、钢 20–25、铋铜 10–15、纹银 10–15%，示例 50/25/15/10 合计 100%。**未补西语独立页和四语示例**，西语仍回退英文。
- F015/F125：本地重编 HardCore 的 `thermal_insulation/medium` 含 `#tfc:mud_bricks`、`#firmalifehardcore:reinforced_soils`，high 为 `#firmalife:cellar_insulation`，包数据合并后核对到泥砖 9、加固土 16、高档密封砖系列 6 个方块；门有单独计算。`5D2476EFA33AE63A` 与中文覆盖已写中档 0.55，不升为高档 0.75。
- **温室尚有冲突，检查点未覆盖旧页**：中文 `firmalife/{climate_station,greenhouse,irrigation,planters,cellar}` 已有改写，英文/俄文旧页仍可见，西语缺页回退英文。`CellarDetector`、`CellarTracker` 读取配置，不应把旧手册的 15/5 宣称为当前硬上限：仓库 `config/firmalifehardcore-server.toml` 为 **24/8**，按实服加载值复测。见天屋顶比例 p ≥ 50%，`CellarSpace` 基准 4 + 40p，有效温度 = 基准 + (室外−基准) × (1−平均热阻)。无须旧气候站。合并时同时核 `35EDA0570B25B5B7` 的“必须放盆”措辞与新增蜂箱接收方；本轮仅在四语改动总览提示蜂箱，未重做养蜂章。

## 静态验证

临时 Python 用逐字符状态机及仓库 `check-pack-harness.py` 的词法解析器逐文件检查；用 graphlib 拓扑排序、JSON 解码链接与语言表，横跨所有章节和模板。输出：

```text
SNBT 45 balanced unclosed=0 global IDs 2524 chapters 36 groups 3 quests 759
767 dependencies (55 cross-chapter), 2 quest_links, dangling=0 cycles=0
zh_cn/en_us/ru_ru/es_es 1992 keys each incl 1953 quest/task; missing=0
open_url 12/14/14/14; change_page 4 per locale; URL multisets identical to baseline
Sable 76 keys each; Sputnik 4 tooltip keys each; tool tag outputs 9 + 9
Patchouli 12 JSON / 120 pages / 12 links; invalid categories, types, targets: 0
30 targeted unique IDs checked via en_us or recipe outputs; missing=0
```

- 任务全书包括过滤器显式物品 799 个不同 ID；去掉旧车两 JAR、加入两份 staging 并展开内嵌档案。非原版用语言、产物或物品模型交叉检索，未识别 0，不能替代注册表或生存可达测试。30 项专检为 7 个摄影物品、18 个工具成品、3 个酿酒图标、2 个手册图标；无新 `kubejs:*` 物品。另核底座配方。图标材质与物品判定分开，原有 FancyMenu `back_icon.png` 和 JEI `icons/info.png` 资源路径未在 JAR/本地索引定位，需看 UI。
- `node --check` 两个改动 JS；用 javap 提取四句原文在 Node 模拟列表里验证匹配、颜色、顺序和保留另三行，不等于 Rhino 客户端通过。仓库 Harness 验证含 staging JAR 通过。版本扫描旧标识 0，manifest 除 version 不变。`git diff --check` 通过。台账原有 162 ID 顺序与集合保留，更新 17 项，未新增 `test_passed`。

### 逐章扫描（收口后）

检查点前基线 755 任务、1 无条件、236 纯勾选、34 空描述、12 短描述、221 无显式标题、30 根、18 孤点。短 = 去空白及格式码后 1–16 字符；孤 = 无前置且没有后继，可能是合法独立挑战，不能等同不可达。中英相同且含连续四个英文字母的标题/正文候选 1→0（篝火）；不是翻译质量证明。无条件现为 0。

章|任务|纯勾选|空描述|短|继承标题|根|孤点
---|---:|---:|---:|---:|---:|---:|---:
矿物处理|10|1|0|2|3|0|0
动力设备|21|2|0|0|5|0|0
第三章：铜器时代|21|3|0|0|6|1|0
探险指南|7|6|0|0|1|0|0
物流运输与列车|40|9|0|0|17|1|0
群峦传说的机械动力|10|3|0|0|4|0|0
第五章：铁器时代|23|9|0|0|8|1|0
成就|9|1|0|4|0|7|7
加热与燃料|17|4|0|0|9|0|0
食品保存|15|11|0|0|0|0|0
第二章：石器时代|35|9|0|1|8|0|0
锻造指南|4|4|0|0|1|0|0
流体运输|18|2|0|1|12|0|0
动态结构|30|6|0|0|16|0|0
一些实用的小东西|19|1|0|0|2|0|0
群峦之下|11|6|0|0|2|0|0
农耕指南|29|12|0|0|7|0|0
沉浸工程|41|4|0|0|19|0|0
建筑工指南|18|3|0|0|7|0|0
第一章：蛮荒时代|37|26|0|0|1|0|0
第六章：钢时代|17|2|0|0|8|1|0
矿工指南|38|36|31|0|0|0|0
手工艺指南|47|7|0|1|18|0|0
存储与物流|12|3|0|0|5|0|0
玩前须知|9|9|0|0|0|1|0
大厨指南|60|10|1|1|36|0|0
应力与传动装置|25|10|0|0|12|0|0
机械动力|15|10|0|0|1|0|0
养蜂指南|1|1|0|0|0|1|1
畜牧指南|13|9|0|1|1|0|0
航空学|31|2|0|0|0|12|8
第四章：铜合金时代|13|3|0|0|6|1|0
宇航学|16|2|1|0|1|1|0
冷汗|15|7|0|1|5|0|0
电力工学|20|2|0|0|0|1|1
酿酒指南|12|2|0|0|0|1|0

## 下一批建议（未实施）

1. **P0，约 1–2 人日**：先统一上面的温室、地窖、种植、灌溉与气候站四语页。保留 `#treated_lumber`、`#planters` 等锚点及配方图。按新旧存档实测 15/5 与 24/8 边界、49%/50% 屋顶、蜂箱独立接收和温室判定。另补西语钢页和四语配比例。
2. **P1，约 2–3 人日**：矿工指南 38 项有 31 项无正文，优先按铜、锡、铁、石墨/高岭石、镍、钛做六组“哪里找—怎样确认—交给谁”，从铜合金、坩埚、钢、发电和宇航入口做反向链接。石器、铜器、首铁各用一次真实持有里程碑。F113 暂不改奖，建议仅试少量火把、木炭、助焊剂，避免白送矿、模具或砧，先核旧队补领和多人倍率。
3. **P1，约 1–2 人日**：宇航 `00572026F4A12262` 仍是未完开场、`6C30EA272020B7E0` 月壤缺说明。先按新版实测飞控、点火、中止与返回，再写登月，不照抄旧高度和卫星功能。航空 8 个独立点按底盘/升力/控制重组软导航；电力先补到首个稳定负载的检查点。动力锯 `36541C2252B8E3CF` 已有过滤槽说明，后续补传动杆或白名单过滤器实例。不要承诺飞艇农田可靠；锤材质扩展、液态铁及黄铜溜槽另交配方批次。
4. **P2，约 1 人日**：养蜂章 `6B4A1551D821D424` 仍孤立，按“寻蜂→蜂群与巢脾→验花与越冬→取蜜”四步做，链接温室；大厨指南及隐藏成就再逐项复核。另查资源图标和老队未领奖入口。

## 合并后人工验收

1. 先关服备份客户端、服务端、世界及 FTB 队伍/奖励数据，按删除清单同步，旧队先领未领奖励。使用 1.1 对应模组、Animal Harness 配套构建和双端蜂箱补丁；冷启动核 KubeJS、FTB、Patchouli、标签及配方加载日志，出错整体回退。
2. 新旧队切四语：查菜单、首次加入、任务、手册版本；核摄影链布局、静态蓝图双向跳转，试点 QQ/Discord/视频。按手册用小车打印两次，缺料、红石与堵输出反测；3×3 少定位/双定位、地面有轨与净空对照，记录消耗、竖向姿态和缺块。验铁路独立、钛锭不再依赖光影。
3. 铜与锻铁成品、磨损工具、未装柄的头正反测；试普通、橙色玻璃及玻璃板，派克与羊毛衬衫，铺路、风箱、坩埚、高炉和可可链。中文脆蓝钢第八页与 50/25/15/10 实配。四语普通/高级 Sputnik 提示与其它模组行，检查有无重复、报错。
4. 同一室外低温下测木制/野生蜂箱室内外读数、破顶恢复、重登、锄头/Jade、`/flbg refresh`，同温有花和无花对照。留客户端/服端版本、日志与截图，再据证据回填台账。
