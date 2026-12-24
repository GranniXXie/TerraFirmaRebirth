# Batch FB-01：P0 静态可修项＋Codex 已拍板决定

本批次是**下一次默认 Astra 任务**。目标是在 GitHub 上产生经过静态验证的修复提交，不是只整理清单。除本批次明确工作外，先把其它反馈条目的状态保持原样，不要虚构审查结果。

工作分支：`astra/static-snow-20261224`。不得动 `main`。

## 1. 先读和核对

1. `AGENTS.md`、上级 `TASK.md`、`BATCHES.md`；
2. `context/feedback/1.1.0-update-checklist.md`、`1.1.0-integration.md`、`1.1.0-feedback.md` 的 P0 部分；
3. `context/HANDOFF-KIMI-20261223.md`；
4. `ledger/feedback-ledger.json`；
5. `context/feedback/patches/` 和 `context/feedback/patch-workspaces/`；
6. 当前仓库的 `kubejs/server_scripts/`、`kubejs/data/`、`config/carryon-common.toml`。

分支当前 `kubejs/` 与本地当前实例在统一换行后内容一致，`config/ftbquests` 已同步 36 个有内容差异的文件。`manifest.json` 仍是 1.0 的，不要据此判断当前模组是否安装；参考 `context/feedback/current-mod-jar-filenames.txt` 和交接记录。

## 2. 铁把手解禁（已拍板，必须实施）

目标：只解禁 `simulated:iron_handle`，铜把手和染色把手保持原有删除／隐藏限制。

当前已知：
- `kubejs/server_scripts/recipes/aerospace.js` 有 `event.remove({ output: /simulated:.*handle.*/ })`；
- `kubejs/server_scripts/recipes/jei_cleanup.js` 隐藏 simulated 的 handle；
- 上游原配方使用 Create 安山合金和 `#c:nuggets/iron`。

要求：
- 将移除规则和 JEI 隐藏规则改成精确排除 `simulated:iron_handle` 的写法，不要整组删除脚本；
- 核对 `#c:nuggets/iron` 在当前 TFC 4.2.16／整合包标签中的实际成员。若不能形成可获得铁材料配方，使用当前真实铁粒／等值材料补齐，不猜注册 ID；
- 搜索并核对上游去色／染色把手配方，防止 `event.remove({ output: ... })` 被放宽后意外恢复铜或染色把手路线；
- 只静态验证铁把手路线，实机合成、JEI／EMI、联机重登与移动小型结构写入测试队列。

## 3. Carry On：F003／F004／F012／F130

- `config/carryon-common.toml` 已同步本地当前版本，`forbiddenTiles` 本地已从 223 扩到 313。确认配置内容和 GitHub 补丁意图，不要回退或重复追加数百条；
- 复核错误命名空间 `kaleidoscopecookery:*` 与正确 `kaleidoscope_cookery:*`，以及森罗酒馆、AFC、Beneath、织布机、主副部件等规则是否仍存在；
- 如果补丁中还有未进当前配置的高置信条目，补齐；否则明确写“配置已在本快照，运行验证待做”；
- 普通箱子、原版木桶等已确认正常对象不要误加禁止；
- F012 扳手旋转是不同路径，不与 Carry On 合并归因。

## 4. F123 高空物理：应用已准备的 Atmosphere 试验

这是 Codex 制作并标注为本轮决定的试验，不是让你重新设计曲线。

- 目标文件：`kubejs/data/sable/dimension_physics/overworld.json`；
- 参考：`context/feedback/patch-workspaces/test-atmosphere/overrides/kubejs/data/sable/dimension_physics/overworld.json` 与 `context/feedback/patches/atmosphere.patch`；
- 先与当前目标文件 diff，再把试验气压曲线应用到当前文件。不要用旧的 `rollback-1.0` 或整份旧文件覆盖其它无关结构；
- 设计要点：Y≤500 原样，500–1800 气压平滑降至 0，Y=1800 及以上为 0；保留原重力、火箭、跨维度和入轨设置。参考说明里的抽查点约为 Y=1000 → 0.607、Y=1500 → 0.121；以补丁目标 JSON 为准并验证单调性；
- 在结果文档明确：Y=1800 是首轮试值，气压为 0 不等于瞬间最高高度，惯性冲过气压线需要实测；特别要测超轻热气球、多旋翼、货运飞艇、自动航线和正常火箭跨 20000 换维；
- 此项只提交仓库配置，不声称已应用到本地或官服。

## 5. F032 工业板材：应用已准备但当前只保留工业板入口的试验

参考：
- `context/feedback/patch-workspaces/test-materials/`；
- `context/feedback/patches/materials.patch` 与 `test-materials-recipes.diff`；
- `context/feedback/1.1.0-integration.md` 的 F032 节。

要求：
- 新增两个标签 `kubejs:tfcr/industrial_plates/iron` 与 copper 对应的原路径标签文件（实际 ID 以补丁 JSON 为准）；
- 标签只允许 Create 和 IE 对应的铁／铜工业板两个 ID，不要把 `tfc` 薄板放进测试标签；
- 把补丁针对的 4 条入口配方应用到**当前** `kubejs/server_scripts/recipes/create/create.js` 和 `kubejs.js`。先用 diff 找到具体改动，做语义合并；当前文件可能有后续修改，禁止直接用旧测试工作区整份覆盖；
- 升降机滑轮、箱子、木桶铁板和软管滑轮铜板的输入必须使用新标签，保持原产物与数量；
- 不顺便统一全部锭、粒、粉末、液体。本次只落地已准备且边界清楚的工业板入口试验；
- 写明实机测试：Create 板与 IE 板分别可用；群峦薄板和错材料失败；产量、JEI／EMI 自动填充、机械合成、管道／自动化入口检查。

## 6. P0 中可静态高置信处理的容器／返桶问题

阅读 F005、F006 以及相关的 `server_scripts/recipes/fluid_bucket_fixes.js`、酒桶／森罗配方文件。

- 对 F005 红石酸合成与蓄电池返桶：列出每个步骤实际容器输入、容器输出、流体体积与物品返还路径；若存在脚本明确重复返还或容器转换错误，做最小修复；若证据不足则标记 `runtime_reproduction_required` 并给出逐步清点测试。
- 对 F006 森罗酒桶合成返还大桶：找到实际配方和输入标签／余物行为。若可通过精确输入、容器余物或专用配方静态修复而不破坏其它桶，则实施；不要直接把所有 `tfc:barrels` 替换为单一桶。
- 本项允许结论是“证据不足、需实测”，但不能无调查地跳过。

## 7. 台账、验证、提交和推送

更新 `ledger/feedback-ledger.json` 中你实际审查／修改的条目：
- 不删除任何条目，保留原有 159 个 ID 及后续追加的反馈，保持 ID 唯一，count 以台账文件为准；
- `code_status` 只在确有代码提交时写 `committed_static_fix`；
- `runtime_status` 保持 `not_tested` 或改成有理由的 `test_queued`，绝不能写 `test_passed`；
- `commit_shas` 可写本批次最终提交哈希（可在提交前最后一笔补充，或单独 docs commit）；
- 用一句话写明处理依据或下一步测试；
- F121 只可写公开、脱敏的测试状态，不得添加玩家身份、原始视频线索或疑似利用步骤。

创建 `RESULT-FB-01.md`，列出实际改动、未改项和原因、静态验证结果、需要同步到本地测试实例的具体文件、隔离测试步骤。

静态验证至少包括：
- JSON 严格解析、TOML `tomllib` 解析；
- 新标签 ID 与配方输入引用一致；
- JavaScript 基本语法检查（如环境有 `node`，用 `node --check`）；
- 铁把手规则只放行 iron_handle，没有放开其它 handle；
- F123 气压数组非负、Y≤500 不变、500 以上单调不增、1800 起为 0；
- 原有 159 个 ID 及全部追加反馈 ID 完整，`count == len(items)`；
- `git diff --check`，无 JAR、日志、凭据或私密备忘。

可以分成逻辑清楚的多个 commit。最后：

```bash
git push origin astra/static-snow-20261224
```

确认远端分支已更新后结束。
