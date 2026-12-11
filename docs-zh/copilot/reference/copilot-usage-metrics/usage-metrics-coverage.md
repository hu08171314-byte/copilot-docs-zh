# Copilot使用情况指标的覆盖范围和要求

检查 Copilot 使用情况指标包含哪些活动，以及详细报告需要哪些 IDE 版本。

Copilot 使用情况指标结合了客户端和服务器端遥测。 覆盖范围因界面和报告而异。

## 包含的活动

使用情况指标包括 IDE、Copilot CLI和agent apps活动。

按细分 agent app 的指标可在使用情况指标 API 和 NDJSON 导出中使用，但在使用情况指标仪表板中不可用。 来自 agent apps 的活动已通过服务器端遥测数据包含在每日、每周和每月活跃用户总数中。 这些细分不会更改活动用户总数。

详细的 IDE 细分取决于客户端遥测。 服务器端遥测可以识别客户端遥测遗漏的活跃用户，但无法提供所有相同的细分。 有关缺失数据故障排除以及这些源如何影响总计的说明，请参阅 [跨仪表板、API 和报表协调 Copilot 使用情况指标](/zh/copilot/reference/copilot-usage-metrics/reconciling-usage-metrics)。

## IDE 和客户端覆盖范围

基于 IDE 的指标描述受支持编辑器中的活动，而不是在 GitHub.com 上的 Copilot Chat 或 GitHub Mobile 活动。

但是，使用情况指标 API 和导出还在 `totals_by_client` 中提供服务器端客户端指标。 这些指标通过 Copilot API 统计成功的模型请求。 已知客户端值包括 `github_web` 和 `github_mobile`，因此这些界面不会从所有使用情况指标报表中排除。 客户端请求计数不等同于 IDE 活动或提示计数。 请参阅“[Copilot使用情况指标 API 和导出字段](/zh/copilot/reference/copilot-usage-metrics/metrics-api-fields#client-metrics-fields)”。

## 许可证和席位数据

使用情况指标报表中不包括许可证和席位管理数据。 若要查看或管理许可证分配，请使用 Copilot 用户管理 API，这是许可证和席位信息的真相来源。 请参阅“[用于Copilot用户管理的 REST API 终结点](/zh/rest/copilot/copilot-user-management)”。

## 支持的 IDE

对于基于 IDE 的详细使用情况指标，最终用户必须启用 IDE 遥测，并使用以下最低 IDE 和 Copilot Chat 扩展版本。

旧版本可能不会发送使用指标依赖的所有事件，也可能将活动归因于错误的 IDE。 使 IDE 和 Copilot 扩展保持最新状态，并尽可能使用设备管理工具强制实施这些最低版本。

| IDE                  | 最低 IDE 版本 | 最低 Copilot Chat 扩展版本 |
| :------------------- | :-------- | :------------------- |
| Eclipse              | 4.31      | 0.9.3.202507240902   |
| JetBrains / IntelliJ | 2024.2.6  | 1.5.52-241           |
| Visual Studio        | 17.14.13  | 18.0.471.29466       |
| VS Code              | 1.107.1   | 0.35.3               |
| Xcode                | 14.3.1    | 0.40.0               |

在每用户报表中，每个 `totals_by_ide` 条目包括 `last_known_ide_version` 和 `last_known_plugin_version`。 使用这些字段标识需要更新的开发人员。

### 基于 SDK 的代理活动的版本要求

某些 IDE 通过 Copilot SDK 运行 Copilot 代理会话。 这些 IDE 的某些版本在发送代理活动时不会表明自身身份，因此这些活动被排除在使用情况指标之外。 这会导致代理交互和代理代码行被少计。 若要包含此活动，最终用户必须使用以下版本之一或更高版本：

| IDE                      | 基于 SDK 的代理程序活动的最低版本 | 受影响版本                       |
| :----------------------- | :------------------ | :-------------------------- |
| VS Code                  | 1.139.0             | 使用代理窗口时，1.134 到 1.138       |
| Copilot JetBrains IDE 插件 | 1.20.0              | 1.15.0 到 1.19.x             |
| Visual Studio            | 18.12               | 18.12 之前的 Insiders（预览版）构建版本 |

如果要规划 IDE 更新，请将开发人员直接移动到这些版本或更高版本。 正式版版本 Visual Studio 不受影响。

对于 JetBrains IDE，请避免 Copilot 插件版本 1.15.0 到 1.19.x。

Eclipse 和 Xcode 不会通过 Copilot SDK 运行代理会话，因此它们不会受到影响。

无法回填缺失的数据，因为受影响版本中的活动无法标识它来自哪个 IDE。

其中一些活动被计为 Copilot CLI 活动，这可能会增加 Copilot CLI 指标。 随着开发人员更新受影响的 IDE，这种情况会逐渐得到解决，但早期的 Copilot CLI 指标无法更正。
Copilot CLI 用户不需要更新。

此问题仅影响活动在使用情况指标中的归因方式。 计费不受影响。