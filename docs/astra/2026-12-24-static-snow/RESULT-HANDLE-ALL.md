# Simulated 把手全系解禁

这是用户最新全解禁决定，覆盖 FB-01 中的铁把手单独解禁设计（[原记录](RESULT-FB-01.md#铁把手)）。铁、铜、16 色把手及其变体全部放开。合成、染色、换色和去色沿用上游提供的配方，不另加配方。

## 仓库改动

- `kubejs/server_scripts/recipes/aerospace.js`：取消按输出删除把手配方的规则，也不再按 ID 删除 `simulated:handle_undye`。
- `kubejs/server_scripts/recipes/jei_cleanup.js`：删除把手专用隐藏逻辑、计数器和日志字段。
- `docs/astra/2026-12-24-static-snow/RESULT-HANDLE-ALL.md`：记录本次决定和验证结果。

## 静态验证

两份脚本均通过 `node --check`。复查 `kubejs/`，未发现其他针对 Simulated 把手的删除、替换或隐藏规则。

Node 模拟配方事件和查看器事件，以 `config/submarine_hull.json` 中的 18 个把手 ID 为样本。与 `3a42d23` 相比，命中配方删除和查看器隐藏规则的把手数量均从 17 降至 0。`simulated:handle_undye`（输出铁把手）不再被删；冲压机 `tfc_aeronautics:stamping_press` 仍命中删除和隐藏规则。

## 本地待验证（未同步实例，未重启或实测）

1. 备份后将两份脚本同步到测试客户端和隔离服，完整重启，检查 KubeJS、配方与标签加载日志。
2. 在 JEI／EMI 核对 18 种把手和上游配方，确认冲压机仍隐藏且无配方；用生存材料实测合成、染色、换色和去色。
3. 联机重登后用把手移动小型物理结构，检查松手、拆解和两端状态同步。
