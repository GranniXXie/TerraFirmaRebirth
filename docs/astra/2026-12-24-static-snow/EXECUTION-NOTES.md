# 历史准备文档（API 后来已获用户授权并已开始执行）

> 注意：本文件保留初始准备时的说明，其中“不要调用 API”只代表准备阶段，已被用户后续明确授权覆盖。当前模型配置与环境快照以 `TASK.md` 和 `CURRENT-ENVIRONMENT` 为准。

用户已明确要求：**在用户再次授权前不要调用 GPT API。**

## 为什么不能只发一次普通文本请求

普通 Responses API 文本回复本身不会操作 GitHub。要让 Astra 修改并推送 GitHub，必须让模型运行在带工具的 agent 环境中，至少提供：

- 本地 shell／Python／Git 工具；
- 对克隆仓库的文件读写能力；
- 网络访问能力（用于查当前版本公开源码和文档）；
- 已通过用户 Git 凭据配置好的 `git push` 权限；
- 合理的工具轮数与费用上限。

不要把 API Key 放进 prompt、git remote URL、命令行参数、提交内容或日志。使用环境变量／凭据管理器，且不要在输出中打印。

## 授权后建议的执行方式

1. 用一个全新的本地目录克隆，避免使用临时工作副本：
   ```bash
   git clone --branch astra/static-snow-20261224 https://github.com/GranniXXie/TerraFirmaRebirth.git
   ```
2. 使用 Astra 当前可用的最强推理／编程模型，推理强度设为最高。
3. 给 agent 的第一轮初始指令：
   > 读取根目录 AGENTS.md 和 docs/astra/2026-12-24-static-snow/TASK.md，按玩家反馈优先顺序执行其中默认的 BATCH-FB-01。直接修改、更新台账、静态验证、commit 并 push 到原任务分支，不要修改 main，不要调用其他 AI API。
4. 后续轮次使用同一分支和持久台账，每次明确指定一个批次，例如 FB-02、FB-03 或 ST-01。不要重新从零覆盖反馈台账。模型选 Astra 当前可用的最强推理／编程模型，推理强度最高。
5. agent 必须能运行仓库内命令和 `git push origin astra/static-snow-20261224`。
6. 每轮完成后由另一个 agent（Kimi）复核远端 diff、静态验证和 RESULT 文件；需要本地运行时验证的修改，备份后应用到测试实例，再把结果回填。未经用户确认不要合并 main。

## 本次同步范围

- 只推送到独立分支 `astra/static-snow-20261224`，不修改 `main`。
- `kubejs/` 内容与本地实例当前开发层一致。同步前检查到 338 个原始字节差异，但统一换行后实质内容差异为 0，因此本次无需提交 KubeJS 内容变更。
- 只同步了本任务相关的 10 个配置，未同步个人设置、存档、日志或整个 `config/`。
- `manifest.json` 和 `global_packs/` 未更新，因为本地实例经过大量手工模组升级，当前 JAR 状态不能直接等同于旧 CurseForge manifest。
