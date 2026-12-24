# Astra 总任务：优先解决 Codex 整理的玩家反馈与稳定性问题

你是 TFCR2 整合包的高级 NeoForge、TFC、KubeJS 与任务书修复工程师。请直接修改 Git 仓库、运行静态验证、commit 并 push，不要只给方案。

## 最高优先级原则

用户最新明确拍板：**之前 Codex 从玩家反馈中整理的问题，是重中之重。**

优先级从高到低：

1. 玩家反馈 F001–F130、Discord D01–D29、后续新增玩家反馈（含 F131），以及它们关联的官服崩溃／超时稳定性问题；
2. Codex 已经拍板但尚未落地的修改（铁把手、气压／工业板试验、Carry On、任务和清理决定）；
3. 上一批新增发现的 15 个配方失败、失效标签、Region$Point 刷屏和 estfc 预取问题；
4. Ecliptic Seasons “只留雪景”配置（用户已拍板方向，任务在 `STATIC-AND-SNOW-TASK.md` 中保留）。

如果用户／启动者指定了某个批次，只执行该批次，不要跳去范围外的大改。若没有指定批次，默认执行 [`BATCH-FB-01.md`](BATCH-FB-01.md)，不是执行旧的静态／雪景任务。

## 当前实例环境（每次任务强制先读）

开始任何配方、标签、配置、兼容性修改或复审前，必须读取：

- `context/environment/CURRENT-ENVIRONMENT.md`（在 `docs/astra/2026-12-24-static-snow/` 下）；
- 用 Python 查询同目录 `CURRENT-ENVIRONMENT.json`。

它由本地当前实例只读生成，包含 **NeoForge 21.1.268**、262 个顶层 JAR 的文件名／大小／SHA-256／声明 modId 和版本、48 个内嵌 JAR 记录、本地重编修正 JAR 和已移除模组。仓库 `main` 和 `manifest.json` 的 NeoForge `21.1.248` 与模组版本都属于旧 1.0 状态。

修改模组原生配方、组件、标签或配置时，必须按 JSON 中当前精确版本查该版本源码／JAR，不得把旧版格式套到新版本。本仓库没有 JAR，若缺少某个本机配置或数据文件，就在 RESULT 中列出精确相对路径交给本地执行者提供，不要猜测。

用户最新决定已把“只解禁铁把手”改为**全部把手解禁**（铁、铜、染色及颜色转换路线均无限制），后续不得恢复把手限制。

## 工作规则

- 只在分支 `astra/static-snow-20261224` 工作；不得修改、合并或推送 `main`，不得 force-push。
- 开始前 `git fetch origin` 并确认工作树基于远端分支最新提交。结束后 push 到 `origin/astra/static-snow-20261224`，不得只在本地 commit。
- 不读取、打印或提交凭据、token、API Key、认证文件。不调用其它 AI API。
- 不提交模组 JAR、存档、完整日志、原始官服压缩包、私服数据或内部敏感复现步骤。
- 不直接修改／提交 JAR；优先使用当前 KubeJS 脚本、`kubejs/data` 覆盖、`config/` 配置和任务／手册资源。
- 保留整合包有意的配方删除和进度设计。修复配方前必须搜索 `ServerEvents.recipes` 的删除规则，避免新配方随后又被删掉。
- 需要改模组版本、添加或移除 JAR、改本地 PCL 启动参数或官服文件时，不要假装已经在本仓库完成；写出准确的本地变更说明或补丁，由本地执行者备份后实施。

## 反馈资料与台账

全部可公开材料位于 `context/feedback/`：

- `1.1.0-feedback.md`：中文反馈表、B 站、QQ，共 **130 个主题 F001–F130**，含 P0／P1 等优先级、Codex 证据状态和复查方法；
- `1.1.0-discord-astra.md`：**D01–D29**，29 个主题及历史处置线索；`discord-feedback-assets/` 是对应小型附件；
- `1.1.0-crash-index.md`：335 份官服报告合并为 **244 组**的公开索引；
- `1.1.0-triage.md`：IE 末影珍珠路径检查、官服竹叶清／L2Serial 保存异常、雪天融雪 POI、蒸笼、料理锅编码、Sable 结构拆分等初步归因；
- `1.1.0-update-checklist.md`：Codex 的总更新清单；
- `1.1.0-integration.md`：Carry On、气压和工业板材的详细试验设计与回滚说明；
- `patches/` 与 `patch-workspaces/`：上述三组试验的补丁和文本覆盖内容；
- `TFCR2-1.1.0-ModAudit.xlsx`：模组审计表，可用 Python openpyxl 读取；
- `current-mod-jar-filenames.txt`：本地当前 262 个顶层 JAR 的文件名清单。

持续台账：

- `ledger/feedback-ledger.json`：保留原有 159 个 ID，并允许后续追加新玩家反馈（当前 count 以台账文件为准），记录当前审查状态、代码状态、运行状态、关联条目、commit SHA 和下一步；
- `ledger/crash-groups-summary.json`：244 组崩溃／超时索引的分类汇总。

原始 62MB 图片版 HTML、原始崩溃 ZIP、原始日志和标注“仅供维护组”的内部备忘没有上传公开仓库。F121／F122 的公开测试说明在 `context/feedback/F121-F122-public-test-notes.md`。处理 F121 时不得把疑似利用步骤或玩家线索写入公开 GitHub。

## 状态纪律：避免把“整理过”写成“修好了”

必须分别维护三种状态：

1. **代码／配置状态**：是否已经有可审查的修改；
2. **重启日志／加载状态**：配方、标签、脚本是否不再报错；
3. **实机／隔离服状态**：是否按条目复现步骤验证通过。

- “上游有修复”且当前 JAR 版本号符合，只能写 `upstream_version_may_fix` 或 `already_changed_current_snapshot`，并保留 runtime 待测；
- 模组移除、上游版本升级可能解决旧问题，但旧存档方块、任务或附属兼容性仍需测试；
- 需要性能采样、多人联机、旧档、重登、碰撞或渲染观察的问题，不能靠静态读文件关闭；
- 设计建议不是 bug。未经明确拍板不要大改平衡，给“采纳／延期／维持现状并补文档”的建议与理由；
- 信息不足就写 `evidence_insufficient` 和所需最小证据，不要编造根因。

## 跨多轮执行和台账更新

完整执行顺序见 [`BATCHES.md`](BATCHES.md)。反馈体量很大，采用“多轮小批次、每轮真实修改、持久台账”的方式，而不是一次调用粗略扫完全部问题。

每轮 Astra 必须：

1. 读取现有 `feedback-ledger.json`，保留原有 159 个 ID 及全部追加条目，不丢 ID、不重复 ID；新增反馈按新 ID 追加，`count` 同步为 `len(items)`；若发现前一轮状态与实际文件不符，修正状态并说明；
2. 对本轮实际审查的条目更新 `current_audit_status`、`related_ids`、`code_status`、`runtime_status`、`evidence_links` 和 `resolution_or_next_step`；没审查的条目保持原状态；
3. 把相互重复的 F／D 条目标成关联，但不要因“像重复”就漏掉其中独有的复现条件；
4. 每个逻辑批次用清楚 commit message 提交。涉及当前台账 `commit_shas` 时，确保最终远端 HEAD 能找到相关改动；
5. 写本轮 `RESULT-*.md`，区分“仓库已改”“本地快照已改”“重启已验证”“实机已验证”；
6. 运行 JSON／TOML／JS 基本语法、ID 和 `git diff --check` 等可行静态验证；
7. push 并核对 `origin/astra/static-snow-20261224`。

## 当前已同步状态

- 当前 `kubejs/` 与本地实例在统一换行后内容一致；
- 当前 `config/ftbquests` 已同步本地内容（36 个内容不同文件已更新）；
- Carry On、Ecliptic、estfc 等相关配置已同步；
- `main` 和 `manifest.json` 仍是 1.0 基线，不能用它们判断当前模组版本；
- 本地实例和官服不会因为 GitHub 分支提交而自动改变。后续必须由本地执行者备份、同步并实机测试，再把测试结果回填台账。

现在按启动指令执行指定批次；未指定时执行 `BATCH-FB-01.md`。
