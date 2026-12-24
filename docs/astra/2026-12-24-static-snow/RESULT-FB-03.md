# FB-03：任务书、手册与四语核对（预算检查点）

分支 `astra/static-snow-20261224`，起点 `7947c9082da2ec310697731dd4404e610ba9e3f5`。按用户检查点停止新增修复。**已改 F108、F015、D11；D12 缺原图。其余仅记录检查点前取得的证据，过山车未删，Simurail 未建。** 未部署本地实例或官服，未跑整包重启、任务界面、新旧档或多人测试。没有改 JAR、配方、标签、数值、把手或 F131。

版本来自 [CURRENT-ENVIRONMENT.json](context/environment/CURRENT-ENVIRONMENT.json)（Python 读取，262 个顶层包、48 个嵌入记录）：MC 1.21.1 / NeoForge 21.1.268 / TFC 4.2.16 / Create 6.0.10 / KubeJS 2101.7.2-build.381 / FTB Quests 2101.1.42。不是 main 或 manifest。依据[总清单](context/feedback/1.1.0-update-checklist.md)、[F 表](context/feedback/1.1.0-feedback.md)和 [Discord 表](context/feedback/1.1.0-discord-astra.md)。

## 仓库变更与同步范围

以下路径相对实例根目录。`B` = `kubejs/assets/tfc/patchouli_books/field_guide/`，`Q` = `config/ftbquests/quests/`，`L` 分别为 `zh_cn`、`en_us`、`ru_ru`、`es_es`。同一语言文件含两次提交，**按最终版本合并**。只同步运行文件，不要拷贝 docs、缓存或整个配置目录。

| 提交 | 文件 | 改动 |
|---|---|---|
| `95b031e32f698c7ea00f3f22ca46b63671a5be51` | `B/zh_cn/entries/metalworking/steel.json`（新增） | 只纠正脆蓝钢页的银种 |
| `339ae848681bee863ade62f392ef0ccd56bb6c6d` | `B/zh_cn/entries/firmalife/{cellar,greenhouse}.json`；新增 `B/{zh_cn,en_us}/entries/firmalifehardcore/cellar.json`；`Q/lang/L.snbt` | 地窖、温室热阻与建造建议；更正硬核版中、英原文（俄西回退英文） |
| `bd74e1f6b1b0d6a3d4d67be2e8a1063b3e0a0a7e` | `Q/chapters/{6297E5687F69BB17,47DD51DB4C53611E,cold_sweat}.snbt`；`Q/lang/L.snbt` | 四个物品过滤器与相关说明、标题 |
| 同上 | `kubejs/client_scripts/{ftbq_filter_display,tooltip}.js`；`kubejs/assets/kubejs/lang/L.json` | 补齐轮播物品；原双语击杀提示改为四语工作台配方提示 |

## F108

[TFC 发布包](https://modrinth.com/mod/terrafirmacraft/version/zM6ZmilV) 的 [`data/tfc/recipe/alloy/weak_blue_steel.json`](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/generated/resources/data/tfc/recipe/alloy/weak_blue_steel.json)：按熔融量，黑钢 50–55%、钢 20–25%、铋铜 10–15%、**纹银 `tfc:metal/sterling_silver` 10–15%**，总和 100%。产物 `tfc:metal/weak_blue_steel`。

[中文《炼钢》](../../../kubejs/assets/tfc/patchouli_books/field_guide/zh_cn/entries/metalworking/steel.json) `metalworking/steel#blue_steel` 后第 8 页（`pages[7].text`，`tfc:metal/ingot/weak_blue_steel`）：`纯银` → `纹银`。与发行 JSON 逐字段比对，仅此一处。原仓库无同路径覆盖；全附属汉化 ZIP 仅有旧 `mechanics/steel.json`，不另写那里。英页 `Sterling Silver`、俄页 `Стерлинговое серебро` 均为 10–15%；无西语独立条目，Patchouli 93 的 `BookContentsBuilder.loadLocalizedJson` 缺页时读 `en_us`。三语未改。任务 `2121C8FA109E1C34`、`551595D5332986B2` 不改。

## F015

[配置](../../../config/firmalifehardcore-server.toml) `[server.resistance]` 为 0.75 / 0.55 / 0.25。[0.3.4-beta 发行数据](https://modrinth.com/mod/firmalifehardcore/version/XAFuUiiA) `data/firmalifehardcore/tags/block/thermal_insulation/medium.json` 引入 `#tfc:mud_bricks`（8 种群峦整砖及原版泥砖）与 `#firmalifehardcore:reinforced_soils`（16 项）；`high.json` 引入 `#firmalife:cellar_insulation`（6 项密封砖系列）。[包内 medium](../../../kubejs/data/firmalifehardcore/tags/block/thermal_insulation/medium.json) 是追加。该发行包用于核对标签与页面，不是本地温度接口重编件；本机仍须复核 `mods/firmalifehardcore-neoforge-0.3.4-beta-tfc4.2.16-fix.jar` 同路径资源和最终标签。

- 全章四语检索，错误列举与后文“顶级”均在 `1DB0103735EB5676` 章 `5D2476EFA33AE63A`，未找到第二个同错任务。普通泥砖整块、带支撑土移入中档，密封砖系列为高档。未将光滑变种、楼梯或温室等级一并类推。
- 中文 `firmalife/cellar` 第 1 页、`firmalife/greenhouse` 第 2 页；它们指向的 `firmalifehardcore/cellar` 原版中英第 2 页分档、第 4 页建议也误写为高档，故一并覆盖原路径。未提高热阻，未处理 F125 平衡提案。旧说明中的尺寸 15×5 与当前配置跨度 24/8 不同，本次按“只改热阻”未改尺寸或保鲜阈值。

## D11

[原话](context/feedback/discord-feedback-assets/discord-sep01-05.txt#L151)。不改任务 ID、前置、数量、可选性、消耗或奖励。玻璃是**物品**过滤，温室结构判定仍另看方块标签。

| 章节 / 任务 → 子项 | 原条件 → 现条件 |
|---|---|
| `6297E5687F69BB17` / `27E7D972AE5F15B2` → `720418CA908F5AE9` | `minecraft:glass` → `item_tag(c:glass_blocks/cheap)` |
| `47DD51DB4C53611E` / `35EDA0570B25B5B7` → `4C40F7FE7CDD6B06` | 同上；温室方块 `7BB82F7E0D41A852`、种植盆 `6A2E4C1F0B9D3E71` 仍要分别收集 |
| `02A13B679E524809` / `77D3DFE790706C4E` → `6AA62F26098A9C60` | `cold_sweat:goat_fur_chestplate` → 原件或 `tfc_coldsweat:wool_chestplate` |
| 同章 `08C79C6017BF4193` → `4DD1A00DBDF57F87` | `#c:furs/goat` 或 `cold_sweat:goat_fur` → 保留两支，另收 `tfc:wool_cloth`，避免下一步又卡山羊 |

- `4B563160ACEE9B03` 的吹管、配料目标不动。TFC `crafting/*_glass_batch` 用 **1** 块对应沙、1 份生石灰和 1 份 `#tfc:glass_potash` 制 **4** 份配料。`tfc:sand/yellow` ∈ `#c:sands/hematitic` → `tfc:hematitic_glass_batch` → `glassworking/orange_stained_glass_default` 的 `basin_pour` → `minecraft:orange_stained_glass`。不是 `table_pour` 的玻璃板路线。NeoForge `data/c/tags/item/glass_blocks/cheap.json` 直接列 17 个方块，与硬核版原 `greenhouse_roof` 一致；可选 `#forge:glass_silica` 及整包追加要在游戏确认。TFC 盆浇另有 `minecraft:tinted_glass`（遮光玻璃），不属于 16 色染色玻璃，不放宽至全玻璃、板或屋顶标签。彩玻璃挑战 `69D9F9E88DEDCC2E` 仍查进度 `tfc:story/glass_colors`。F016 的空瓶四配方未变。
- [Cold Sweat 2.4.5](https://modrinth.com/mod/cold-sweat/version/LTu4f6QB) `goat_fur_parka` 用 8 个 `#c:furs/goat` 在工作台合成；掉落修饰器指向 `minecraft:entities/goat`，不据此保证群峦山羊必掉毛皮。[TFC Cold Sweat 2.1.3](https://www.curseforge.com/minecraft/mc-mods/tfc-cold-sweat/files/9339538) `wool_chestplate` 用 4 块羊毛布、4 根 `#c:strings`，`cold_sweat/item/insulator/wool_chestplate.json` 为防寒上衣。没有放宽到任意胸甲或套装部位。`3C199CD2E93E3A39` 仍要 `cold_sweat:sewing_table`，兼容包禁用原同名配方，`tfc_coldsweat:tfc_sewingtable` 用两块 `#tfc:high_quality_cloth` 加两块木板；与群峦木制缝纫台不同。

## 静态验证与旧档影响

- 对照实例清单 SHA-256 核实只读发布样本，包括 TFC、FirmaLife、两个冷汗包、Patchouli、FTB Quests、FTB Library、定制高炉、Simurail。9 份变更资源 JSON 及台账严格解析（拒绝重复键、非有限数），`tomllib` 读取热阻、TFC server/common、冷汗 item。两个改动脚本 `node --check`，`git diff --check`。所有章节显式 `item(...)` 引用集合与轮播池同为 203，含原 F023 项。
- Python 逐词解析基线与当前全部 45 份任务 SNBT（字符串转义、括号、分隔符、重复键）；核对 36 章、3 章组、756 任务、919 子项、772 奖励、3 奖励表、26 表项，合计 **2515 唯一 ID**，章名、组引用、任务依赖有效。把上述四处 `item` 换回基线后，非语言数据完全相同。没有运行 FTB 游戏加载器。原 `258B0BB6F1CA1F1B` 无 tasks，本次未触及。
- 四语各 **1986** 个有基础对象的键，集合相同，改动的任务键全部对应真实对象。原有孤立语言键仍在：中文 64 键 / 25 ID，另三语各 66 键 / 27 ID；差额是无基础对象的 `task.C19A713EE1B0B3A6.title`、`task.D3510180393C8CB8.title`。不补假任务或批删旧翻译。台账保留 160 个唯一 ID，`count = len(items)`，无 `test_passed`。
- 已完成进度与领奖标识沿用；旧队伍若已满足新增候选，可能在前置完成且背包重扫后首次达标。无迁档脚本，不清任务数据，不补发奖励。F005/F006 的 `_manual_only`、F016、F023 和 F131 的原修复均保留。静态验证不等于重启或实机验收。

## 本地复测与回退

1. 退出游戏并停隔离服，按时间备份两端目标文件、测试世界和队伍数据至 `instance-backups/`，记录哈希及原不存在文件。用同版本副本合并上表文件，完整重启，检查 `logs/latest.log`、`logs/kubejs/client.log`、`logs/kubejs/server.log` 的资源优先级、Patchouli、FTB、标签、脚本和过滤器错误。回退恢复备份，删原先不存在的新增覆盖，勿直接用正式档测试。
2. 依次切四语，翻《炼钢》与 JEI；用黑钢 50%、钢 25%、铋铜 15%、纹银 10% 熔配，检查产物，再用纯银作反例。地窖及温室固定尺寸、门、屋顶和环境，分别换泥砖整块、带支撑土、密封砖，查 `/flhc cellar info` 与显示分档；两种中档对照高档，不把室温直接当成单块热阻。
3. 新队伍完成 `6050BE2843485525` 或温室线 `746A9E679F0E48FA`。各用独立未完成进度测试普通、黄沙盆浇橙色及另两色整块；再试橙色玻璃板、遮光玻璃负例，核实温室其余两项仍需完成。检查四语标题、过滤器轮播及原铺路任务。
4. 完成 `4841F51E141440D5` 后两队分别走毛皮大衣和羊毛衬衫，随后分别取毛皮、羊毛布，再合成冷汗缝纫台；用护腿、生皮、群峦木制缝纫台反测。看毛皮提示是否随语言切换。旧档副本分别检查未完成、已完成未领、已领奖，重登和重启后不重复发奖。

## 检查点未完成项（以下没有运行文件改动）

- **D12**：[Feytey 9 月 24 日 16:07](context/feedback/discord-feedback-assets/discord-sep12-27.txt#L92) 只有四个“图片”占位。需四张原图、任务与工具 ID、获取方式、前置和队伍进度。未猜测 ID，未改任何工具目标。
- **F115、F106**：`6297E5687F69BB17` 隐藏尚不可开始的详情，皮革 `0EBEBC430F74E991` → 风箱 `7AD5BC6414AFE439`（`0DE4C5EDF9CDEC76`），不是自动风箱 `16C867DD567F1FBB`。后续从木炭炉 `5825DCEF4C80B843` 和铜焊接 `4BFBFADA2F05761D` 链接，测未有皮革时是否可读；不绕开前置。铜合金 `69A8552ABEA84FCD` 可预告坩埚，正式任务 `0AD32C7C666A7387` 仍依赖 `008E955FDCA4F0CB`。后者依赖 `7E2FC20911AAC17A` 和 `484748376883382B`，末项标题石墨粉而检测 `tfc:ore/graphite`，需区分取得矿与制粉。
- **F064**：`1310690AC5EB6412` 章 `6B782E8668D1B1DC` 的 `639B4BBFAC295FA3` 收 20 单板，`14114CB3536C88E2` 保温板可选。不是完整建炉清单。TFC `crafting/blast_furnace` 为 8 双层板（16 单板）和坩埚，`anvil/metal/tuyere/wrought_iron` 另用 1 双层板。普通烟囱每层 8 块加强耐火砖，各配一张锻铁或钢薄板，含锻铁鼓风口全锻铁路线一层 / 五层为 26 / 58 单板。[定制高炉](https://github.com/GranniXXie/tfcbetterbf-TFCR/releases/tag/1.21.1-2.0.0-TFCR) `BlastFurnaceMixin` 另允许每层四面保温砖，`Insulation.useOn` 对耐火砖块用保温板，每板 3 单板 + 助焊剂，不能混算。后续连同 `3384CC87F75CE3D8`、`2323C0FFE654EBC9`、`4DECDC947436829D` 的铬板说法、中文 `metalworking/blast_furnace` 第 2 页一起实搭核对，不按旧文案升降门槛。
- **F103**：中文 `B/zh_cn/entries/metalworking/bloomery.json` 第 4/6 页、任务 `07A894FCB5BD3AFC`、`7D0409D7EA05406D`。TFC `bloomery/raw_iron_bloom` 是每 100 mB 铸铁加 2 木炭出 1 生铁方坯，14400 ticks。[空炉收料逻辑](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/blockentities/BloomeryBlockEntity.java) 首次需有效输入与催化剂一同存在；先后投、同时投各看首次灰堆与产物，再修步骤和时长。
- **F107**：`706A3B314141D990` → `2A25AFA7C429656D` → `36A613F0590DA6C6`。FirmaLife `worldgen/placed_feature/plant/cocoa.json` 温度 20–35、地下水 220–400、`max_forest: 3`、稀有筛选 `chance: 50`。须新区域找树、结果期右键采收 `firmalife:food/cocoa_beans`，再以未腐豆测试 `oven/food/roasted_cocoa_beans` 和刀切。适生不保证生成。
- **过山车 / F084、Simurail**：准确文件 `Q/chapters/770B76471F7F0E60.snbt` 是航空学，共 29 项。后续只删除 `7C0A57E11B3D9A24` → `3F9D2B44C6E87A15` → `5E1C8A072D4F6B93` 三个条目与各自两子项、一奖励、四语 `quest_desc/quest_subtitle/title`，保留其余 26 项。中项检测 `tfc:metal/chain/wrought_iron`。三组 12 ID 在非语言数据仅有定义与两处链内前置，奖励表零引用；**本轮未删除**，`ftbquests:missing_item` 仍存在。后续联动清理 `kubejs/server_scripts/recipes/misc.js` 的单条 `simulatedcoasters` 规则和 `kubejs/assets/simulatedcoasters/lang/zh_cn.json`，单独复核 `config/simulatedcoasters-common.toml`、`config/sound_physics_remastered/sound_rates.properties` 与 Carry On 防护，勿误删 `simulated` 或 `simurail`。
- [Simurail 0.1.11](https://modrinth.com/mod/create-simurail/version/9TcgdCzI) 已核文件哈希，未完成 `data/simurail/recipe/` 与注册物品交叉验证。`87D844347B78253A`、`C3DC82F23C65DB41` 仅为孤立文案，不能复用。拟在 `081A4C6416F8C6F4` 物流运输与列车章另起可选支线：先核可生存合成的部件再做单件不消耗收集，后接试车阅读确认；不发物品，不继承旧进度。任务及子项各生成独立全新正数 16 位十六进制 ID，排除基线、已退役 ID 和孤立键，四语同批替换。迁移前按新队、已领和未领旧队伍分别备份；移除会使旧未领奖励失去入口，先处理领取并实测章节完成率，不删队伍数据、不自动映射或替换旧方块。

未开启额外本地化修复。台账仅更新三项已提交修复及已核实缺图的 D12；其余定位笔记不是修复。

## 四语键值差异

每语 14 个任务键和 1 个提示键。仅列变化的非空段落；“新增”含原文不变的插入段。

<details>
<summary><code>quest.08C79C6017BF4193.quest_desc</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | 冷汗和群峦的兼容mod为大部分中大型动物增加了毛皮，这些毛皮各有不同的保温性能，都可以制作成衣物。 | 做完上衣后，再收集 1 张山羊毛皮或 1 块羊毛布。普通生皮不算。用纺锤把羊毛纺成线，再用织布机把 16 根羊毛线织成 1 块羊毛布。 |
| `en_us` | The Cold Sweat–TFC compat mod gives most medium and large animals furs with different insulation properties, all craftable into clothing. | After making your top, collect one more Goat Fur or Wool Cloth. Raw hides don’t count. Spin wool into yarn with a spindle, then weave 16 Wool Yarn into one Wool Cloth on a loom. |
| `ru_ru` | Мод совместимости Cold Sweat–TFC даёт большинству средних и крупных животных шкуры с разными теплоизоляционными свойствами, и все они перерабатываются в одежду. | После изготовления одежды собери ещё одну единицу козьего меха или шерстяной ткани. Сырые шкуры не подходят. Спряди шерсть веретеном и сотки на ткацком станке ткань из 16 единиц шерстяной пряжи. |
| `es_es` | El mod de compatibilidad Cold Sweat–TFC da a la mayoría de los animales medianos y grandes pieles con distintas propiedades de aislamiento, todas convertibles en ropa. | Tras fabricar la prenda, consigue una unidad más de pelaje de cabra o de paño de lana. Las pieles sin curtir no cuentan. Hila lana con un huso y teje 16 hilos de lana en el telar para obtener un paño. |

</details>

<details>
<summary><code>quest.08C79C6017BF4193.title</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | （新增） | 保暖材料 |
| `en_us` | （新增） | Insulation Materials |
| `ru_ru` | （新增） | Материалы для утепления |
| `es_es` | （新增） | Materiales aislantes |

</details>

<details>
<summary><code>quest.27E7D972AE5F15B2.quest_desc</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | （新增） | 收集 1 块普通玻璃或任意颜色的染色玻璃。把黄沙制成的赤铁矿玻璃配料浇进盆里就能得到橙色玻璃，它也算，玻璃板不算。 |
| `en_us` | （新增） | Collect one clear or stained glass block of any color. Pour Hematitic Glass Batch made from yellow sand into the basin for orange glass. That counts; panes don’t. |
| `ru_ru` | （新增） | Получи блок обычного стекла или стекла любого цвета. Из гематитовой шихты на основе жёлтого песка в форме для блоков получается оранжевое стекло — оно тоже подходит. Стеклянные панели не засчитываются. |
| `es_es` | （新增） | Consigue un bloque de vidrio normal o de cualquier color. Si viertes la mezcla de hematita hecha con arena amarilla en la cubeta, obtendrás vidrio naranja, que también cuenta. Los paneles no cuentan. |

</details>

<details>
<summary><code>quest.27E7D972AE5F15B2.title</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | （新增） | 浇筑玻璃块 |
| `en_us` | （新增） | Casting Glass Blocks |
| `ru_ru` | （新增） | Отливка стеклянных блоков |
| `es_es` | （新增） | Moldeo de bloques de vidrio |

</details>

<details>
<summary><code>quest.35EDA0570B25B5B7.quest_desc</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | （新增） | 玻璃这一项要收集 1 个普通或染色玻璃块（包括橙色），不是玻璃板。温室专用方块和种植盆要分别收集。 |
| `en_us` | （新增） | For the glass task, collect one clear or stained glass block (orange counts), not a pane. Collect a greenhouse block and a planter separately. |
| `ru_ru` | （新增） | Для задания на стекло нужен блок обычного или цветного стекла (можно оранжевого), а не стеклянная панель. Отдельно собери тепличный блок и горшок для растений. |
| `es_es` | （新增） | Para el objetivo del vidrio, consigue un bloque de vidrio normal o de color (también vale el naranja), no un panel. Consigue aparte un bloque de invernadero y una maceta. |

</details>

<details>
<summary><code>quest.3C199CD2E93E3A39.quest_desc</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | 缝纫台能够将一些布料加到盔甲上来让它们也具有一定的保暖性能。默认情况下头盔能附加4格保暖，胸甲6格，裤子5格，靴子4格。<br>能使用的布料有之前提到的五种布，你也可以缝一整套皮革套在盔甲上。 | 现在制作冷汗的缝纫台，用来给盔甲加保温层。工作台上排放 2 块优质布（如羊毛布），下排放 2 块木板。这不是群峦的木制缝纫台。 |
| `en_us` | The sewing table adds cloth to armor for insulation. By default: helmets +4 warmth, chestplates +6, leggings +5, boots +4.<br>Usable cloths are the five mentioned before; you can also sew a full leather set onto armor. | Now craft the Cold Sweat Sewing Table to insulate armor. Place two pieces of high-quality cloth (such as Wool Cloth) above two planks in the crafting grid. This is not the TFC wooden sewing table. |
| `ru_ru` | Швейный стол добавляет ткань на броню для утепления. По умолчанию: шлемы +4 тепла, нагрудники +6, поножи +5, ботинки +4.<br>Годятся пять упомянутых ранее тканей; можно также нашить на броню полный кожаный комплект. | Теперь сделай швейный стол Cold Sweat для утепления брони. На верстаке положи два куска качественной ткани (например, шерстяной) над двумя досками. Деревянный швейный стол TFC не подходит. |
| `es_es` | La mesa de costura añade tela a la armadura para aislamiento. Por defecto: cascos +4 de calor, corazas +6, grebas +5, botas +4.<br>Las telas utilizables son las cinco mencionadas antes; también puedes coser un conjunto completo de cuero sobre la armadura. | Ahora fabrica la mesa de costura de Cold Sweat para aislar la armadura. Coloca dos piezas de tela de calidad (como el paño de lana) encima de dos tablones en la mesa de trabajo. No es la mesa de costura de madera de TFC. |

</details>

<details>
<summary><code>quest.4B563160ACEE9B03.quest_desc</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | 其次，你需要将四块同种沙子，与硝石粉（磨碎硝石）或苏打灰（加热干海带）以及石灰（加热助焊剂）混合在一起，以制作玻璃配料。 | 将 1 块沙子、1 份生石灰和 1 份硝石粉或苏打灰合成 4 份玻璃配料。沙子的种类决定了玻璃的底色，比如黄沙会制成赤铁矿玻璃配料。 |
| `en_us` | Second, mix four blocks of the same sand with either saltpeter powder (ground saltpeter) or soda ash (heated dried kelp), plus lime (heated flux), to make glass batch. | Combine one block of sand with lime and either saltpeter or soda ash to make 4 glass batches. The sand sets the base color. Yellow sand makes Hematitic Glass Batch. |
| `ru_ru` | Во-вторых, смешай четыре блока одного песка с порошком селитры (молотая селитра) или содовой золой (нагретая сушёная ламинария), плюс известь (нагретый флюс), чтобы получить стекольную шихту. | Смешай 1 блок песка, 1 порцию извести и 1 порцию селитры или содовой золы. Получится 4 порции стекольной шихты. От песка зависит исходный цвет стекла: жёлтый песок даёт гематитовую шихту. |
| `es_es` | Segundo, mezcla cuatro bloques de la misma arena con polvo de salitre (salitre molido) o ceniza de soda (kelp seco calentado), más cal (flujo calentado), para hacer la mezcla de vidrio. | Combina 1 bloque de arena, 1 de cal y 1 de salitre o ceniza de soda para obtener 4 porciones de mezcla de vidrio. La arena determina el color de base: la amarilla da una mezcla de hematita. |

</details>

<details>
<summary><code>quest.5D2476EFA33AE63A.quest_desc</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | 墙体按热阻分为三档：高（泥砖、密封砖、带支撑土），中（石头、圆石、泥土、木板、原木、支撑梁等），低（玻璃、金属块），尽量用高热阻的方块砌墙。门按中档计算，而双门有4倍加成，记得装双门。空间最大为水平15格、竖直5格。<br>室内温度不高于16°C就开始保鲜，不高于8°C效果更好，降到0°C以下是最佳防腐。在寒冷的群系里挖地窖事半功倍。主手拿支撑梁、副手拿锤子右击泥土或草方块，还能把它加固成带支撑土——既防塌方，又是顶级的地窖墙体。 | 墙体按热阻分为三档：高（密封砖系列），中（泥砖整块、带支撑土、石头、圆石、泥土、木板、原木、支撑梁等），低（玻璃、金属块），尽量用高热阻的方块砌墙。门按中档计算，而双门有4倍加成，记得装双门。空间最大为水平15格、竖直5格。<br>室内温度不高于16°C就开始保鲜，不高于8°C效果更好，降到0°C以下是最佳防腐。在寒冷的群系里挖地窖事半功倍。主手拿支撑梁、副手拿锤子右击泥土或草方块，还能把它加固成带支撑土——能防塌方，作地窖墙体时热阻为中档。 |
| `en_us` | Walls come in three thermal-resistance tiers: high (mud bricks, sealed bricks, supported dirt), medium (stone, cobblestone, dirt, planks, logs, support beams, etc.), low (glass, metal blocks). Build with high-resistance blocks where you can. Doors count as medium, and double doors give a 4x bonus — remember to install double doors. Max size: 15 blocks horizontally, 5 vertically.<br>Preservation starts at 16°C or below, improves at 8°C or below, and is best below 0°C. Digging a cellar in a cold biome gets twice the result with half the effort. Hold a support beam in your main hand and a hammer in your off-hand and right-click dirt or grass to reinforce it into supported dirt — collapse-proof and a top-tier cellar wall. | Walls come in three thermal-resistance tiers: high (sealed bricks and their variants), medium (full mud brick blocks, supported dirt, stone, cobblestone, dirt, planks, logs, support beams, etc.), low (glass, metal blocks). Build with high-resistance blocks where you can. Doors count as medium, and double doors give a 4x bonus — remember to install double doors. Max size: 15 blocks horizontally, 5 vertically.<br>Preservation starts at 16°C or below, improves at 8°C or below, and is best below 0°C. Digging a cellar in a cold biome gets twice the result with half the effort. Hold a support beam in your main hand and a hammer in your off-hand and right-click dirt or grass to reinforce it into supported dirt — it resists collapse and provides medium insulation for cellar walls. |
| `ru_ru` | Стены бывают трёх уровней термосопротивления: высокое (саманный кирпич, герметичный кирпич, подпертая земля), среднее (камень, булыжник, земля, доски, брёвна, опорные балки и т.д.), низкое (стекло, металлические блоки). Стройте из высокосопротивных блоков, где можете. Двери считаются средними, а двойные двери дают 4x бонус — не забудьте поставить двойные. Максимальный размер: 15 блоков по горизонтали, 5 по вертикали.<br>Консервация начинается при 16°C и ниже, улучшается при 8°C и ниже и лучше всего ниже 0°C. Рыть погреб в холодном биоме — вдвое результат при половине усилий. Держите опорную балку в правой руке и молот в левой и нажмите ПКМ по земле или траве, чтобы укрепить её в подпертую землю — не обрушится и будет первоклассной стеной погреба. | Стены бывают трёх уровней термосопротивления: высокое (герметичный кирпич и его варианты), среднее (целые блоки саманного кирпича, подпёртая земля, камень, булыжник, земля, доски, брёвна, опорные балки и т.д.), низкое (стекло, металлические блоки). Стройте из высокосопротивных блоков, где можете. Двери считаются средними, а двойные двери дают 4x бонус — не забудьте поставить двойные. Максимальный размер: 15 блоков по горизонтали, 5 по вертикали.<br>Консервация начинается при 16°C и ниже, улучшается при 8°C и ниже и лучше всего ниже 0°C. Рыть погреб в холодном биоме — вдвое результат при половине усилий. Держите опорную балку в правой руке и молот в левой и нажмите ПКМ по земле или траве, чтобы укрепить её в подпёртую землю — она не обрушится и обеспечит среднюю теплоизоляцию стен погреба. |
| `es_es` | Las paredes vienen en tres niveles de resistencia térmica: alta (ladrillos de adobe, ladrillos sellados, tierra apuntalada), media (piedra, adoquín, tierra, tablones, troncos, vigas de soporte, etc.), baja (vidrio, bloques de metal). Construye con bloques de alta resistencia donde puedas. Las puertas cuentan como media, y las puertas dobles dan un bonus 4x — recuerda instalar puertas dobles. Tamaño máximo: 15 bloques en horizontal, 5 en vertical.<br>La conservación empieza a 16°C o menos, mejora a 8°C o menos, y es óptima bajo 0°C. Cavar una bodega en un bioma frío da el doble de resultado con la mitad de esfuerzo. Sujeta una viga de soporte en la mano principal y un martillo en la secundaria y haz clic derecho en tierra o césped para reforzarla en tierra apuntalada — a prueba de derrumbes y una pared de bodega de primera. | Las paredes vienen en tres niveles de resistencia térmica: alta (ladrillos sellados y sus variantes), media (bloques enteros de ladrillos de adobe, tierra apuntalada, piedra, adoquín, tierra, tablones, troncos, vigas de soporte, etc.), baja (vidrio, bloques de metal). Construye con bloques de alta resistencia donde puedas. Las puertas cuentan como media, y las puertas dobles dan un bonus 4x — recuerda instalar puertas dobles. Tamaño máximo: 15 bloques en horizontal, 5 en vertical.<br>La conservación empieza a 16°C o menos, mejora a 8°C o menos, y es óptima bajo 0°C. Cavar una bodega en un bioma frío da el doble de resultado con la mitad de esfuerzo. Sujeta una viga de soporte en la mano principal y un martillo en la secundaria y haz clic derecho en tierra o césped para reforzarla en tierra apuntalada — resiste los derrumbes y ofrece un aislamiento térmico medio para las paredes de la bodega. |

</details>

<details>
<summary><code>quest.77D3DFE790706C4E.quest_desc</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | 用山羊皮在缝纫桌上可以缝制山羊皮装备，这是你能接触到的第一套保温装备。<br>当获得皮革后，你可以转而使用皮革装备。 | 在工作台制作一件保暖上衣，两条路线任选其一，不用缝纫台。<br>毛皮大衣（山羊毛派克大衣）：用 8 张毛皮按胸甲形状摆放。<br>羊毛衬衫：四角各放 1 根线，上排中央留空，剩下 4 格各放 1 块羊毛布。 |
| `en_us` | Goat hide can be sewn into goat-hide gear at the sewing table — your first insulation set.<br>Once you have leather, switch to leather gear. | Craft either of these warm tops at a crafting table. You don’t need a sewing table.<br>Goat Fur Parka: arrange 8 Goat Fur in the chestplate pattern.<br>Wool Shirt: put string in all four corners, leave the top center empty and fill the other four slots with Wool Cloth. |
| `ru_ru` | Козью шкуру можно сшить в козлиную экипировку на швейном столе — ваш первый утеплённый комплект.<br>Когда появится кожа, переходите на кожаную экипировку. | Сделай на верстаке одну из двух тёплых вещей. Швейный стол пока не нужен.<br>Пуховик из козьего меха: разложи 8 единиц козьего меха по схеме нагрудника.<br>Шерстяная рубашка: положи по нити в четыре угла, оставь верхнюю центральную ячейку пустой, а в остальные четыре ячейки положи шерстяную ткань. |
| `es_es` | La piel de cabra puede coserse en equipo de piel de cabra en la mesa de costura — tu primer conjunto de aislamiento.<br>Una vez que tengas cuero, cambia a equipo de cuero. | Fabrica una de estas prendas en la mesa de trabajo. Aún no necesitas la mesa de costura.<br>Abrigo de pelaje de cabra: coloca 8 unidades de pelaje de cabra siguiendo el patrón de una pechera.<br>Camisa de lana: coloca hilo en las cuatro esquinas, deja vacía la casilla superior central y llena las otras cuatro con paño de lana. |

</details>

<details>
<summary><code>quest.77D3DFE790706C4E.title</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | （新增） | 保暖上衣 |
| `en_us` | （新增） | Warm Clothing |
| `ru_ru` | （新增） | Тёплая одежда |
| `es_es` | （新增） | Ropa de abrigo |

</details>

<details>
<summary><code>task.4C40F7FE7CDD6B06.title</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | （新增） | 普通或染色玻璃块 |
| `en_us` | （新增） | Clear or stained glass block |
| `ru_ru` | （新增） | Блок обычного или окрашенного стекла |
| `es_es` | （新增） | Bloque de vidrio normal o de color |

</details>

<details>
<summary><code>task.4DD1A00DBDF57F87.title</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | 动物皮 | 山羊毛皮或羊毛布 |
| `en_us` | Animal Hide | Goat Fur or Wool Cloth |
| `ru_ru` | Шкура животного | Козий мех или шерстяная ткань |
| `es_es` | Piel de animal | Pelaje de cabra o paño de lana |

</details>

<details>
<summary><code>task.6AA62F26098A9C60.title</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | （新增） | 毛皮大衣或羊毛衬衫 |
| `en_us` | （新增） | Goat Fur Parka or Wool Shirt |
| `ru_ru` | （新增） | Пуховик из козьего меха или шерстяная рубашка |
| `es_es` | （新增） | Abrigo de pelaje de cabra o camisa de lana |

</details>

<details>
<summary><code>task.720418CA908F5AE9.title</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | （新增） | 普通或染色玻璃块 |
| `en_us` | （新增） | Clear or stained glass block |
| `ru_ru` | （新增） | Блок обычного или окрашенного стекла |
| `es_es` | （新增） | Bloque de vidrio normal o de color |

</details>

<details>
<summary><code>tooltip.kubejs.goat_fur</code></summary>

| 语言 | 旧值 / 原段 | 新值 / 新段 |
|---|---|---|
| `zh_cn` | （新增） | 在工作台用 8 张毛皮合成毛皮大衣 |
| `en_us` | （新增） | Craft a Goat Fur Parka with 8 Goat Fur at a crafting table |
| `ru_ru` | （新增） | Из 8 единиц козьего меха на верстаке можно сделать пуховик |
| `es_es` | （新增） | Usa 8 unidades de pelaje de cabra en la mesa de trabajo para hacer un abrigo |

</details>
