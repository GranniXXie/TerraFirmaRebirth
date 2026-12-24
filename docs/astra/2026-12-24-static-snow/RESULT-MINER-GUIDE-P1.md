# MINER-GUIDE-P1｜矿工指南四语正文

基线 `e12b4f2`，分支 `astra/miner-guide-p1-20261224`。只交付 `config/ftbquests/quests/lang/{zh_cn,en_us,ru_ru,es_es}.snbt` 和本报告。

**静态验证通过，未实机进游戏验收，需外部 Kimi 合并后启动客户端验证。**

## 覆盖范围

- 只读解析 `chapters/5F52D8A9F8E1917A.snbt` 的 38 个任务。指定 31 项均有四语标题和副标题，原来全都**缺少** `quest.<ID>.quest_desc`，已有空字符串或空列表的为 0。补入 31 × 4 = 124 条，现在四语各 38/38 有正文。其余 7 项未改。
- **矿床 31 项，工具或技巧 0 项**。31 项都是 `checkmark`，按图标物品与标题识别，不是要求上交矿石。高岭土图标 `tfc:kaolin_clay` 对应专用盘状生成器；金伯利岩图标 `tfc:ore/diamond` 对应钻石矿管。勘矿镐图标在已有正文的 `72843FF131D446B7`，不在本批。
- 每项按地点、确认、用途分段。矿工指南内 18 项附已有任务入口；另有 2 个宇航入口。只用 `change_page`，不改依赖或解锁条件。保留矿工指南旧标题、副标题；其中孔雀石的千枚岩、朱砂的花岗岩、青金石下限及高岭土降雨等旧简写与实际数据有出入，本批按新正文给出实测前的配置依据。

## 逐项来源与字数

文件名相对于 `data/<命名空间>/worldgen/configured_feature/vein/`。默认是 TerraFirmaCraft 4.2.16 的 `tfc`，`IE:` 是 TFC-IE-Crossover 2.2.0 的 `tfc_ie_addon`，`包:` 是仓库 `kubejs/data/firmalife/` 对 Firmalife 3.0.16 的覆盖。共 49 份：TFC 44、IE 附属 3、包内 2。

表内顺序为 **文件名 · min_y…max_y / 去重宿主岩石数 / 规模**。簇、盘、高岭土盘用 `size`，管用 `radius×height`，不是实际出矿数或固定直径。Δ 表示相对地形，其他是配置 Y 范围，实际还受可开采高度及基岩限制。字数按可见 Unicode 字符计，包括标点、空格和链接标签，不计换行与组件代码。

|任务 ID|主题|生成文件 · Y / 岩种数 / 规模|中文|英|俄|西|
|---|---|---|---:|---:|---:|---:|
|`70DFA9BB33B8B524`|原生铜|`surface_native_copper.json` · 40…100 / 4 / 20<br>`montane_native_copper.json` · 100…300 / 4 / 20|175|521|511|554|
|`334C1658B421E704`|黝铜矿|`normal_tetrahedrite.json` · -30…70 / 6 / 30<br>`montane_tetrahedrite.json` · 90…270 / 6 / 20|175|533|538|563|
|`1A8A48BED6032904`|孔雀石|`surface_malachite.json` · 40…100 / 4 / 20<br>`montane_malachite.json` · 40…300 / 4 / 20<br>`normal_malachite.json` · -30…70 / 4 / 30|168|482|457|536|
|`7E07F5E0C5A3983A`|赤铁矿|`surface_hematite.json` · 10…90 / 4 / 20<br>`montane_hematite.json` · 90…250 / 4 / 20|167|480|497|534|
|`014E3312B13E7457`|磁铁矿|`surface_magnetite.json` · 10…90 / 8 / 20<br>`montane_magnetite.json` · 90…250 / 8 / 20|179|515|539|608|
|`4644474B31278A94`|褐铁矿|`surface_limonite.json` · 10…90 / 8 / 20<br>`montane_limonite.json` · 90…250 / 8 / 20|172|521|568|577|
|`63D803AB50F9247D`|原生银|`montane_native_silver.json` · 90…280 / 2 / 10<br>`normal_native_silver.json` · -80…20 / 4 / 25|169|527|515|548|
|`5375F4D5C6207816`|原生金|`normal_native_gold.json` · 0…70 / 7 / 15<br>`rich_native_gold.json` · -80…20 / 3 / 40|179|520|560|562|
|`4E73C5BC16FA0E74`|锡石|`montane_cassiterite.json` · 80…300 / 3 / 15|159|479|494|545|
|`1E9D624342B76DEE`|闪锌矿|`surface_sphalerite.json` · 40…100 / 4 / 20<br>`montane_sphalerite.json` · 100…220 / 4 / 20<br>`normal_sphalerite.json` · -80…20 / 3 / 40|175|553|513|603|
|`16AC8D3CB8FA3933`|辉铋矿|`surface_bismuthinite.json` · 40…100 / 8 / 20<br>`montane_bismuthinite.json` · 100…220 / 8 / 20<br>`normal_bismuthinite.json` · -80…20 / 3 / 40|196|604|597|652|
|`08F44649495B615A`|绿镍矿|`normal_garnierite.json` · -80…0 / 3 / 18<br>`gabbro_garnierite.json` · -80…0 / 1 / 30|158|474|508|531|
|`478AAC782ABD463B`|沥青铀矿|`IE:normal_uraninite.json` · -80…20 / 10 / 25|182|547|558|549|
|`5E2ABBBF1C21DBB3`|方铅矿|`IE:surface_galena.json` · 32…75 / 13 / 15<br>`IE:normal_galena.json` · -80…20 / 13 / 25|205|602|622|645|
|`1DFE9CB59336AF65`|铬矿|`包:normal_chromite.json` · 40…130 / 10 / 9<br>`包:deep_chromite.json` · -80…20 / 9 / 18|181|515|513|560|
|`4EF8B05F318CA79E`|褐煤|`lignite.json` · Δ-20…-8 / 8 / 40|156|486|495|521|
|`4D4464605DAA18DC`|烟煤|`bituminous_coal.json` · Δ-35…-12 / 8 / 50|169|528|526|553|
|`75A03C25A18922C3`|高岭土|`kaolin_disc.json` · Δ-7…1 / 0 / 18|175|518|520|572|
|`0A5B42FDCB46B18B`|石墨|`graphite.json` · -30…60 / 4 / 20|169|505|527|596|
|`58FC62BF4D2DF3B1`|朱砂|`normal_cinnabar.json` · -70…10 / 4 / 18<br>`montane_cinnabar.json` · 120…280 / 4 / 14|160|465|488|537|
|`6B327EF0395DA47B`|冰晶石|`cryolite.json` · -70…-10 / 2 / 18|146|442|428|479|
|`1A4ACE662911DA36`|硝石|`saltpeter.json` · 40…100 / 8 / 35|158|461|477|532|
|`32CCA4DFDD85BD46`|硫磺|`tuff_sulfur.json` · 40…200 / 1 / 18<br>`sulfur.json` · -64…-45 / 9 / 18|186|460|469|528|
|`5F30596BED8AEA3E`|钾石盐|`sylvite.json` · 40…100 / 3 / 35|134|423|469|458|
|`1499D994BE32EB6D`|石盐|`halite.json` · Δ-45…-12 / 8 / 35|170|484|483|530|
|`0079DF1195F93142`|硼砂|`borax.json` · 40…100 / 3 / 23|147|434|457|505|
|`4C79708B45817652`|青金石|`lapis_lazuli.json` · -20…80 / 2 / 30|155|416|490|486|
|`3148DC2DBA3849AE`|金伯利岩|`diamond.json` · -64…100 / 1 / 5×60|157|462|480|542|
|`4826595E2F983E4D`|祖母绿|`emerald.json` · -64…100 / 3 / 5×60|164|488|498|580|
|`0BC70390C3F82272`|蛋白石|`opal.json` · 40…60 / 12 / 8|193|569|565|604|
|`5635F6BCFB5B4838`|紫水晶|`amethyst.json` · 40…60 / 14 / 8|197|556|582|595|
|合计|31 项|仅计矿工指南新增正文|5276|15570|15944|17185|

## 生成与玩法核对

- 只读 ZIP 核对 `TerraFirmaCraft-NeoForge-1.21.1-4.2.16.jar` 全部 52 份：`cluster_vein` 33、`disc_vein` 13、`pipe_vein` 5、`kaolin_disc_vein` 1。按 `blocks[].replace` 去重，另查 `with`，如 `fake_native_gold` 实为黄铁矿，不计作原生金。未发现 `kubejs/data/tfc`、`global_packs`、`kubejs/server_scripts` 改写目标 TFC 矿脉；钛的追加和原油移除不涉及本批。机械动力钻井配方不是天然矿床。
- 铬矿采用包内 normal/deep 的 `size` 9/18、`density` 0.08/0.15、`rarity` 10/15，不用附属原值。语言取 `assets/<命名空间>/lang/*.json` 的天然岩石名、矿物与 `block.*.ore.small_*`；兼顾汉化包的绿镍矿粒、铬矿粒别名。附属缺西语时采用当地通称并标英文物品名；西语区分页岩和片岩的不同原石标签。
- `VeinFeature.place`：褐煤、烟煤、石盐按附近地形投影，`project_offset` 会偏移取样位置；高岭土也投影，但 `blocks` 为空，由 `KaolinDiscVeinFeature` 处理草皮及可替换方块，并非零种岩石可生成。`placed_feature/vein/kaolin_disc.json` 要求最低温度 18°C、地下水 300，提示物是火球花。`in_biome/veins/{kaolin,river}.json` 和群系引用限定分布。另核 `configured_feature/geode.json` 和 `placed_feature/geode.json`：紫水晶还可在 Y=-48…30 放置的晶洞中找到，不并入河湖矿盘范围。
- `indicator.rarity` 为正才尝试地表提示，`depth=35` 是高差筛选，不代表正下方固定深度；`rarity=0` 且 `underground_count>0` 的只提示地下矿粒。无指示物的改用岩层、洞壁和换点复测。`PipeVeinFeature` 的高度参数是中心上下的边界，管身可能偏斜。
- TFC `field_guide/en_us/entries/metalworking/prospecting.json`、`PropickItem` 及 `tfc:prospectable`：普通勘矿镐右击取 25×25×25 范围，一次报一种，可能漏报。石墨另核 Precision Prospecting 2.1 的 `mineral_prospector.json`、`prospectable_mineral` 和 `config/precision-prospecting.toml`（半径 22）。
- 用途交叉核对 `kubejs/server_scripts/recipes/tfc/ore.js`（移除并重建分级矿加热）、`create/milling.js`、`ie/arc_furnace.js`、TFC `recipe/{alloy,bloomery,quern,heating,crafting}` 与 `tfc/{fuel,fertilizer}`、Firmalife 不锈钢合金。没有套用原版矿石产量。

## 顺手小项（四语同一组 5 个键）

- `6B4A1551D821D424`：蜂卵图标、勾选任务。替换制作中标题、敬请期待副标题及单薄正文。按 Firmalife `entries/firmalife/beekeeping.json`、离心配方和四语 `tfcr/pack_changes#hives` 写蜂篮分蜂、木箱巢脾、花蜜、越冬及合规温室。未改手册。
- `00572026F4A12262`：火箭发动机图标，替换未完占位正文。依 `7F68F8A72B162FA0` 章物品任务和 `recipes/aerospace.js` 指向钛锭、合金与板、发动机与喷管、个人装备。不写点火或升限。
- `6C30EA272020B7E0`：新增正文，保留物品默认标题。目标为 `rocketnautics:lunar_regolith`；核对 Cosmonautics 26.12.310 的掉落、切石与粉碎配方，及包内四块碎散月壤拼回整块、月尘粉碎路线。原生与包内粉碎输入重合，需实机核对产物，不保证自动选中月尘。

## 静态验收与交接

- Python 一次检查四语：逐字符处理引号、反斜杠转义、花括号与方括号，再解析各键的字符串或字符串列表。无重键；每语 1992 → 2024 键，新增 32、替换 4、删除 0，四语键集完全相同。31 项正文非空，无坏占位符；逐语检查 Y、岩名、规模与指示物。中文每项 134–205 字。
- 对全部 `open_url` / `change_page` 组件反转义后执行 `json.loads`：中 36，英、俄、西各 38。每语 24 个跳转（本批 20），均为 `任务ID/1`，目标在 36 章提取的 759 个任务 ID 中。本批无新增外链。
- Git 限定四份 lang 和本报告，`git diff --check` 无空白错误；章节、台账、手册、脚本和实例均未写入。
- 外部 Kimi 合并后请切四语检查长岩名换行、任务跳转和旧队解锁状态；在新生成区块抽查深层矿粒、相对地形、铬矿与火球花，另测养蜂、月壤识别和粉碎输出。未启动 Minecraft，不能据此认定运行时效果。
