# FB-01 结果：铁把手、搬运、容器与两项试验

**仅仓库静态验证，尚未验收游戏行为。** 分支 `astra/static-snow-20261224`，起点 `a1838c80b45fad5f50b11242a789bdf22a6ed162`，版本以 [tfcr211 快照](context/feedback/current-mod-jar-filenames.txt) 和 [交接](context/HANDOFF-KIMI-20261223.md) 为准，不用 1.0 manifest。

| 层次 | 本轮状态 |
| --- | --- |
| 仓库 | 5 个实现提交，9 个需同步的文件见下表。另更新[台账](ledger/feedback-ledger.json)和本文。 |
| 本地实例／官服 | 交接记录中仅 Carry On 试版已在本地快照；本轮未同步新改动，未部署官服、未改 JAR。 |
| 重启／加载 | 未运行游戏。旧启动日志不能证明本轮脚本、标签、配方或维度数据加载成功。 |
| 实机／隔离服 | 未测试。F003、F004、F005、F006、F012、F032、F123、F130 均排队；铁把手是单独决定，不增设反馈 ID。 |

## 同步与回退

关闭游戏和隔离服，备份 `tfcr211` 副本、测试世界和两端对应文件到带时间戳的 `instance-backups/`，记录原文件哈希及原先不存在的路径。先留一份未改对照，以下按组同步到客户端副本和匹配版本的隔离服，路径相对实例根目录。已有二次改动先合并差异，勿整包覆盖。

| 组／提交 | 文件 |
| --- | --- |
| F123 `4313a12` | `kubejs/data/sable/dimension_physics/overworld.json` |
| F032 `d21c973` | `kubejs/data/kubejs/tags/item/tfcr/industrial_plates/iron.json`（新增）<br>`kubejs/data/kubejs/tags/item/tfcr/industrial_plates/copper.json`（新增）<br>`kubejs/server_scripts/recipes/create/create.js`<br>`kubejs/server_scripts/recipes/kubejs.js` |
| 铁把手 `fab2425` | `kubejs/server_scripts/recipes/aerospace.js`<br>`kubejs/server_scripts/recipes/jei_cleanup.js` |
| F005 `de8d177` | `kubejs/server_scripts/recipes/fluid_bucket_fixes.js` |
| F006 `2a42f3e` | `kubejs/data/kaleidoscopetfctavern/recipe/crafting/kaleidoscope_tavernbarrel.json`（新增同 ID 覆盖） |

另核对 `config/carryon-common.toml`，仅在隔离环境缺少对应规则时同步快照。每组完整重启，先查两端 KubeJS 报错、`RecipeManager` 解析失败、标签缺项及同 ID 冲突，再查实际配方、JEI／EMI 与下述生存测试。记录构建、实际注册名、组件、数量、重登结果；加载与玩法结论分别回填。回退时恢复该组备份，删除仅本轮新增的文件，板材标签与两个引用脚本一起回退。不要用 `rollback-1.0` 覆盖现有实例。

## 铁把手

- 核对 [Create Aeronautics 1.3.3](https://modrinth.com/mod/create-aeronautics/version/demX2roU) 内嵌的 Simulated 1.3.3 数据：`simulated:iron_handle` 上格 `#c:nuggets/iron`、下格 `create:andesite_alloy`，产 1 个。铜和 16 色配方均以铁把手为输入。`simulated:handle_undye` 用 `#simulated:handle_variants`（铜及 16 色）反向产铁把手，**必须按 ID 另删**。现在输出过滤与查看器仅豁免精确的 `simulated:iron_handle`；未新增替代配方或解禁其它把手。
- [NeoForge 21.1.268](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.268/) 的 `data/c/tags/item/nuggets/iron.json` 有 `minecraft:iron_nugget` 和可选 `#forge:nuggets/iron`。核对 [TFC 4.2.16](https://github.com/TerraFirmaCraft/TerraFirmaCraft/tree/v4.2.16/src/generated/resources/data)、本包标签和 OEI 未见删除该铁粒；没有假设存在 TFC 粒。`kubejs:crafting/iron_nugget_from_wrought_iron` 用 1 锻铁锭拆 9 粒；`remove.js` 删的是原版反向合锭。安山合金有包内 `tfc_aeronautics:casting/andesite_alloy_ingot` 和 `andesite_alloy_fire_ingot` 两条浇铸数据。未改全局标签或弹簧用杆规则。实际合并标签须进服核对。
- **待测**：用生存材料拆粒、取得合金，核对标签和上下顺序、产量；JEI／EMI 仅见铁把手原路线，铜、染色和旧变体去色均不出结果。联机重登后用铁把手移动小型物理结构、松手、拆解并核对两端状态。

## Carry On 复核

**配置已在本快照，运行验证待做。** `4660d9b` 是既有配置提交，不是本轮新修。`tomllib` 对比[补丁](context/feedback/patches/carryon.patch)、回退样本、试版和当前 TOML：`useWhitelistBlocks=false`；仅 `forbiddenTiles` 从 223 到 313 条，去重 216 到 306，旧项全保留，新增 90 条无遗漏。当前与试版一致，不重复追加、不清理历史重复项。生物、叠放未变。

按 [2.2.8 ListHandler](https://github.com/Tschipp/CarryOn/blob/v2.2.8/Common/src/main/java/tschipp/carryon/common/config/ListHandler.java) 与 [StringHelper](https://github.com/Tschipp/CarryOn/blob/v2.2.8/Common/src/main/java/tschipp/carryon/utils/StringHelper.java) 的通配片段顺序校验名称。旧 `kaleidoscopecookery:*` 不能代替 `kaleidoscope_cookery:*`；正确项以及 `kaleidoscope_tavern:*`、`kaleidoscopetfctavern:*`、`ktfcc:*`、`firmalife:*` 均在。普通箱子、原版木桶和熔炉未命中名称规则。名称检查不等于注册表、标签及其它模组最终判定；交接中 `carryon:block_blacklist` 缺项是另一条标签问题，本轮未改。

### F003

`tfc`、`afc`、`beneath` 的 `wood/loom/*` 及 `tfc:power_loom` 均在禁搬表。单人和隔离服各放固定数量纱线，对比原地完成和尝试搬运后完成：应不能搬起，核对进度、剩余原料、布匹和重登总数。

### F004

`create:*`、AFC 的 `wood/keg/*` 与 `wood/keg_sub/*`、踩桶、压榨机以及 `sable_schematic_api:*` 规则都保留。取实际主件和边缘件 ID，从不同面尝试搬运，检查原位交互、是否留空壳及重登状态；投影设备同测。再测普通箱子、原版木桶、熔炉可正常搬放。

### F130

TFC、AFC、Beneath 的 `wood/barrel/*` 均在。森罗 `kaleidoscope_tavern:barrel` 和 AFC 酒桶只是候选，需记录准星处 ID。先单人再隔离服，空桶、定量满桶、酿造中分别测主副部件及各面，应留在原位，重登后核对桶体、物品与液量。不要在正式档做卡手恢复试验。

### F012

**未改扳手旋转**：缺桶和扳手 ID、朝向及主件位置，不能从禁搬规则推断已修。独立在副本用空桶及定量满桶，分别对主件和侧面旋转，记录前后朝向、桶体、掉落、液体和重进结果。与 F130 的关联只用于分辨操作路径。

## F005

**只修制酸时的额外返桶，不改蓄电池配方。** 旧 `kubejs:crafting/redstone_acid` 用 `tfc:fluid_content` 判断至少 1000 mB 水，不限木桶。`primary_ingredient` 并不禁止返桶：[AdvancedShapelessRecipe](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/recipes/AdvancedShapelessRecipe.java) 未指定 `remainder` 时走父类；[FluidContainerItem](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/items/FluidContainerItem.java) 非空时申报同型空桶。这样既有专用酸桶成品，又有水容器余物。

仍移除上游 `immersiveengineering:crafting/redstone_acid`，沿用原 KubeJS ID，恢复 [IE 12.4.2-194 原配方的包装](https://github.com/BluSunrize/ImmersiveEngineering/blob/583a182549d284a35c813b55ac2a0d1fddcf945a/src/generated/resources/data/immersiveengineering/recipe/crafting/redstone_acid.json)：[no_container_item](https://github.com/BluSunrize/ImmersiveEngineering/blob/583a182549d284a35c813b55ac2a0d1fddcf945a/src/main/java/blusunrize/immersiveengineering/common/crafting/INoContainersRecipe.java) 令本次合成余物为空。改用 `neoforge:components` 严格匹配标准水木桶，避免吞掉钢桶、大桶或附加组件。以下为**静态路径与验收预期**，不是实测数：

| 步骤 | 容器输入及流体 | 产物和余物路径 |
| --- | --- | --- |
| 取水／`kubejs:filling/wooden_bucket_water` | 1 空 `tfc:wooden_bucket` + 1000 mB `minecraft:water`，与 `config/tfc-server.toml` 容量一致 | 1 同型桶，`tfc:fluid` 为上述 ID 和量，不多出容器 |
| 制酸 | 上述 1 桶 + 4 `minecraft:redstone` | 1 `immersiveengineering:redstone_acid_bucket`（1000 mB `immersiveengineering:redstone_acid`），此步 0 空桶 |
| 低／中／高压蓄电池，分别测试 | [IE `crafting/capacitor_lv`、`_mv`、`_hv`](https://github.com/BluSunrize/ImmersiveEngineering/tree/583a182549d284a35c813b55ac2a0d1fddcf945a/src/generated/resources/data/immersiveengineering/recipe/crafting) 均为有序合成，单个 `r` 位为 `immersiveengineering:fluid_stack`，`#c:redstone_acid` 1000 mB；用上步 1 桶和各档其余材料 | 每次 1 台对应蓄电池，酸耗尽；[IEFluids.makeBucket](https://github.com/BluSunrize/ImmersiveEngineering/blob/583a182549d284a35c813b55ac2a0d1fddcf945a/src/main/java/blusunrize/immersiveengineering/common/register/IEFluids.java) 声明 `Items.BUCKET` 余物，[OEI 映射](../../../kubejs/data/oei/replacements/tfc_unification.json) 为 `minecraft:bucket` → `tfc:wooden_bucket`。最终 ID、组件及能否再取水未实测，不视为已确认转换。 |

**待测**：每档独立从 1 个空木桶开始，逐步记工作格、光标、背包、地面和机器内木桶／酸桶／原版桶的 ID、件数及 mB。普通取出、Shift、自动合成分测；每步容器总数应为 1，最后仅 1 空桶，重登再取水。空桶、不足量、错液、钢桶和带数据大桶不应匹配此制酸配方。其它装酸容器走各自余物，不能用专用桶结果代推；若返出原版桶或不能取水，保留实际 ID、组件和首次分歧步骤。

## F006

核对 [森罗酒馆 TFC 移植 1.0.0-TFCR](https://github.com/GranniXXie/kaleidoscopetfctavern-TFCR/releases/tag/1.0.0-TFCR) 公开发行数据（不是 1.20.1 原项目）：`kaleidoscopetfctavern:crafting/kaleidoscope_tavernbarrel` 原为普通有序合成，`aba / b b / cbc`，`a` 为 `#tfc:lumber`、四格 `b` 为 `#tfc:barrels`、`c` 为 `#minecraft:logs`，产 1 `kaleidoscope_tavern:barrel`。不是 `tavern_berry.js` 的酿酒配方。TFC 4.2.16 的[物品标签](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/generated/resources/data/tfc/tags/item/barrels.json) 自带 20 种桶；[BarrelBlockItem](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/v4.2.16/src/main/java/net/dries007/tfc/common/items/BarrelBlockItem.java) 始终申报余物并返回默认实例，空桶也会返。

同 ID 数据覆盖为 `kubejs:shaped`。`b` 以 `neoforge:components` 严格匹配该标签各物品的默认组件，防止消耗含 `tfc:barrel` 内容或其它额外数据的桶；[KubeJS 2101.7.2-build.381](https://modrinth.com/mod/kubejs/version/GDXCpKlp) 的 `kubejs:ingredient_actions` 只对大桶标签执行 `kubejs:consume`（[余物分派与动作](https://github.com/KubeJS-Mods/KubeJS/tree/2461c98c80ed720cb90a921debcbc16cd92de9f0/src/main/java/dev/latvian/mods/kubejs/recipe/ingredientaction)）。图案、木料、产量不变，不改全局桶物品、标签或其它配方。

**待测**：先 4 只同木种新空桶，再混用标签内不同木种，普通与快捷合成每次应净耗 4 桶、2 木料、2 原木，只得 1 酒桶。轮换其中一格为装液、封存物品或改名桶，应无结果且不损失内容。核对 JEI／EMI 填充、自动合成、地面及重登库存，并回归其它应保留容器的配方。

## F032

仅合并[板材补丁](context/feedback/patches/materials.patch)的四处输入和两个标签，不用旧工作区整份脚本覆盖当前文件。`#kubejs:tfcr/industrial_plates/iron` 仅含 `create:iron_sheet`、`immersiveengineering:plate_iron`；`#kubejs:tfcr/industrial_plates/copper` 仅含 `create:copper_sheet`、`immersiveengineering:plate_copper`。未套用含群峦薄板的 `#c:plates/iron`。

| 原配方 ID | 板材 | 产物 |
| --- | --- | --- |
| `create:crafting/kinetics/elevator_pulley` | 铁 ×1 | 升降机滑轮 ×1 |
| `create:crafting/kinetics/hose_pulley` | 铜 ×1 | 软管滑轮 ×1 |
| `kubejs:chest` | 铁 ×2 | `minecraft:chest` ×7 |
| `kubejs:barrel` | 铁 ×2 | `minecraft:barrel` ×6 |

**待测**：各配方分别用 Create 板、IE 板，两格再混用；群峦锻铁／铜薄板及错金属应失败。核实产量、JEI／EMI 自动填充、机械合成、管道供料和自动化入口是否遵循同一限制。原 F032 的黄铜锭、粒、触媒互认并未解决；D05 的黄铜识别只作关联线索。本轮不统一锭、粒、粉、液体。

## F123

只改主世界 `pressure_function`，维度、优先级 2000 和其它字段不动，未改重力、火箭、跨维度或入轨设置。节点与[试验目标](context/feedback/patch-workspaces/test-atmosphere/overrides/kubejs/data/sable/dimension_physics/overworld.json)一致。按 [Sable 2.0.7 插值](https://github.com/ryanhcode/sable/blob/mc1.21.1-2.0.7-neoforge/common/src/main/java/dev/ryanhcode/sable/physics/config/dimension_physics/BezierResourceFunction.java) 从 −64 到 20000 每 0.1 格校验 200641 点：非负，Y≤500 与基线相同，500 以上单调不增，1800 起为零。Y=500／1000／1500／1800 分别为 0.94／0.6070824／0.1206827／0。

**待测**：1800 是首轮试值，零气压不是硬限高，惯性可能冲过气压线。用同存档、同载具和载重比对原曲线与试验版；超轻热气球、多旋翼、货运飞艇、自动航线及无动力滑行分别记最高 Y、垂直速度、持续爬升、断动力回落和维度。另验证正常火箭可越过 Y=20000 正常换维，不能以曲线静态值判定失重已修。

## 静态验证记录

- Python 严格解析变更 JSON、`tomllib` 解析 Carry On 样本与当前配置及 TFC 桶容量；校验压力、材料标签成员、引用和产量。反向替换四个输入后脚本与基线一致。
- 5 个改动脚本逐一 `node --check`。用 Node 模拟事件收集过滤器：按 18 个把手 ID 加去色共 19 条，只留原铁把手配方，查看器隐藏其余 17 个；另测不同命名空间和近似名。制酸脚本与基线对比，其余 28 条登记配方和 30 条移除规则不变。森罗覆盖与移植版原 JSON 逐字段对照，核查 KubeJS 动作及 NeoForge 组件字段。这些检查不执行模组加载器。
- 台账严格核对 F001–F130、D01–D29 共 159 个唯一 ID、状态枚举、引用提交；只改上述 8 项，另 151 项保持原样。关联不表示同根因或关联项已处理。`git diff --check` 及文件范围检查通过，无 JAR、日志、存档、凭据或私密材料。未执行 FB-02、ST-01 等其它批次。
