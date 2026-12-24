# 后续 API 执行说明（当前未调用 API）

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
3. 给 agent 的初始指令可以非常短：
   > 读取根目录 AGENTS.md 和 docs/astra/2026-12-24-static-snow/TASK.md，完整执行该任务。直接修改、验证、commit 并 push 到原任务分支，不要修改 main，不要调用其他 AI API。
4. agent 必须能运行仓库内命令和 `git push origin astra/static-snow-20261224`。
5. 完成后由另一个 agent（Kimi）复核远端 diff、静态验证和 RESULT.md，再决定是否合并到 main 或同步回本地实例。未经用户确认不要合并 main。

## 本次同步范围

- 只推送到独立分支 `astra/static-snow-20261224`，不修改 `main`。
- `kubejs/` 内容与本地实例当前开发层一致。同步前检查到 338 个原始字节差异，但统一换行后实质内容差异为 0，因此本次无需提交 KubeJS 内容变更。
- 只同步了本任务相关的 10 个配置，未同步个人设置、存档、日志或整个 `config/`。
- `manifest.json` 和 `global_packs/` 未更新，因为本地实例经过大量手工模组升级，当前 JAR 状态不能直接等同于旧 CurseForge manifest。
