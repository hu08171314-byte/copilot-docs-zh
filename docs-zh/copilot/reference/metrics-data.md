# GitHub Copilot的指标数据属性

了解 GitHub 如何从 API 和报表中计算属性。

## `last_activity_at`

> [!NOTE] 此数据位于公开预览，且可能会更改。

用户最近与 Copilot 功能的交互的时间戳。

### 图面

此属性在以下位置保持一致：

* 从“访问管理”页下载的 CSV 报告（请参阅 [查看组织中GitHub Copilot 的用户活动数据](/zh/copilot/how-tos/administer-copilot/manage-for-organization/review-activity/review-user-activity-data)）
* [用于Copilot用户管理的 REST API 终结点](/zh/rest/copilot/copilot-user-management)

### 计算

以下交互计为活动：

* 在 IDE 中接收代码建议
* 在 Copilot Chat IDE 中聊天
* 生成拉取请求摘要
* 在 GitHub 上与 Copilot Chat 交互
* 在移动设备上与Copilot交互
* 使用 Copilot Chat 进行 CLI 交互

跟踪的事件来自客户端和服务器端的遥测，可确保在网络条件影响客户端遥测时，时间戳是持久的。

处理新的遥测事件和更新用户的 `last_activity_at` 日期可能最多需要 24 小时。 用户必须在其 IDE 中启用遥测，才能在 `last_activity_at` 中反映其使用情况。

### 保留期

* `last_activity_at` 数据的保留期为 90 天。 此值不能修改。
* 在 90 天后没有新活动后，用户的 `last_activity_at` 值将设置为 `nil`。

有关详细信息，请参阅the GitHub Blog上的[将`last_activity_at`用户管理 API 上Copilot值的保留期更新为 90 天](https://github.blog/changelog/2025-01-17-updating-retention-period-for-last_activity_at-values-on-the-user-management-api-public-preview-to-90-days/)。

## Copilot 活动报告

活动 Copilot 报告显示组织或企业的用户活动数据。

报告中的数据每 30 分钟会自动刷新一次。

### 字段

| 字段                                            | 说明                       |
| --------------------------------------------- | ------------------------ |
| `report_time`                                 | 报告生成时的 UTC 时间戳           |
| `login`                                       |                          |
| GitHub                                        |                          |
| Copilot用户的用户名                                 |                          |
| `last_authenticated_at`                       | 用户最新身份验证的 UTC 时间戳        |
| `last_activity_at`                            | 用户最近 Copilot 交互的 UTC 时间戳 |
| `last_surface_used`                           |                          |
| Copilot最近使用的功能：<br><ul><li>                   |                          |
| **IDE**：编辑器名称和版本（例如“VS Code 1.89.1”）</li><li> |                          |
| \*\*                                          |                          |
| GitHub.com                                    |                          |
| \*\*：功能名称（例如，“Copilot Chat”）</li><li>         |                          |
| **未指定**：当 IDE 详细信息不可用或不存在近期活动时</ul>           |                          |

### 保留期

活动和身份验证数据会保留 90 天的滚动周期，这与 `last_activity_at` 字段的设置一致。

### 包含的功能

活动报告可让您了解 IDE 中、GitHub CLI 上、GitHub Mobile 中以及 GitHub Copilot 上所有正式版（GA）GitHub功能的使用情况。

#### IDE 功能

* 内联建议
* Next edit suggestions
* Copilot Chat
* 代理模式
* Copilot Edits 在 VS Code 中

#### GitHub 功能

* Copilot Chat
* Copilot cloud agent
* Copilot 用于文档
* Copilot pull request summaries
* Copilot code review

### 限制

某些第三方 IDE 的遥测数据可能不完整，尤其是在用户运行较旧版本时。 有关版本要求和故障排除指南，请参阅 [GitHub Copilot使用情况指标](/zh/copilot/concepts/billing-and-usage/copilot-usage-metrics/copilot-metrics)。

活动报告可能排除尚未正式发布 (GA) 的 GitHub Copilot 功能的使用情况。 目前，以下功能未被完整记录下来：

* Copilot Spaces