# F131｜食材展示全表展开与跨会话内存增长

**仓库已修复可定位的展开路径；约 700 MB 是玩家报告，不是实测节省量。** 未部署到本地实例或官服，未启动整包客户端。重连、重进与切维后是否留住多代对象仍待验证。台账 `committed_partial_fix / not_tested`。

基线 `astra/static-snow-20261224` 的 `fbd73ef1bf46c167c894e77528543dd47136785f`，以[当前环境](context/environment/CURRENT-ENVIRONMENT.json)为准（MC 1.21.1、NeoForge 21.1.268、262 顶层＋48 内嵌记录）。发行包按快照完整 SHA-256 校验，以下为短前缀。用公开源码、发行类及隔离 JVM 核对；不是对全部模组的排除证明。未改 JAR、腐败配置、查看器、把手或前批容器规则。

## 1. 已证实的机制和改动

- [TFC 4.2.16](https://github.com/TerraFirmaCraft/TerraFirmaCraft/tree/v4.2.16/src/main/java/net/dries007/tfc/common/recipes/ingredients) `6ba2f29803a2`：`NotRottenIngredient` 继承 `PreciseIngredient.getItems()`，逐物品建默认栈，跳过空栈。`setInvisibleNonDecaying` 对有 FOOD 的展示栈写入特殊日期；不是所有物品都有食品组件。`AndIngredient.getItems()` 只枚举第一项，再做 precise 展示修饰。`test` 仍要求所有子项成立，包括 `!FoodCapability.isRotten(stack)`。
- [NeoForge sources / userdev](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.268/)：`IntersectionIngredient` 同样是全条件 AND，但展示先 `flatMap` **每个** child 的 `getItems()` 再过滤。`Ingredient.java.patch` 在每个包装实例上按物品＋组件去重并缓存 `itemStacks`；父项结果很小也会经 `children` 持有子项大数组。`isSimple=false` 使同步可走自定义 codec，并不等于每次调用重算或整表上网。新实例才有新缓存，旧实例是否存活取决于引用链。
- [KubeJS build.381](https://www.curseforge.com/minecraft/mc-mods/kubejs/files/9396059) `e4539156a6e9` 的 `IngredientKJS.kjs$and` 对两个非空参数调用 `IntersectionIngredient.of`，换序无效。[KubeJS TFC 2.1.0](https://github.com/Notenoughmail/KubeJS-TFC/blob/v2.1.0/src/main/java/io/github/notenoughmail/kubejstfc/implementation/bindings/IngredientBindings.java) `6836ebcf827d` 的 `and(Ingredient...)` 则构造 `AndIngredient`。`99866b6` 用 [TFC.ingredient.and(ingredient, TFC.ingredient.notRotten())](../../../kubejs/server_scripts/const/recipeutils/tfc.js)，并原位修复 10 份 JSON。

|独立计数范围|总节点|含该条件的 intersection 前→后|tfc:and 非首项前→后|
|---|---:|---:|---:|
|`kubejs/data` 656 份 JSON|511|31→0|480→511|
|`recipes/kubejs.js` 5 条 `kubejs:*_style_sashimi`|25|25→0|0→25|
|两个附属的 110 个资源路径（含上述 10 份覆盖，删除前）|330|330→0|0→330|

三组首项、顶层及其它不安全位置均为 0（intersection 单列）。原 186 个 TFC 文件的 480 项不变。逐路径复核[本地证据](evidence/not-rotten-local-analysis.json)：31 项都是双子项，13 item＋18 tag，`farmersdelight:recipe/` 下 bacon_sandwich、chicken_sandwich、egg_sandwich、chocolate_pie、pie_crust、roast_chicken_block、shepherds_pie_block、stuffed_potato、sweet_berry_cheesecake、cutting/melon。脚本原 32 处 `notRotten(` 包括定义、内部调用、5 处注释；全库搜索未发现其它活动调用、正则拼装、启动或标签注入。54 个同哈希顶层样本中，合并物品标签声明并递归去重（非最终注册表）：`c:foods/raw_fish` 24、`c:foods/bread` 7、`tfc:usable_in_sandwich` 114、`tfc:usable_in_jam_sandwich` 131。缩窄会排除合法食材，保留。

### 仅改仓库 JSON 仍会漏掉 299 项

`7b76dd5` [数据阶段脚本](../../../kubejs/server_scripts/recipes/not_rotten_display.js)：只读 [Farmers TFC 2.1.8](https://www.curseforge.com/minecraft/mc-mods/farmers-tfc/files/9573212) `04827d63a648` 和 [KTFCC 1.4.1](https://www.curseforge.com/minecraft/mc-mods/kaleidoscope-tfc-cookery/files/9115679) `53ac6ac01d98` 的原生包。分别 189/301 份配方，80/30 份命中，230/100 项。前者 10 份取本包数据，不重复计数，另 70＋30 份修复 199＋100 项。蘑菇饭 1 处、混合沙拉 3 处的 `neoforge:compound` 是 **OR**，原封不动作为第一项。只处理已核双子结构。不改产物、数量、液量、条件、温度或腐败参数。

`RecipesKubeEvent.discoverRecipes` 早于脚本 recipes 回调，校验非空 `IngredientComponent` 可经 `hasNoItems()` 提前展开。故在 `generateData` 生成同路径虚拟资源，局部 reader 和资源管理器用 `finally` 关闭。隔离包序实测 `after_mods` 和 KJS 文件包均可能早于最后的 `mod/farmerstfc`；改用 `last` 且优先取同路径 `kubejs/data`。不追加新 ID。后续 `fluid_bucket_fixes.js` 仍移除 `farmersdelight:cooking/{hot_cocoa,pumpkin_soup,onion_soup,glow_berry_custard}`（10 个条件），不复活原方。通用、TFC、农夫删除与 `misc.js` 替换未发现其它目标删除。KTFCC 的 `kaleidoscope_cookery:*_style_sashimi` 用刺身，不是 `kubejs:` 的生鱼标签路线。

### 可复查的验证

`2fc4210` 静态回归（仓库根目录，有基线提交的 Git、Python 3、Node；不启动游戏）。两种模式均通过；第二条需两只同哈希 JAR，目录为示例。若 Git Bash 的 node 是包装脚本，可先 `export NODE="$(node -p 'process.execPath')"`。

```sh
check=docs/astra/2026-12-24-static-snow/tools/check-not-rotten.py
python "$check"
python "$check" --mods 'E:/TFCR2 1.1/.minecraft/versions/tfcr211/mods'
```

遍历 JSON、按基线独立推导目标结构并深比对，运行真实 helper、刺身脚本及两遍生成回调（Node 模拟绑定和资源输入）；默认用夹具，带 `--mods` 则核对全部 110 路径。扫描显式 ID 和字面量 `event.remove`，不能推演任意 JS 或未知数据包。94 份 KJS 脚本语法、台账和 `git diff --check` 另验。

**另外实际跑过隔离 JVM，不是 Node 自证。** JDK 21、NeoForge `forgejunitdev`，使用同哈希 TFC、Patchouli、KJS、Rhino build.91、KJS TFC、FirmaLife、农夫乐事、Farmers TFC、森罗厨房和 KTFCC。`ServerScriptManager.createPackResources` 加载测试脚本，再 reload 一次。Rhino 调用改前后 helper 后用 `Ingredient.CODEC` 编码，物品与标签均验证。标签实得：

```json
{"type":"neoforge:intersection","children":[{"type":"tfc:not_rotten"},{"tag":"c:foods/raw_fish"}]}
```

```json
{"type":"tfc:and","children":[{"tag":"c:foods/raw_fish"},{"type":"tfc:not_rotten"}]}
```

- 两轮各输出一次 `farmerstfc: 199 ingredients fixed, 10 local recipes kept` 和 `ktfcc: 100 ingredients fixed, 0 local recipes kept`。虚拟包 110 份 JSON 与独立推导结果相等；用内建 RegistryOps 解 `Recipe.CODEC` **110/110**。抽查 bacon_sandwich、mixed_salad、cold_style_sashimi 最终取 Last。
- 7,703 个物品的测试注册表，分别用新包装构造苹果＋非腐败，调用父 `getItems()` 一次后只读子 `Ingredient.itemStacks`：两者父项均 1，旧子项 **7,702**，新子项 **null（未展开）**。手工附 FOOD 组件，未腐败正例通过、`setRotten` 和错误物品均拒绝，新旧一致。不是自然腐败计时或整包堆采样。
- 隔离加载有 `DEDICATED_SERVER` 侧 `Button` 类加载错误，断言完成、退出码 0。没有执行全套配方事件、最终标签绑定、客户端渲染或多人联机；不能称重启零报错。

## 2. 生命周期：另案取证

以下“已证实”限当前发行类的行为，不代表已证实泄漏。没有找到应当从本包脚本删除的重复注册；未添加强制 GC、全局清缓存或停用模组。

|对象|源码／发行类已证实|高度怀疑或需实测|
|---|---|---|
|KJS、FTB|3 份 client 脚本中 hide 被注释、tooltip 为静态提示；过滤器事件传 200 个栈，FTB Quests 2101.1.42 `DisplayStacksCache` 懒建 `extraCache`，`clear()` 置空，普通缓存上限 1024。15 份 `server_scripts/event` 中登录、复活、边界与维度处理用局部变量，静态集合为 ID；未见重进内套注册或保存世界、玩家、背包、配方管理器。`ScriptManager.reload → ScriptType.unload` 清脚本和原生监听列表；`serverStopped` 重置注册表上下文、清调度队列。|需查退出到下一次 reload 之间 `ScriptType` 的闭包和 FTB 缓存是否间接留住旧世界；不能把 reload 清理等同于每次退出都清理。|
|TFC、KJS TFC|`ClientForgeEventHandler.onRecipesUpdated` 更新数据，开标题／多人列表调用 `IndirectHashCollection.clearAllCaches`，该类的索引重载先清映射。KJS TFC `DataTypes` 有复用索引的查询，绑定返回新 ingredient 包装。|未见 binding 维护按轮追加的大列表；需查持有整批 recipe 的上级。|
|JEI 19.76.1.484|`StartEventObserver` 等登录和配方同步，资源 reload 或符合条件的配方更新可重启；退出有玩家时清 ClientRecipes 并停止。`JeiStarter` 重建 ingredient manager，stop 通知插件、执行并清回调。`CategoryRecipeValidator` 读取 `getItems()`。|高度怀疑重建会放大旧写法分配；插件保存旧 runtime 需堆证。Clone 清玩家相关缓存，不代表每次换维都同步新配方。|
|EMI 1.1.24、Accelerator 1.1.4|配方＋标签触发 `EmiReloadManager`，worker 清列表再建索引，含 JEI 桥；`EmiIngredient.of` 读 `getItems()`，断线异步 clear。Accelerator 有磁盘栈缓存、延迟搜索和后台线程。|**优先查** `EmiRecipes.recipeIds`：`clear()` 在 level 非空时反而从当前 manager 重填，空时未重置，可能保留最近一代，不证明累积多代。另查 `MinecraftClientMixin.reloadResources` 每次新建单线程池且该处无 shutdown，单独比较资源重载后线程数。|
|OEI 1.0.10、Polymorph 1.2.0|OEI 的 `SimpleJsonResourceReloadListenerMixin` 在 prepare 返回时替换 ID；`ItemReplacementCache` 主要是 ID、规则与 Item 索引，有失效路径。Polymorph `RecipeCache(10)` 持输入副本和 RecipeHolder 列表，弱引 manager，下一次查到 manager 变化才清条目。|需查静态 `BlockEntityTicker.TICKABLE_BLOCKS` 的方块实体／玩家监听者、`RecipeManager.polymorph$context`；未证实两者保存每轮全表。|
|AllTheLeaks 1.1.12|[交接](context/HANDOFF-KIMI-20261223.md)记载 18:25 报 +1360 MB 和 IntegratedServer／ClientLevel 残留，不是本次实测。该版 KJS 两个相关补丁的版本范围止于 7.1 build.181／187，不覆盖 7.2 build.381；EMI 补丁在 Clone 清 history。仓库 `config/alltheleaks.json` 的 `ingredientDedupe=false`。|需核对本机配置、实际 mixin 应用和下一次统计；不凭 WARN 或报告关闭问题，不盲开去重。|
|季节与远景|Ecliptic 0.15.6.2 有 Level.Unload 清理，VoxyCompact 0.2.14-alpha-v3-2 在 logout 清 biome cache。estfc 0.1.6-beta `RegionClimateCache.bind` 换 level 清表，弱引 level；`RegionClimatePayloads` 提交的任务捕获 ServerLevel/server。停服清表并更新 generation，但不在此关闭固定线程池。Voxy 0.2.16-beta+1.21.11 有 shutdown；Roxy 0.4.2.1 的 `RoxyMinecraftLevelMixin` 在 setLevel 切换状态、清队列，disconnect 调 retireWorld（注入 `require=0`）。|高度怀疑预取负载可与配方分配并存：仓库半径 8192、请求 512/t、提交 1024/t、配置 24 线程；查异步积压是否排空。需核对 Roxy 实际注入、旧 WorldEngine、直接内存和显存，不能由 RSS 判 Java 泄漏。未调雪景配置。|

## 3. 风险与外部修复边界

- `last` 会优先于外部同路径包；此次保留仓库同路径覆写，不能保证未知第三方覆写仍胜出。按 `config/global_packs.toml` 查 `datapacks/`、`resourcepacks/`、`global_packs/{required_data,optional_data}/`、`saves/<测试世界>/datapacks/` 及 `kubejs/data/*.zip`。升级两附属后重验；未识别形状不猜改。按环境 JSON 复核 `mods/<file>`，尤其 `mods/firmalifehardcore-neoforge-0.3.4-beta-tfc4.2.16-fix.jar`、`mods/CastIronGrill-NeoForge-1.21.1-3.1-tfc4.2.16-fix.jar` 的 `data/*/recipe/` 和查看器插件。联机要改隔离服提供的配方，单改客户端不能替换远端同步数据。
- **只有堆证实后**才考虑外部修补：若 GC root 为 `EmiRecipes.recipeIds`，在 `EmiReloadManager$ReloadWorker.run` 的断线 clear-only 分支、调用 `EmiRecipes.clear()` 后且确认仍为同一次断线时置空本代映射，不动正常 reload；若为 `RegionClimatePayloads.serverWorker` 队列，停服时取消未开始的旧代任务、释放池引用并在新服重建，回调校验代次。先对照连接竞态、旧代数量；均未在仓库注入。

## 4. 隔离客户端 A/B 复测

1. **先留未改对照**：备份当前 tfcr211 文件和哈希，在两个独立目录复制同一环境。A 保留原 `kubejs`（仓库对照 `fbd73ef`），B 仅同步 `git diff --name-only fbd73ef HEAD -- kubejs` 的 12 个文件。新建测试档及其副本，不碰正式存档或官服。匹配隔离服，锁定 JDK、堆参数、视距、种子、观察位置、缓存初态。每组冷启动新 JVM，组内不重启。
2. 分组：菜单→首次进世界；同档退菜单再进 ×3；两个测试世界交替 ×3；断开／重连同一隔离服 ×3；主世界↔下界或其它维度往返 ×5（两端分别取点）；同世界 `/reload` ×3；另测 F3+T 和 JEI／EMI 查看、翻页、返回 ×3。为重连、换维各留一组不打开查看器对照，记录实际配方同步和 viewer reload 次数。每次到达、退出回菜单后，等后台加载结束并固定静置 60 秒再采样，疑似积压再等 5 分钟复测。
3. JDK 21 PowerShell，在本地私有采样目录，按任务管理器确定 **Java PID**。每组开一次 JFR；每个点改 `$point` 后执行中间四行。仅诊断时手动采样，不在游戏脚本定时 GC。核实 GC 日志有完成的收集，否则标记不可比。

```powershell
$mc = 12345; $group = 'A-rejoin'
jcmd $mc JFR.start name=mem settings=profile
$point = "$group-1-menu"
jcmd $mc GC.run
jcmd $mc GC.heap_info | Out-File "$point-heap.txt"
jcmd $mc GC.class_histogram | Out-File "$point-live.txt"
# 组末；首轮与末轮同状态可另存活对象堆，预留磁盘，文件名不能重复
jcmd $mc JFR.stop name=mem filename="$group.jfr"
jcmd $mc GC.heap_dump "$point.hprof"
```

4. 每行记录 `A/B、组/轮次/位置、GC后used MiB及差值、JFR分配样本和调用栈、ItemStack/ItemStack[]、Ingredient、RecipeHolder及具体Recipe子类实例数、ClientLevel/IntegratedServer、ATL计数、MAT dominator/retained bytes`。按相同点比较斜率，查 `Recipe → Ingredient → children → itemStacks` 及排除弱引用后的 GC roots；区分分配峰、一代常驻和每轮约 700 MB 净增。若 Java 堆平稳但 RSS 涨，单查 native/显存。堆、JFR 和原始日志不外传。
5. 核 `logs/latest.log`、`logs/kubejs/server.log` 的 `[F131]` 199/10、100/0，核最终 ID、删除和解析报错。分别测新鲜／已腐败的生鱼、番茄、甜莓、混合沙拉替代项和切瓜，检查 JEI／EMI 展示、填充、产量、液量和余物。待真实数据回填台账。
