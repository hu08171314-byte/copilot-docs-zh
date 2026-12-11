# Copilot使用情况指标 API 和导出字段

查找 Copilot 使用情况指标 API 和 NDJSON 导出的报表类型和字段定义，包括数据类型和可为空性。

此参考定义了 Copilot 使用情况指标 API 报表和 NDJSON 导出中的字段。 有关仪表板指标定义，请参阅 [Copilot仪表板指标](/zh/copilot/reference/copilot-usage-metrics/copilot-usage-metrics)。

报表涵盖企业或组织。 可用字段取决于报表类型。

## 报表类型

以下报表类型包含不同的字段：

* **每用户报告**（`*-users-1-day` 和 `*-users-28-day`）包含每个用户的一条记录，包括 `user_id`、`user_login`、`ai_credits_used`、`used_*` 指示器、`ai_adoption_phase`，以及每用户 `pull_requests` 对象。 它们不包含活动用户计数或 `totals_by_ai_adoption_phase`。
* **聚合报表**（`enterprise-1-day`和`organization-1-day`）包含每个企业或组织的一个聚合记录，包括活动用户计数和`pull_requests``totals_by_ai_adoption_phase`。 它们不包含`user_id`或`user_login``used_*`指示器。
* **28 天聚合报告**（`enterprise-28-day` 和 `organization-28-day`）将每日聚合记录组成的数组封装在 `day_totals` 字段中，并将报告时间范围以及可选的 `copilot_feature_engagement` 对象置于顶层。 该对象未包含在按用户划分的报表中。
* **用户团队报表** （`*-user-teams-1-day`） 将用户映射到他们所属的团队。 将此报表与每用户使用情况指标联接，以构造团队级指标。
* **存储库级别报告**（`*-repos-1-day`）对当天有拉取请求活动的每个存储库包含一条记录，包括由 Copilot cloud agent 创建和由 Copilot code review 审核的拉取请求。

组织范围报告也包括`organization_id`以及`enterprise_id`。 有关 API 返回的数据的示例架构，请参阅 [Copilot使用情况指标的示例架构](/zh/copilot/reference/copilot-usage-metrics/example-schema)。

**类型**列使用 JSON 架构类型：`string`、、`integer``number`、`boolean`、和`array``object`。
**Nullable** 列指示字段值是否可以为 `null`，或者在原本应包含该字段的记录中是否可以缺失。 活动细分数组始终存在，但可以为空（`[]`）。 可选数组被标记为可空，并且可以缺失。

## 报表标识字段

这些字段标识每个记录的范围和日期。 具体有哪些集合取决于报表的形状。

| 领域                | 类型       | 可为 Null | Description                                                                  |
| :---------------- | :------- | :------ | :--------------------------------------------------------------------------- |
| `day`             | `string` | 否       | 此记录的日历日以 `YYYY-MM-DD` 格式表示。 在 28 天报表中，`day` 显示在每个 `day_totals` 条目内，而不是在顶层显示。 |
| `enterprise_id`   | `string` | 否       | 企业的唯一 ID。 包含在企业和组织范围报表中。                                                     |
| `organization_id` | `string` | 是的      | 组织的唯一 ID。 仅包含在组织范围报表中;从企业范围报表中省略。                                            |

## 每位用户的报表字段

每用户报告为每个用户每天包含一条记录。 每用户 28 天的报表包含窗口中每天的记录，每个记录还包括 `report_start_day` 和 `report_end_day` 标记报告窗口。

| 领域                                                                                                                                | 类型        | 可为 Null | Description                                                                                                                                                                                                                                                                                                                                                           |
| :-------------------------------------------------------------------------------------------------------------------------------- | :-------- | :------ | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `user_id`                                                                                                                         | `integer` | 否       | 用户的唯一标识符。                                                                                                                                                                                                                                                                                                                                                             |
| `user_login`                                                                                                                      | `string`  | 否       |                                                                                                                                                                                                                                                                                                                                                                       |
| GitHub 用户的用户名。                                                                                                                    |           |         |                                                                                                                                                                                                                                                                                                                                                                       |
| `ai_credits_used`                                                                                                                 | `number`  | 否       | 报告期间用户消耗的 AI 信用额度总数。 此字段仅包含在每用户报表中，并且不会按功能、模型或图面细分。 此指标用于消耗分析，而不是开票总计。                                                                                                                                                                                                                                                                                                |
| `user_initiated_interaction_count`                                                                                                | `integer` | 否       | 发送到 Copilot的显式提示数。<br><br>仅对主动发送到模型的消息或提示进行计数。                                                                                                                                                                                                                                                                                                                        |
| **不包括**打开聊天面板、切换模式（比如提问、编辑、规划或代理），或使用键盘快捷方式打开内联界面或进行配置更改。                                                                         |           |         |                                                                                                                                                                                                                                                                                                                                                                       |
| `code_generation_activity_count`                                                                                                  | `integer` | 否       | 生成的不同 Copilot 输出事件数。 <br><br>                                                                                                                                                                                                                                                                                                                                         |
| **包括：** 所有生成的内容，包括注释和文档字符串。 <br>                                                                                                  |           |         |                                                                                                                                                                                                                                                                                                                                                                       |
| **多个块：** 单个用户提示中的每个不同代码块都计为单独的生成。 <br>                                                                                            |           |         |                                                                                                                                                                                                                                                                                                                                                                       |
| **注意：** 此指标不直接可比 `user_initiated_interaction_count`，因为一个提示可以生成多代。                                                                 |           |         |                                                                                                                                                                                                                                                                                                                                                                       |
| `code_acceptance_activity_count`                                                                                                  | `integer` | 否       | 用户接受的建议或代码块数。 <br><br>                                                                                                                                                                                                                                                                                                                                                |
| **计数：** 所有内置接受操作，例如“应用于文件”、“光标处插入”、“插入到终端”以及“**复制**”按钮的使用。 <br>                                                                   |           |         |                                                                                                                                                                                                                                                                                                                                                                       |
| **不计数：** 操作系统的手动剪贴板操作（例如 <kbd>Ctrl</kbd>+<kbd>C</kbd>）。 <br>                                                                      |           |         |                                                                                                                                                                                                                                                                                                                                                                       |
| **粒度：** 无论初始提示生成多少个代码块，每个接受操作都会使计数递增一次。                                                                                           |           |         |                                                                                                                                                                                                                                                                                                                                                                       |
| `loc_suggested_to_add_sum`                                                                                                        | `integer` | 否       | 建议添加的代码行数 Copilot（补全、内联聊天、聊天面板等；**不包括**代理编辑）。                                                                                                                                                                                                                                                                                                                         |
| `loc_suggested_to_delete_sum`                                                                                                     | `integer` | 否       | 建议删除的代码行 Copilot（未来计划支持）。                                                                                                                                                                                                                                                                                                                                             |
| `loc_added_sum`                                                                                                                   | `integer` | 否       | 实际添加到编辑器中的代码行数（已接受的补全、已应用的代码块、Agent 模式和编辑模式）。                                                                                                                                                                                                                                                                                                                         |
| `loc_deleted_sum`                                                                                                                 | `integer` | 否       | 从编辑器中删除的代码行（当前来自代理修改）。                                                                                                                                                                                                                                                                                                                                                |
| `pull_requests`                                                                                                                   | `object`  | 是的      | 归因于用户的每日拉取请求活动。 包含聚合 `pull_requests` 字段的子集。 当 `client_telemetry_present` 为 `false` 时，为 Null 或省略。 请参阅 [“按用户划分的拉取请求字段”](#per-user-pull-request-fields)。                                                                                                                                                                                                                 |
| `used_agent`                                                                                                                      | `boolean` | 否       | 用户当天是否在 IDE 中使用代理模式。 不包括在Copilot code review中的活动，这些活动被分开捕获在`used_copilot_code_review_active`和`used_copilot_code_review_passive`。                                                                                                                                                                                                                                      |
| `used_chat`                                                                                                                       | `boolean` | 否       | 用户当天是否使用 IDE 聊天。                                                                                                                                                                                                                                                                                                                                                      |
| `used_cli`                                                                                                                        | `boolean` | 否       | 用户当天是否使用了 Copilot CLI 。                                                                                                                                                                                                                                                                                                                                               |
| `used_copilot_app`                                                                                                                | `boolean` | 否       | 用户当天是否使用了 Copilot app。                                                                                                                                                                                                                                                                                                                                                |
| `used_local_byok`                                                                                                                 | `boolean` | 是的      | 用户是否在当天发出了至少一个自带密钥（BYOK）请求Copilot CLICopilot app。                                                                                                                                                                                                                                                                                                                     |
| `false` 在未观察到 BYOK 请求时。 当信号不可用时为 Null。 这是一个每日值，包括在 28 天报表中的每一天。 请参阅 [BYOK 指标字段](#byok-metrics-fields)。                            |           |         |                                                                                                                                                                                                                                                                                                                                                                       |
| `used_copilot_coding_agent`                                                                                                       | `boolean` | 否       | 用户当天是否使用了Copilot cloud agent（以前Copilot编码代理）。                                                                                                                                                                                                                                                                                                                          |
| `used_copilot_cloud_agent`                                                                                                        | `boolean` | 否       | 用户当天是否使用了 Copilot cloud agent 。 其值与 `used_copilot_coding_agent` 相同；为保持向后兼容性，保留了这两个名称。                                                                                                                                                                                                                                                                                 |
| `used_copilot_code_review_active`                                                                                                 | `boolean` | 是的      | 用户当天是否主动与 Copilot code review 进行过交互。 如果用户手动请求 Copilot 评审或应用 Copilot 了评审建议，则被视为处于活动状态。 如果该用户当天没有 Copilot code review 信号，则为 Null。                                                                                                                                                                                                                                       |
| `used_copilot_code_review_passive`                                                                                                | `boolean` | 是的      | 用户当天是否在未主动参与评审的情况下，被自动分配Copilot去审查其拉取请求。 如果该用户当天没有 Copilot code review 信号，则为 Null。                                                                                                                                                                                                                                                                                    |
| `used_vscode_agent`                                                                                                               | `boolean` | 是的      | 用户在报告期间是否使用了专用 VS Code 代理窗口。 当用户没有可用的专用代理窗口数据时省略。                                                                                                                                                                                                                                                                                                                     |
| `client_telemetry_present`                                                                                                        | `boolean` | 是的      | 当天是否收到符合条件的客户端使用情况遥测数据。                                                                                                                                                                                                                                                                                                                                               |
| `false` 表示 Copilot 在服务器端记录了用户的活动，但未收到符合条件的客户端遥测数据。 如果计算未知或未计算，则为 Null 或省略，包括仅对具有 Copilot cloud agent 或 Copilot code review 活动的用户。 |           |         |                                                                                                                                                                                                                                                                                                                                                                       |
| `true` 不保证完整的遥测数据，`false` 也不能说明为什么缺少遥测数据。 在 28 天的报告中，描述记录的`day`。                                                                  |           |         |                                                                                                                                                                                                                                                                                                                                                                       |
| `usage_metrics_requirements`                                                                                                      | `object`  | 是的      | 将每个可识别 IDE 和 Copilot 扩展的最后已知版本与受支持的最低版本进行比较。 每个组件都恰好出现在 `met`、`unmet` 或 `unknown` 其中之一。 如果无法识别任何组件，或者记录早于该字段设立之前，则为 Null 或省略。 此字段独立于 `client_telemetry_present`，因此用户可以满足每个最小值，并且仍然具有 `client_telemetry_present: false`。 在 28 天的报告中，描述记录的`day`。 有关最低版本，请参阅 [Copilot使用情况指标的覆盖范围和要求](/zh/copilot/reference/copilot-usage-metrics/usage-metrics-coverage#supported-ides)。 |
| `usage_metrics_requirements.met`                                                                                                  | `array`   | 否       | 排序的 IDE 和扩展标识符，例如 `vscode` ，或者 `vscode/copilot-chat`，其上次已知版本满足最低要求。 当 `usage_metrics_requirements` 存在时，该项存在，但可能为空。                                                                                                                                                                                                                                                    |
| `usage_metrics_requirements.unmet`                                                                                                | `array`   | 否       | 排序的 IDE 和扩展标识符，其上次已知版本低于最低版本。 当 `usage_metrics_requirements` 存在时，该项存在，但可能为空。                                                                                                                                                                                                                                                                                          |
| `usage_metrics_requirements.unknown`                                                                                              | `array`   | 否       | 排序的 IDE 和扩展标识符，其版本缺失或无法识别。 当 `usage_metrics_requirements` 存在时，该项存在，但可能为空。                                                                                                                                                                                                                                                                                             |
| `ai_adoption_phase`                                                                                                               | `object`  | 否       | 用户当日的 AI 采用阶段。 始终存在;默认为“无队列”阶段。 请参阅 [AI 采用阶段字段](#ai-adoption-phase-fields)。                                                                                                                                                                                                                                                                                           |
| `distinct_skill_use_count`                                                                                                        | `integer` | 是的      | 用户记录活动的不同技能标识符数。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                                                                                                                                                                                                                                         |
| `distinct_custom_agent_use_count`                                                                                                 | `integer` | 是的      | 为该用户记录到活动的不同自定义代理标识符数量。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                                                                                                                                                                                                                                  |
| `distinct_mcp_use_count`                                                                                                          | `integer` | 是的      | 针对该用户记录了连接活动的不同模型上下文协议（MCP）服务器标识符数量。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                                                                                                                                                                                                                     |
| `distinct_slash_cmd_use_count`                                                                                                    | `integer` | 是的      | 用户记录活动的不同斜杠命令标识符数。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                                                                                                                                                                                                                                       |
| `distinct_plugin_use_count`                                                                                                       | `integer` | 是的      | 用户记录活动的不同插件标识符数。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                                                                                                                                                                                                                                         |
| `totals_by_skill`                                                                                                                 | `array`   | 是的      | 在受支持的客户端中，按记录的交互次数统计的排名靠前的技能。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                                                                                                                                                                                                                            |
| `totals_by_custom_agent`                                                                                                          | `array`   | 是的      | 按记录的交互次数统计，在所有受支持的客户端中排名靠前的自定义代理。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                                                                                                                                                                                                                        |
| `totals_by_mcp`                                                                                                                   | `array`   | 是的      | 在受支持客户端中记录的连接和重新连接尝试次数最多的 MCP 服务器。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                                                                                                                                                                                                                       |
| `totals_by_slash_cmd`                                                                                                             | `array`   | 是的      | 在受支持的客户端中，按记录的交互次数排名靠前的斜杠命令 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                                                                                                                                                                                                                              |
| `totals_by_plugin`                                                                                                                | `array`   | 是的      | 按受支持客户端中记录的交互次数排名靠前的插件。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                                                                                                                                                                                                                                  |
| `totals_by_cli`                                                                                                                   | `object`  | 是的      | 用户的 CLI 专用指标。 当用户当天未使用 Copilot CLI 时，则省略。 查看 [Copilot CLI 指标字段](#copilot-cli-metrics-fields)。                                                                                                                                                                                                                                                                         |
| `totals_by_copilot_app`                                                                                                           | `object`  | 是的      | 面向用户的 Copilot app 指标。 用户当天未使用 Copilot app 时省略。 请参阅 [Copilot app 的指标字段](#copilot-app-metrics-fields)。                                                                                                                                                                                                                                                                  |
| `totals_by_local_byok`                                                                                                            | `array`   | 是的      | 用户的 BYOK 用法，每个 BYOK 类型和界面都有一个条目，该条目具有当天的活动。 此用法是 `totals_by_cli` 和 `totals_by_copilot_app` 的子集。 当用户当天没有 BYOK 请求时省略或 null。 请参阅 [BYOK 指标字段](#byok-metrics-fields)。                                                                                                                                                                                                      |
| `totals_by_3rd_party_agent`                                                                                                       | `array`   | 是的      | 已识别的 agent apps 的各代理使用指标。 在报告期间用户没有识别 agent app 的活动时省略。 查看 [Agent apps 指标字段](#agent-apps-metrics-fields)。                                                                                                                                                                                                                                                             |
| `totals_by_client`                                                                                                                | `array`   | 否       | 按客户端细分的用户成功模型请求和令牌使用情况，在服务器端统计。 数组始终存在，当没有可报告的使用情况时，该数组为空。 请参阅 [客户端指标字段](#client-metrics-fields)。                                                                                                                                                                                                                                                                     |
| `totals_by_vscode_agent`                                                                                                          | `object`  | 是的      | 为用户提供专用的 VS Code 代理窗口指标。 当两个必需计数都不可用时省略。 请参阅 [VS Code “代理”窗口指标字段](#vs-code-agents-window-metrics-fields)。                                                                                                                                                                                                                                                             |
| `totals_by_ide`                                                                                                                   | `array`   | 否       | 按 IDE 划分的用户活动明细。 请参阅 [活动细分对象](#activity-breakdown-objects)。                                                                                                                                                                                                                                                                                                           |
| `totals_by_feature`                                                                                                               | `array`   | 否       | 用户活动的按功能细分。 请参阅 [活动细分对象](#activity-breakdown-objects)。                                                                                                                                                                                                                                                                                                                |
| `totals_by_language_feature`                                                                                                      | `array`   | 否       | 结合语言和功能维度的细分方法。 请参阅 [活动细分对象](#activity-breakdown-objects)。                                                                                                                                                                                                                                                                                                            |
| `totals_by_language_model`                                                                                                        | `array`   | 否       | 按语言和模型维度组合划分的聊天活动细分情况。 请参阅 [活动细分对象](#activity-breakdown-objects)。                                                                                                                                                                                                                                                                                                     |
| `totals_by_model_feature`                                                                                                         | `array`   | 否       | 对聊天活动的模型和功能维度进行细分。 请参阅 [活动细分对象](#activity-breakdown-objects)。                                                                                                                                                                                                                                                                                                         |

## 聚合的企业和组织报表字段

聚合报表包含每个企业或组织的一条记录，汇总当天的所有用户。 活动用户计数包括通过客户端和服务器端遥测标识的用户。 仅通过服务器端遥测发现的用户会计入活跃用户总数中，但可能不会出现在维度细分数组（`totals_by_ide`、`totals_by_feature`等）中。 下表列出了活动用户计数，然后列出活动总数和细分。

活跃用户数量：

| 领域                                                                               | 类型        | 可为 Null | Description                                                                                                                                                                     |
| :------------------------------------------------------------------------------- | :-------- | :------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `daily_active_users`                                                             | `integer` | 否       | 在给定日期使用 Copilot 的唯一用户数。                                                                                                                                                         |
| `missing_client_telemetry_user_count`                                            | `integer` | 是的      | 在给定日期其`client_telemetry_present`为`false`的唯一用户数。 不计算具有 null 值的用户。 企业计数是独立计算的，而不是从组织求和的。 这是每日计数，因此不要在几天内对其进行求和。                                                                   |
| `0` 是度量的零。 当不可用时为 Null 或省略，例如，在此字段存在之前的几天。 在 28 天的报告中，此字段显示在每个 `day_totals` 条目中。 |           |         |                                                                                                                                                                                 |
| `below_usage_metrics_minimum_user_count`                                         | `integer` | 是的      | 给定日期在 `usage_metrics_requirements.unmet` 中至少有一个条目的唯一用户数。 仅有 `unknown` 条目或没有评估的用户不计入计数。 可以与 `missing_client_telemetry_user_count`.. 企业计数是独立计算的，而不是从组织求和的。 这是每日计数，因此不要在几天内对其进行求和。 |
| `0` 是度量的零。 当不可用时为 Null 或省略，例如，在此字段存在之前的几天。 在 28 天的报告中，此字段显示在每个 `day_totals` 条目中。 |           |         |                                                                                                                                                                                 |
| `weekly_active_users`                                                            | `integer` | 否       | 在过去七天窗口期内使用 Copilot 的独立用户数。                                                                                                                                                     |
| `weekly_active_vscode_agent_users`                                               | `integer` | 是的      | 从星期日至报表日（含当日）期间使用专用 VS Code Agents 窗口的唯一用户数。 此按日历截至当前日期的计数并非过去七天的滚动窗口。                                                                                                          |
| `monthly_active_users`                                                           | `integer` | 否       | 在过去 28 天窗口期内使用 Copilot 的唯一用户数。                                                                                                                                                  |
| `monthly_active_vscode_agent_users`                                              | `integer` | 是的      | 从日历月的第一天到报表日（包括报表日）使用专用 VS Code 代理窗口的唯一用户数。 此计数是按日历累计的，不是过去 28 天的滚动窗口。                                                                                                          |
| `monthly_active_chat_users`                                                      | `integer` | 否       | 过去 28 天内使用聊天功能的唯一用户数。                                                                                                                                                           |
| `monthly_active_agent_users`                                                     | `integer` | 否       | 过去 28 天窗口期内使用代理模式的独立用户数。                                                                                                                                                        |
| `daily_active_copilot_cloud_agent_users`                                         | `integer` | 否       | 在给定日期使用 Copilot cloud agent 的唯一用户数。                                                                                                                                             |
| `weekly_active_copilot_cloud_agent_users`                                        | `integer` | 否       | 在过去七天窗口期内使用 Copilot cloud agent 的独立用户数。                                                                                                                                         |
| `monthly_active_copilot_cloud_agent_users`                                       | `integer` | 否       | 在过去 28 天窗口期内使用 Copilot cloud agent 的唯一用户数。                                                                                                                                      |
| `daily_active_copilot_code_review_users`                                         | `integer` | 否       | 在给定日期主动使用 Copilot code review 的唯一用户数。 主动使用意味着手动请求评审或应用建议。 当用户在同一时间段内同时具有主动和被动信号时，它们仅算作主动信号。                                                                                     |
| `weekly_active_copilot_code_review_users`                                        | `integer` | 否       | 在连续七天时段期间主动使用Copilot code review的唯一用户数量。 当用户在同一时间段内同时具有主动和被动信号时，它们仅算作主动信号。                                                                                                      |
| `monthly_active_copilot_code_review_users`                                       | `integer` | 否       | 在过去 28 天的时间段内活跃使用 Copilot code review 的唯一用户数。 当用户在同一时间段内同时具有主动和被动信号时，它们仅算作主动信号。                                                                                                 |
| `daily_passive_copilot_code_review_users`                                        | `integer` | 否       | 在给定的某一天，Copilot code review 自动分配审阅其拉取请求的唯一用户数，而没有进行主动参与。                                                                                                                        |
| `weekly_passive_copilot_code_review_users`                                       | `integer` | 否       | 在 Copilot code review 为期七天的尾随时段内自动分配查看其拉取请求的唯一用户数，且没有活动参与度。                                                                                                                     |
| `monthly_passive_copilot_code_review_users`                                      | `integer` | 否       | 在后续的28天窗口期内，Copilot code review 被自动指派查看其拉取请求但未进行活跃参与的唯一用户数。                                                                                                                     |
| `daily_active_cli_users`                                                         | `integer` | 是的      | 在给定日期使用 Copilot CLI 的唯一用户数。 此计数 **独立于** IDE 活动用户计数， **并且不包括** 在基于 IDE 的活动用户定义中。 当天未使用 CLI 的企业或组织省略。                                                                             |
| `daily_active_copilot_app_users`                                                 | `integer` | 是的      | 在给定日期使用 Copilot app 的唯一用户数。 当企业或组织当天在 Copilot app 中没有活动时为 Null。                                                                                                                 |
| `daily_active_local_byok_users`                                                  | `integer` | 是的      | 在 Copilot CLI 给定日期或 Copilot app 给定日期发出 BYOK 请求的唯一用户数。 请参阅 [BYOK 指标字段](#byok-metrics-fields)。                                                                                    |
| `weekly_active_local_byok_users`                                                 | `integer` | 是的      | 从星期日到报表日（含）发出 BYOK 请求的唯一用户数。 此日历到日期计数不是每日计数的总和。                                                                                                                                 |
| `monthly_active_local_byok_users`                                                | `integer` | 是的      | 从日历月的第一天到报表日（包括报表日）发出 BYOK 请求的唯一用户数。 此日历到日期计数不是每日计数的总和。                                                                                                                         |
| `daily_active_vscode_agent_users`                                                | `integer` | 是的      | 在给定日期使用专用 VS Code 代理窗口的唯一用户数。 当企业或组织没有可用的专用代理窗口数据时省略。                                                                                                                           |

活动总计和细分：

| 领域                                                                                                            | 类型        | 可为 Null | Description                                                                                                                                                         |
| :------------------------------------------------------------------------------------------------------------ | :-------- | :------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `user_initiated_interaction_count`                                                                            | `integer` | 否       | 当天所有用户发送给 Copilot 的显式提示总数。                                                                                                                                          |
| `code_generation_activity_count`                                                                              | `integer` | 否       | 一天中所有用户生成的非重复 Copilot 输出事件总数。                                                                                                                                       |
| `code_acceptance_activity_count`                                                                              | `integer` | 否       | 一天中所有用户接受的建议或代码块总数。                                                                                                                                                 |
| `loc_suggested_to_add_sum`                                                                                    | `integer` | 否       | 当天建议添加的汇总代码行数。 定义与按用户划分的字段相同。                                                                                                                                       |
| `loc_suggested_to_delete_sum`                                                                                 | `integer` | 否       | 当日建议删除的代码行总数。 定义与按用户划分的字段相同。                                                                                                                                        |
| `loc_added_sum`                                                                                               | `integer` | 否       | 当天新增代码行总数 定义与按用户划分的字段相同。                                                                                                                                            |
| `loc_deleted_sum`                                                                                             | `integer` | 否       | 当天累计删除的代码行数 定义与按用户划分的字段相同。                                                                                                                                          |
| `distinct_skill_use_count`                                                                                    | `integer` | 是的      | 整个企业或组织内已有活动记录的不同技能标识符数量。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                              |
| `distinct_custom_agent_use_count`                                                                             | `integer` | 是的      | 跨企业或组织记录活动的不同自定义代理标识符的数量。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                              |
| `distinct_mcp_use_count`                                                                                      | `integer` | 是的      | 在整个企业或组织范围内，有已记录连接活动的不同 MCP 服务器标识符数量。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                  |
| `distinct_slash_cmd_use_count`                                                                                | `integer` | 是的      | 整个企业或组织范围内有已记录活动的不同斜杠命令标识符数量。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                          |
| `distinct_plugin_use_count`                                                                                   | `integer` | 是的      | 在整个企业或组织范围内有活动记录的不同插件标识符数量。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                            |
| `totals_by_skill`                                                                                             | `array`   | 是的      | 按记录的交互次数统计的企业或组织中受支持客户端的顶级技能。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                          |
| `totals_by_custom_agent`                                                                                      | `array`   | 是的      | 企业或组织中受支持的客户端里按记录交互次数排名靠前的自定义代理 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                        |
| `totals_by_mcp`                                                                                               | `array`   | 是的      | 在企业或组织内受支持客户端中记录的连接和重新连接尝试次数最多的 MCP 服务器 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                |
| `totals_by_slash_cmd`                                                                                         | `array`   | 是的      | 企业或组织中受支持的客户端里按记录的交互次数排名靠前的斜杠命令。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                       |
| `totals_by_plugin`                                                                                            | `array`   | 是的      | 按已记录的交互次数在企业或组织内受支持客户端中排名靠前的插件。 请参阅 [自定义字段](#customization-fields-api-only)。                                                                                        |
| `totals_by_ide`                                                                                               | `array`   | 否       | 按 IDE 汇总的活动明细。 请参阅 [活动细分对象](#activity-breakdown-objects)。                                                                                                           |
| `totals_by_feature`                                                                                           | `array`   | 否       | 按功能汇总的活动明细。 请参阅 [活动细分对象](#activity-breakdown-objects)。                                                                                                              |
| `totals_by_language_feature`                                                                                  | `array`   | 否       | 按语言和功能划分的汇总活动明细。 请参阅 [活动细分对象](#activity-breakdown-objects)。                                                                                                         |
| `totals_by_language_model`                                                                                    | `array`   | 否       | 按语言和模型汇总的活动细分统计。 请参阅 [活动细分对象](#activity-breakdown-objects)。                                                                                                         |
| `totals_by_model_feature`                                                                                     | `array`   | 否       | 聚合的模型和特征活动细分。 请参阅 [活动细分对象](#activity-breakdown-objects)。                                                                                                            |
| `totals_by_cli`                                                                                               | `object`  | 是的      | 当天汇总的 Copilot CLI 指标。 当天没有 CLI 使用时则省略。 与按用户划分的表单不同，它不包含 `last_known_cli_version`。 查看 [Copilot CLI 指标字段](#copilot-cli-metrics-fields)。                               |
| `totals_by_copilot_app`                                                                                       | `object`  | 是的      |                                                                                                                                                                     |
| Copilot app的每日聚合指标。 当企业或组织当天在 Copilot app 中没有活动时为 Null。 请参阅 [Copilot app 的指标字段](#copilot-app-metrics-fields)。 |           |         |                                                                                                                                                                     |
| `totals_by_local_byok`                                                                                        | `array`   | 是的      | 当天的聚合 BYOK 使用情况，每个 BYOK 类型和具有活动的界面都有一个条目。 此用法是 `totals_by_cli` 和 `totals_by_copilot_app` 的子集。 当企业或组织当天没有 BYOK 请求时，省略或为 null。 请参阅 [BYOK 指标字段](#byok-metrics-fields)。 |
| `totals_by_3rd_party_agent`                                                                                   | `array`   | 是的      | 针对已识别的 agent apps 的按代理聚合使用指标。 当企业或组织当天没有已识别的 agent app 活动时，则省略。 查看 [Agent apps 指标字段](#agent-apps-metrics-fields)。                                                   |
| `totals_by_client`                                                                                            | `array`   | 否       | 按客户端细分的当天成功模型请求和令牌使用情况聚合数据，在服务器端统计。 数组始终存在，当没有可报告的使用情况时，该数组为空。 在 28 天的报告中，此字段显示在每个 `day_totals` 条目中。 请参阅 [客户端指标字段](#client-metrics-fields)。                         |
| `totals_by_vscode_agent`                                                                                      | `object`  | 是的      | 当日汇总的专用 VS Code Agents 窗口指标。 当两个必需计数都不可用时省略。 请参阅 [VS Code “代理”窗口指标字段](#vs-code-agents-window-metrics-fields)。                                                       |
| `totals_by_ai_adoption_phase`                                                                                 | `array`   | 是的      | 按阶段汇总的用户数及其平均活跃度 在没有可用的采用阶段数据时省略。 请参阅 [AI 采用阶段字段](#ai-adoption-phase-fields)。                                                                                       |
| `pull_requests`                                                                                               | `object`  | 否       | 企业或组织的每日拉取请求情况。 请参阅[拉取请求活动字段](#pull-request-activity-fields)。                                                                                                       |

## 28天报表字段

28 天聚合报表（`enterprise-28-day` 和 `organization-28-day`）是封装结构：它们在顶层包含报告时间窗口，以及按日聚合记录的数组。

| 领域                           | 类型       | 可为 Null | Description                                                                                                                     |
| :--------------------------- | :------- | :------ | :------------------------------------------------------------------------------------------------------------------------------ |
| `report_start_day`           | `string` | 否       | 28 天报告窗口的第一个日历日，采用 `YYYY-MM-DD` 格式。                                                                                             |
| `report_end_day`             | `string` | 否       | 28 天报告窗口的最后一个日历日，采用 `YYYY-MM-DD` 格式。                                                                                            |
| `created_at`                 | `string` | 否       | 生成报表时的时间戳（ISO 8601）。                                                                                                            |
| `copilot_feature_engagement` | `object` | 是的      | 28 天窗口内的滚动功能参与度。 仅包含在企业和组织聚合报表中。 当可选计算不可用，或报告生成时间早于此字段时，该值为 Null 或缺失。 请参阅 [Copilot 功能互动字段](#copilot-feature-engagement-fields)。 |
| `day_totals`                 | `array`  | 否       | 按日聚合记录的数组。 每个条目都具有与聚合的 1 天报表相同的字段。 请参阅 [聚合企业和组织报表字段](#aggregated-enterprise-and-organization-report-fields)。                    |

### Copilot 功能使用情况字段

可选 `copilot_feature_engagement` 对象汇总了报表的滚动活动用户群体和对九项功能的参与度。 对于其 `report_end_day` 与 `day` 匹配的 `day_totals` 条目，`copilot_feature_engagement.active_user_count` 等于互斥的 `totals_by_ai_adoption_phase[].users_in_phase_28d` 值之和。

单个功能的计数重叠，因为用户可以参与多个功能。 不要将 `engaged_user_count` 值一起添加。 功能集将主动和被动 Copilot code review 作为不同的特性分别报告。

该数组还包括Copilot Chat（VS Code）和`vscode_agent`“代理”窗口（`chat`）。 这两项功能仅在参与度统计中体现，不用于对采用阶段进行分类。
`chat` 涵盖由使用指标捕获的 Copilot Chat 使用，包括代理模式。 在 `agent_edit` 项下统计的用户，也会计入 `chat` 项下。 对于在添加这些功能之前的时间窗口，报表只能包含原始的七个条目。

| 领域                                                                  | 类型        | 可为 Null | Description                                                                                                                                                                                                            |
| :------------------------------------------------------------------ | :-------- | :------ | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `copilot_feature_engagement.active_user_count`                      | `integer` | 否       | 含首尾的 28 天报告窗口中的非重复活动用户的非负数量。 有效的零用户报表将此字段设置为 `0`。                                                                                                                                                                      |
| `copilot_feature_engagement.totals_by_feature`                      | `array`   | 否       | 特征参与计数，按字母顺序 `feature`排序。 该数组为这些值中的每一个值恰好包含一个条目：`agent_edit`、`code_completion`、`chat`、`cloud_agent`、`code_review_active`、`code_review_passive`、`copilot_cli`、`github_app` 和 `vscode_agent`。 有效的零用户报告包括所有九个条目，并将  设置为 。 |
| `copilot_feature_engagement.totals_by_feature[].feature`            | `string`  | 否       | 功能标识符。 在此对象中，`github_app` 表示 Copilot app。 活动细分数组，例如 `totals_by_feature` 改用 `copilot_app` 。 该值 `vscode_agent` 表示专用 VS Code 代理窗口，而不是编辑器中的代理模式。                                                                           |
| `copilot_feature_engagement.totals_by_feature[].engaged_user_count` | `integer` | 否       | 在包含首尾两天在内的 28 天报告窗口内，至少在两个不同日期使用过该功能的独立活跃用户数，且该数量为非负数。                                                                                                                                                                 |

## 用户团队字段

这些字段显示在每日用户团队报表（通过组织和企业范围的 REST API 提供）中，并用于通过加入每用户使用情况指标报告来构建团队级指标。 有关完整联接配方和终结点 URL，请参阅 [团队级Copilot使用情况指标](/zh/copilot/reference/copilot-usage-metrics/team-level-metrics)。

在给定日期，Copilot 席位用户数少于 5 人的团队不包含在用户-团队报告中。

| 领域                | 类型        | 可为 Null | Description                                |
| :---------------- | :-------- | :------ | :----------------------------------------- |
| `user_id`         | `integer` | 否       | 用户的唯一标识符。                                  |
| `user_login`      | `string`  | 否       |                                            |
| GitHub 用户的用户名。    |           |         |                                            |
| `day`             | `string`  | 否       | 此记录表示的日历日。                                 |
| `organization_id` | `string`  | 否       | 团队所属的组织的唯一 ID。 仅限组织范围。                     |
| `enterprise_id`   | `string`  | 否       | 团队所属企业的唯一 ID。 仅限企业范围。 企业范围报表同时包括企业团队和业务团队。 |
| `team_id`         | `integer` | 否       | 用户所属的团队的唯一 ID。                             |
| `slug`            | `string`  | 否       | 团队的 URL 友好标识符。                             |

<!-- Anchor to preserve existing links to this section. -->

<a name="repository-level-fields-api-only"></a>

## 存储库级字段

存储库级报表涵盖组织或企业中的存储库。 它们显示每日拉取请求（PR）的创建、审查、合并和建议活动。 它们还显示拉取请求评审阶段持续时间和 Copilot code review 结果。 报告包括由 Copilot cloud agent 创建并由 Copilot code review 审阅的拉取请求。

每行表示一个存储库，该存储库在请求的一天具有拉取请求活动;省略没有活动的存储库。 这些报表侧重于拉取请求生命周期活动，即使缺少 IDE 使用情况指标，也可以包含数据。

这些字段由每日仓库级报告（`repos-1-day`）返回，并可通过组织和企业范围的 REST API 获取。 有关终结点 URL、响应信封、权限和下载工作流，请参阅 [用于 Copilot 使用情况指标的REST API终结点](/zh/rest/copilot/copilot-usage-metrics)。 有关示例行，请参阅 [Copilot使用情况指标的示例架构](/zh/copilot/reference/copilot-usage-metrics/example-schema#repository-level-schema-example)。

存储库见解使用存储库级数据来显示拉取请求活动和审查结果。 有关仪表板计算、报告周期和解释限制，请参阅 [存储库见解指标](/zh/copilot/reference/copilot-usage-metrics/repository-insights-metrics)。

| 领域                          | 类型        | 可为 Null | Description                                                                                                                                                                          |
| :-------------------------- | :-------- | :------ | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `day`                       | `string`  | 否       | 此记录的日历日以 `YYYY-MM-DD` 格式表示。                                                                                                                                                          |
| `enterprise_id`             | `string`  | 否       | 企业的唯一 ID。 在企业级报表中填充，并且对于隶属于企业的组织，也会在其组织级报表中填充。 对于不属于企业所有的组织，此项为空。                                                                                                                    |
| `organization_id`           | `string`  | 否       | 拥有存储库的组织的唯一 ID。 包含在企业和组织范围内的报表中。                                                                                                                                                     |
| `repo_id`                   | `integer` | 否       | 存储库的唯一 ID。                                                                                                                                                                           |
| `repo_owner_name`           | `string`  | 否       | 存储库所有者的登录名。                                                                                                                                                                          |
| `repo_name`                 | `string`  | 否       | 存储库名称。                                                                                                                                                                               |
| `repo_visibility`           | `string`  | 否       | 存储库可见性。 可能的值为 `PRIVATE`、`INTERNAL` 和 `PUBLIC`。                                                                                                                                       |
| `pull_requests`             | `object`  | 否       | 存储库的每日拉取请求活动。 请参阅[拉取请求活动字段](#pull-request-activity-fields)。                                                                                                                          |
| `pull_request_review_times` | `array`   | 否       | 查看当天在仓库中合并的符合条件的拉取请求的各阶段持续时长，每位作者和每种审阅者类型各对应一条记录。 当没有符合条件的拉取请求被合并时，此项为空。 请参阅 [拉取请求审查时间字段](#pull-request-review-time-fields)。                                                         |
| `copilot_code_review`       | `object`  | 否       | 当天在存储库中合并的 Copilot code review 拉取请求的注释结果。 存在于每一行；计数为 `0`，如果没有 Copilot code review 活动，则数组为空。 此字段发布之前生成的报表中不包含此字段。 查看 [Copilot code review 结果字段](#copilot-code-review-outcome-fields)。 |

## 活动细分对象

这些 `totals_by_*` 字段是细分对象的数组。 数组始终存在，但可以为空。 在每个对象中，指标字段（`*_count` 和 `loc_*_sum`）遵循与顶级每个用户字段相同的定义，维度字段携带 [“细分”维度值](#breakdown-dimension-values)中记录的值。

| Object                         | 维度字段                                                  | Description                                                                          |
| :----------------------------- | :---------------------------------------------------- | :----------------------------------------------------------------------------------- |
| `totals_by_ide[]`              | `ide`                                                 | 按 IDE 细分。 在按用户划分的报表中，每个条目还包括 `last_known_ide_version` 和 `last_known_plugin_version`。 |
| `totals_by_feature[]`          | `feature`                                             | 按 Copilot 功能细分（例如内联聊天或聊天面板）。                                                         |
| `totals_by_language_feature[]` |                                                       |                                                                                      |
| `language`、`feature`           | 按语言和功能组合进行细分。 不包括 `user_initiated_interaction_count`。 |                                                                                      |
| `totals_by_language_model[]`   |                                                       |                                                                                      |
| `language`、`model`             | 按语言和模型组合的聊天活动细分（不包括补全）                                |                                                                                      |
| `totals_by_model_feature[]`    |                                                       |                                                                                      |
| `model`、`feature`              | 针对聊天活动（而非补全）按模型和功能组合进行细分。                             |                                                                                      |

在每用户报表中，每个 `totals_by_ide[]` 条目还会报告用户最近检测到的 IDE 和 Copilot Chat 扩展版本。

| 领域                                         | 类型       | 可为 Null | Description                                                                         |
| :----------------------------------------- | :------- | :------ | :---------------------------------------------------------------------------------- |
| `last_known_ide_version`                   | `object` | 是的      | 为用户检测到的最新 IDE 版本，如下所示 `{ ide_version, sampled_at }`。 对于聚合细分行（例如有上限的“其他”IDE 分组），将省略。 |
| `last_known_ide_version.ide_version`       | `string` | 否       | IDE 版本字符串。 在存在 `last_known_ide_version` 时显示。                                        |
| `last_known_ide_version.sampled_at`        | `string` | 是的      | 对该版本进行采样时的时间戳（ISO 8601）。                                                            |
| `last_known_plugin_version`                | `object` | 是的      | 为用户检测到的最新 Copilot 扩展，如 `{ plugin, plugin_version, sampled_at }`. 对于聚合明细行，省略。        |
| `last_known_plugin_version.plugin`         | `string` | 否       | 扩展名称（例如， `copilot` 或 `copilot-chat`）。 在存在 `last_known_plugin_version` 时显示。          |
| `last_known_plugin_version.plugin_version` | `string` | 否       | 扩展程序版本字符串。 在存在 `last_known_plugin_version` 时显示。                                     |
| `last_known_plugin_version.sampled_at`     | `string` | 是的      | 对该版本进行采样时的时间戳（ISO 8601）。                                                            |

## Copilot CLI 指标字段

当存在 `totals_by_cli` 用法时，Copilot CLI 对象包含以下嵌套字段；如果没有 CLI 用法，则会省略该对象。 CLI 的使用情况独立于 IDE 指标；它**不会**反映在诸如 `totals_by_ide` 或 `totals_by_feature` 等字段中。 该 `last_known_cli_version` 对象仅显示在每用户报表中。

| 领域                                                 | 类型        | 可为 Null | Description                                                                                                      |
| :------------------------------------------------- | :-------- | :------ | :--------------------------------------------------------------------------------------------------------------- |
| `totals_by_cli.session_count`                      | `integer` | 否       | 当天启动的不同 CLI 会话数。                                                                                                 |
| `totals_by_cli.request_count`                      | `integer` | 否       | 这一天通过 CLI 发出的 Copilot 请求总数，包括用户发起的提示和自动代理后续调用。                                                                   |
| `totals_by_cli.prompt_count`                       | `integer` | 否       | 在会话中执行的用户提示、命令或查询总数。                                                                                             |
| `totals_by_cli.token_usage.output_tokens_sum`      | `integer` | 否       | 这一天在所有 CLI 请求中生成的输出令牌总数。                                                                                         |
| `totals_by_cli.token_usage.prompt_tokens_sum`      | `integer` | 否       | 这一天在所有 CLI 请求中发送的提示令牌总数。                                                                                         |
| `totals_by_cli.token_usage.avg_tokens_per_request` | `number`  | 是的      | 每个 CLI 请求的平均 **输出** 和 **提示** 令牌数，计算为 `(output_tokens_sum + prompt_tokens_sum) ÷ request_count`。 当天没有请求时，则为 Null。 |
| `totals_by_cli.last_known_cli_version`             | `object`  | 否       | 当天为用户检测到的最新版本 Copilot CLI ，如下所示 `{ cli_version, sampled_at }`。 仅限按用户报告。                                          |
| `totals_by_cli.last_known_cli_version.cli_version` | `string`  | 否       |                                                                                                                  |
| Copilot CLI 版本字符串。 如果未检测到任何版本，则默认为 `unknown`。      |           |         |                                                                                                                  |
| `totals_by_cli.last_known_cli_version.sampled_at`  | `string`  | 是的      | 对该版本进行采样时的时间戳（ISO 8601）。                                                                                         |

<!-- Anchor to preserve links using the earlier CLI-specific section name. -->

<a name="copilot-cli-customization-fields-api-only"></a>

## 自定义字段（仅限 API）

这些指标使企业和组织管理员能够了解开发人员在 Copilot CLI、VS Code 和其他受支持的客户端中使用的自定义项。 使用它们来了解采纳情况、识别赋能方面的缺口，并确定开发者认为有价值的技能、模型上下文协议（MCP）服务器、自定义代理、斜杠命令和插件的优先级。

若要访问报告， Copilot 必须启用使用情况指标策略。 有关策略配置说明，请参阅：

* [管理企业中 GitHub Copilot 的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies#defining-policies-for-your-enterprise)
* [管理组织中GitHub Copilot的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies#enabling-copilot-features-and-models-in-your-organization)

这些字段显示在以下企业和组织报告中：

* 每用户 1 天和 28 天报表
* 聚合的 1 天报表
* 28 天汇总报告中的每条 `day_totals` 记录

在每用户 1 天报表和聚合的 1 天报表中，下面列出的五个自定义数组中的每个自定义数组最多保留 25 个命名条目，按最高到最低 `interaction_count`的顺序排序。 此限制和排序也适用于聚合的 28 天报表中的每个 `day_totals` 记录。

前 25 名之外的条目合并为尾部 `other` 条目，包括斜杠命令。 除了 25 个命名条目之外，还可以显示此条目。 它独立于 `custom`，它表示其已配置名称不可用的斜杠命令。

在各种报表类型中，值是事件计数，而不是用户计数。 某个条目未出现在封顶数组中，并不意味着它的使用量为零。 不要使用这些数组来计算确切的采用率。

在企业和组织报表（包括每用户 1 天和 28 天报表、聚合的 1 天报表和聚合的 28 天报表中）中 `day_totals` ，这些数组包括组织创建的自定义项的配置名称。 配置的名称也包含在相应的每个用户 NDJSON 导出中。

启用企业 Copilot 使用情况指标策略时，这些客户端会上报名称：

* Copilot CLI 交互式会话和提示模式 （`-p`）。
* Copilot app。
* 基于 Copilot SDK 构建的客户端，例如 VS Code 和 JetBrains IDEs。
* 代理客户端协议 （ACP） 集成。

报告自定义名称：

* 提示模式、应用程序和 ACP 集成都需要 Copilot CLI 1.0.97 或更高版本。
* 基于 Copilot SDK 构建的客户端需要 SDK 版本 1.0.21 或更高版本。 如果应用程序覆盖与 SDK 捆绑的 CLI，该 CLI 必须是 1.0.97 或更高版本。

不基于 Copilot SDK 构建的 IDE 集成不会报告自定义名称。

已配置的名称会被修剪，并限制为 128 个字符。 看起来类似于文件路径的名称仍然分组在 `other` 或 `custom` 下，名称不可用的自定义项也是如此。 在组织外部共享报表之前，请查看配置的名称。

对于在部署自定义名称支持之后处理的报表日期，名称可用。 较早日期不会自动回填，并且继续显示 `other` 或 `custom`。 报告名称不会更改 `interaction_count` 或 `distinct_*_use_count` 字段的计算方式。

这些指标依赖于客户端遥测，并且可以低估活动，例如，客户端已过时或遥测被阻止时。 使用它们来了解趋势和采用情况，而不是用于精确统计或作为自定义使用情况的完整审核。

每个数组项都包含表中列出的名称字段和整数 `interaction_count` 字段。

\| Array | 名称字段 |
`interaction_count` 衡量的内容 | 非重复计数字段 |
\|:--|:--|:--|:--|
\| `totals_by_skill[]` | `skill` | 技能调用。 | `distinct_skill_use_count` |
\| `totals_by_custom_agent[]` | `custom_agent` | 自定义代理启动。 | `distinct_custom_agent_use_count` |
\| `totals_by_mcp[]` | `mcp` | 成功或失败的 MCP 服务器连接和重新连接尝试。 通过已连接的服务器进行的工具调用不会增加此计数。 | `distinct_mcp_use_count` |
\| `totals_by_slash_cmd[]` | `slash_cmd` | 斜杠命令调用。 | `distinct_slash_cmd_use_count` |
\| `totals_by_plugin[]` | `plugin` | 与插件关联的技能调用。 插件交互是技能交互的子集。 | `distinct_plugin_use_count` |

每个插件交互都已包含在 `totals_by_skill`内，而未与插件关联的技能交互仅显示在技能总数中。 不要将插件交互次数和技能交互次数相加。

去重计数字段统计的是有活动的不同项目标识符，而不是用户或使用次数。 在每用户记录中，用户使用的每个不同标识符计数一次。 在汇总后的企业或组织记录中，在该范围内任何人使用的每种不同标识符均仅计一次，无论有多少用户使用过它。 聚合的非重复计数不是每用户非重复计数的总和。

非重复计数包括记录活动的所有不同标识符，甚至包括数组的保留命名条目之外的标识符。 当自定义项归类在 `custom` 或 `other` 之下时，每个隐藏标识符仍单独参与相应的非重复计数。

当这些字段存在时，空数组和非重复的 `0` 计数表示没有记录到匹配的活动。 在推出期间自定义数据不可用时，字段可以为 null 或不存在。

<!-- Anchor to preserve existing links to this section. -->

<a name="copilot-app-metrics-fields"></a>

## Copilot app 的指标字段

当存在对 `totals_by_copilot_app` 的使用时，Copilot app 对象包含以下嵌套字段。 它显示在每用户报表和聚合的企业报表中;当用户或企业当天 Copilot app 没有活动时，将省略或 null。 与 `totals_by_language_feature` 不同，`totals_by_feature` 中的编码活动也会反映在 `totals_by_language_model`、`totals_by_model_feature`、`copilot_app` 和 Copilot app 的 `totals_by_cli` 功能值下，以及顶级代码活动和代码行数指标中。 没有 `last_known_app_version` 字段。

| 领域                                                         | 类型        | 可为 Null | Description                                                                                                  |
| :--------------------------------------------------------- | :-------- | :------ | :----------------------------------------------------------------------------------------------------------- |
| `totals_by_copilot_app.session_count`                      | `integer` | 否       | 在这一天于Copilot app中启动的不同会话数。                                                                                   |
| `totals_by_copilot_app.request_count`                      | `integer` | 否       | 在这一天，通过Copilot app向Copilot发出的请求总数，包括用户发起的提示和智能体自动发起的后续调用。                                                    |
| `totals_by_copilot_app.prompt_count`                       | `integer` | 否       | 在会话中执行的用户提示、命令或查询总数。                                                                                         |
| `totals_by_copilot_app.token_usage.output_tokens_sum`      | `integer` | 否       | 在这一天的 Copilot app 中所有请求生成的输出令牌总数。                                                                            |
| `totals_by_copilot_app.token_usage.prompt_tokens_sum`      | `integer` | 否       | 当日 Copilot app 中所有请求发送的提示令牌总数。                                                                               |
| `totals_by_copilot_app.token_usage.avg_tokens_per_request` | `number`  | 是的      | 每个请求的 Copilot app输出和提示令牌的平均值，计算为 `(output_tokens_sum + prompt_tokens_sum) ÷ request_count`。 当天没有请求时，则为 Null。 |

## BYOK 指标字段

自带密钥（BYOK）字段会细分用户配置的提供程序密钥和本地模型的使用情况，例如 Ollama、Foundry Local、LM Studio 和 llama-server，在 Copilot CLI 和 Copilot app 中。 这些字段显示在企业、组织、企业用户和组织用户 1 天报表中，以及相应的 28 天报表中的每一天。 顶级 BYOK 字段（`used_local_byok``totals_by_local_byok`和活动的本地 BYOK 用户计数）可为 null。

`totals_by_local_byok` 数组是 `copilot_cli`（surface `totals_by_copilot_app`）和 `copilot_app`（surface `totals_by_cli`）的子集，而不是额外用量。 对于每个图面，`request_count`总和、`prompt_count`总和和标记总和小于或等于父对象中的值。 BYOK 请求没有 Copilot 使用费或高级请求成本。 你的模型提供程序仍可能会收取托管模型使用情况的费用。 值是下限值，因为可以禁用客户端遥测，令牌总和可能会不足，因为某些本地提供程序不返回令牌使用情况。

> [!NOTE]
> 本地 BYOK 和企业自定义模型分别报告。
>
> *

**本地 BYOK** 由其客户端中的开发人员配置，请求直接转到提供程序。 这是根据 `*_local_byok` 字段中的客户端遥测数据报告的。
目前已涵盖Copilot CLI和Copilot app。 尚未涵盖 IDE 相关内容。

> \*
> **企业自定义模型**由企业或组织所有者在 GitHub 设置中配置，请求通过 GitHub 路由。 它们会通过 `is_custom_enterprise_model` 在 `totals_by_client[].totals_by_model[]` 中为每个客户端在服务器端记录。 请参阅 [客户端指标字段](#client-metrics-fields)。

数组中的每个 `totals_by_local_byok` 条目都包含以下字段。

| 领域                                   | 类型        | 可为 Null | Description                                                                                                                                             |
| :----------------------------------- | :-------- | :------ | :------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `byok_kind`                          | `string`  | 否       | BYOK 用法类型：`local_managed`（Copilot 托管的本地模型）、`local_user`（用户运行的本地模型服务器，例如 Ollama 或 LM Studio）、`local_auto`（通过自动选择的本地模型）或 `remote_user`（用户用于托管提供程序的自己的密钥）。 |
| `surface`                            | `string`  | 否       | 客户端图面： `copilot_cli` 或 `copilot_app`。 将此视为开放集，因为可以添加更多值。                                                                                                |
| `session_count`                      | `integer` | 否       | 此界面上具有此 BYOK 类型的不同会话数。 会话可以切换类型，因此不要跨条目对会话计数求和。                                                                                                         |
| `request_count`                      | `integer` | 否       | 此界面上具有此 BYOK 类型的模型请求数。                                                                                                                                  |
| `prompt_count`                       | `integer` | 是的      | 已报告的用户提示数。 值 `0` 可能意味着客户端未报告提示。                                                                                                                         |
| `token_usage.output_tokens_sum`      | `integer` | 否       | 这些请求的输出令牌总数。                                                                                                                                            |
| `token_usage.prompt_tokens_sum`      | `integer` | 否       | 这些请求中的提示令牌总数。                                                                                                                                           |
| `token_usage.avg_tokens_per_request` | `number`  | 是的      | 每个请求的输出和提示令牌的平均值，计算为 `(output_tokens_sum + prompt_tokens_sum) ÷ request_count`。 合并条目时，请根据求和后的总计重新计算此值，而不是对这些平均值再求平均。                                    |

### 比较 BYOK 和 Copilot 托管的使用情况

每用户报表将 BYOK 使用情况放在已使用的活动字段旁边。 可以按用户使用量中有多少属于本地 BYOK（`totals_by_local_byok`）或企业自定义模型（`totals_by_client`中的`is_custom_enterprise_model`）对用户进行分组。 然后，在字段（例如 `loc_added_sum`， `ai_credits_used`和 `ai_adoption_phase`）上比较这些组。

每用户报表还包括 `pull_requests` 计数，因此可以比较这些组的拉取请求吞吐量或合并速率。 请参阅 [“按用户拉取请求”字段](#per-user-pull-request-fields)。 对于不在每个用户对象中的拉取请求数据（例如合并时间），请在 [](/zh/rest/pulls/pulls) 上与来自 `user_login` 的拉取请求数据联接。

这些比较是观察性的。 用户可以在一天之内混用不同模型，结果不会归因于某个特定模型。

## VS Code 代理窗口指标字段

专用 VS Code 代理窗口字段显示在企业、组织、企业用户和组织用户 1 天和 28 天报表中。 在聚合的 28 天报表中，它们会显示于每个适用的 `day_totals` 条目下，并且每周和每月计数是相对于每个条目的 `day` 计算的。 在按用户划分的 28 天报告中，它们出现在每个用户记录的顶层。

这些字段不同于编辑器窗口代理模式，包括`used_agent``monthly_active_agent_users`和`chat_panel_agent_mode``agent_edit`特征值。 专用代理窗口活动不包括在泛型顶级活动总数或维度细分中，例如 `totals_by_feature`， `totals_by_model_feature`或 `totals_by_ai_adoption_phase`。

如果没有可用的专用代理窗口数据，则可以省略每日计数和每用户字段。 当任一时间段内没有符合条件的活动时，将省略每周字段和每月字段。 如果一个时间段具有限定活动，另一个时间段没有，则非活动时段的 `0`值为 。 仅当两个嵌套计数都可用时，才会显示该 `totals_by_vscode_agent` 对象，包括当两个计数均为零时。

| 领域                                           | 类型        | 可为 Null | Description                                                      |
| :------------------------------------------- | :-------- | :------ | :--------------------------------------------------------------- |
| `daily_active_vscode_agent_users`            | `integer` | 是的      | 当天使用专用 VS Code 代理窗口的唯一用户数。 仅限企业和组织的汇总报表。                         |
| `weekly_active_vscode_agent_users`           | `integer` | 是的      | 从周日至报表日（含当日）期间使用专用坐席窗口的唯一用户数。 仅限企业和组织的汇总报表。                      |
| `monthly_active_vscode_agent_users`          | `integer` | 是的      | 自日历月第一天起至报表日（含当日）使用 Agents 专用窗口的唯一用户数。 仅限企业和组织的汇总报表。             |
| `used_vscode_agent`                          | `boolean` | 是的      | 用户在报告期间是否使用了专用 VS Code 代理窗口。 仅限企业用户和组织用户报告。                      |
| `totals_by_vscode_agent`                     | `object`  | 是的      | 专用 VS Code 代理窗口的会话和用户消息总计。                                       |
| `totals_by_vscode_agent.session_count`       | `integer` | 否       | 记录中表示的不同代理窗口会话数。 当存在 `totals_by_vscode_agent` 时，为必需项。            |
| `totals_by_vscode_agent.total_user_messages` | `integer` | 否       | 记录中显示的 Agents 窗口中发送的用户消息数量。 当存在 `totals_by_vscode_agent` 时，为必需项。 |

## Agent apps 指标字段

> [!NOTE]
> Agent apps are currently in 公开预览 and subject to change.

该 `totals_by_3rd_party_agent` 数组为报告期间使用的每个已识别的 agent app 包含一个对应条目。 条目按 `agent_id` 分组，映射到同一代理的集成项会合并显示。 使用 `agent_id` 作为稳定的分组键，使用 `agent_name` 进行显示。 在报告期间没有可用的识别 agent app 活动时，将省略该数组。

这些指标来自服务器端作业活动。 嵌套的 `user_initiated_interaction_count` 用于统计 agent app 作业启动次数，它不同于同名的顶层字段；后者统计的是来自其他受支持遥测数据的显式提示。

| 领域                                                             | 类型        | 可为 Null | Description                                       |
| :------------------------------------------------------------- | :-------- | :------ | :------------------------------------------------ |
| `totals_by_3rd_party_agent[].agent_name`                       | `string`  | 否       |                                                   |
| agent app 的显示名称。 名称可能会更改，因此请使用 `agent_id` 进行分组。                |           |         |                                                   |
| `totals_by_3rd_party_agent[].agent_id`                         | `string`  | 否       |                                                   |
| agent app的稳定标识符。                                               |           |         |                                                   |
| `totals_by_3rd_party_agent[].user_initiated_interaction_count` | `integer` | 否       | 报告期间为 agent app 启动的用户发起的作业数量。 每次作业启动时，计数都会增加一次。   |
| `totals_by_3rd_party_agent[].session_count`                    | `integer` | 否       | 报告期间映射到代理的集成的非空会话计数之和。 仅包含在聚合的企业和组织报表中;从每用户报表中省略。 |

## 客户端指标字段

该 `totals_by_client` 数组按发送这些请求的客户端细分通过 Copilot API 的成功模型请求。 这些指标是在服务器端计数的，因此它们包括将 Copilot 用作模型提供程序的工具，即使这些工具不发送编辑器遥测（如 OpenCode）。 来自这些工具的活动不会显示在 `totals_by_ide` 中，因为它依赖编辑器遥测。

`totals_by_client` 与 `totals_by_3rd_party_agent` 不同。 数组 `totals_by_3rd_party_agent` 统计已识别 agent apps 的作业启动次数，且不包括令牌或模型数据。

客户端通过每个客户端随请求发送的集成 ID 进行标识。 将 `client` 视为尽力分组，而不是已验证的标识。

在 `totals_by_client` 中，`request_count` 字段统计成功的模型调用次数，而不是提示词次数。 单个提示可以触发多个模型调用。 不要将这些请求计数与提示或交互计数进行比较，例如 `user_initiated_interaction_count` 或 `totals_by_cli.prompt_count`。

该 `totals_by_client` 数组显示在每用户 1 天和 28 天报表以及聚合的 1 天报表中的每个记录的顶层。 在聚合的 28 天报表中，它显示在每个 `day_totals` 条目中。 数组始终存在，当没有可报告的使用情况时，该数组为空。

| 领域                                                                                                                                                                                                    | 类型        | 可为 Null | Description                                                                                                                                                                                                                                                                                                              |
| :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------- | :------ | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `totals_by_client[].client`                                                                                                                                                                           | `string`  | 否       | 规范化客户端名称。 已知值包括 `vscode`、`visualstudio`、`eclipse`、`claude_code`、`copilot_cli`、`zed`、`github_app`、`xcode`、`copilot_sdk`、`jetbrains`、`cloud_agent`、`code_review`、`codex`、`agentic_workflows`、`opencode`、`github_mobile`、`github_desktop`、`github_web`、`slack` 和 `azure_devops`。 无法识别或缺少集成 ID 的请求将归类为 `other`。 可能会随时间推移添加值。 |
| `totals_by_client[].request_count`                                                                                                                                                                    | `integer` | 否       | 来自客户端的成功模型请求数。 对模型调用进行计数，而不是提示。                                                                                                                                                                                                                                                                                          |
| `totals_by_client[].session_count`                                                                                                                                                                    | `integer` | 否       | 客户端的不同会话数。 在聚合的企业和组织报表中，会话会跨所有用户进行去重，因此此值不是每用户计数的总和。 与 `totals_by_3rd_party_agent[].session_count` 不同，此字段也包含在每用户报告中。                                                                                                                                                                                                     |
| `totals_by_client[].token_usage.prompt_tokens_sum`                                                                                                                                                    | `integer` | 否       | 在客户端请求中发送的提示令牌总数。                                                                                                                                                                                                                                                                                                        |
| `totals_by_client[].token_usage.output_tokens_sum`                                                                                                                                                    | `integer` | 否       | 在客户端请求中生成的输出令牌总数。                                                                                                                                                                                                                                                                                                        |
| `totals_by_client[].token_usage.avg_tokens_per_request`                                                                                                                                               | `number`  | 否       | 每个请求的平均 **输出** 和 **提示** 令牌数，计算为 `(output_tokens_sum + prompt_tokens_sum) ÷ request_count`。                                                                                                                                                                                                                               |
| `totals_by_client[].totals_by_model`                                                                                                                                                                  | `array`   | 否       | 客户端请求和令牌使用情况的按模型细分。 条目以 `model`、`model_selection_mode` 和 `is_custom_enterprise_model` 为键，因此同一模型可能出现多次。 例如，用作企业自定义模型和用作 Copilot 托管的模型的模型有两个条目。                                                                                                                                                                            |
| `totals_by_client[].totals_by_model[].model`                                                                                                                                                          | `string`  | 否       | 用于请求的模型。 对于 `code_review`，该模型始终显示为 `unknown`。 无法与已知模型匹配的企业自定义模型名称也会显示为 `unknown`。                                                                                                                                                                                                                                        |
| `totals_by_client[].totals_by_model[].model_selection_mode`                                                                                                                                           | `string`  | 否       | 如何选择模型。 请参阅 [模型选择模式值](#model-selection-mode-values)。                                                                                                                                                                                                                                                                     |
| `totals_by_client[].totals_by_model[].is_custom_enterprise_model`                                                                                                                                     | `boolean` | 是的      | 请求是否使用了企业自定义模型。                                                                                                                                                                                                                                                                                                          |
| `true` 用于企业或组织所有者在 GitHub 设置中配置的自定义模型。                                                                                                                                                                |           |         |                                                                                                                                                                                                                                                                                                                          |
| `false` 用于 Copilot-hosted 模型，包括未提供自定义模型信号的情况。 由服务器端确定。 对于在引入此字段之前的报表日期，此项被省略。 请参阅“[在企业中为 GitHub Copilot 启用自定义模型](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/enable-custom-models)”。 |           |         |                                                                                                                                                                                                                                                                                                                          |
| `totals_by_client[].totals_by_model[].request_count`                                                                                                                                                  | `integer` | 否       | 来自使用此模型、选择模式和自定义模型状态的客户端的成功模型请求数。                                                                                                                                                                                                                                                                                        |
| `totals_by_client[].totals_by_model[].token_usage.prompt_tokens_sum`                                                                                                                                  | `integer` | 否       | 在这些请求中发送的提示令牌总数。                                                                                                                                                                                                                                                                                                         |
| `totals_by_client[].totals_by_model[].token_usage.output_tokens_sum`                                                                                                                                  | `integer` | 否       | 在这些请求中生成的输出令牌总数。                                                                                                                                                                                                                                                                                                         |
| `totals_by_client[].totals_by_model[].token_usage.avg_tokens_per_request`                                                                                                                             | `number`  | 否       | 每个请求的平均 **输出** 和 **提示** 令牌数，计算为 `(output_tokens_sum + prompt_tokens_sum) ÷ request_count`。                                                                                                                                                                                                                               |

### 模型选择模式值

该 `model_selection_mode` 字段报告以下值。

| Value              | Description                                                        |
| :----------------- | :----------------------------------------------------------------- |
| `user_selected`    | 请求了特定模型，而不是“自动”或 Copilot Fusion。                                   |
| `product_selected` | 产品选择了模型。 用于所有 Copilot code review 和 Copilot cloud agent 请求。        |
| `auto`             | Auto 选择了该模型，包括使用效率或智能层的请求。                                         |
| `fusion_standard`  | 使用 Fusion Standard 努力级别的请求。 还可以包括自动平衡请求。                           |
| `fusion_high`      | 使用 Fusion High 努力级别的请求。                                            |
| `fusion_max`       | 使用 Fusion Max 努力级别的请求。                                             |
| `fusion_fast`      | 使用 Fusion Fast 努力级别的请求。 此级别仅在内联聊天中使用 Visual Studio Code 。 用户无法选择它。 |
| `unknown`          | 选择模式缺失、空或无法规范化。                                                    |

早期报表对于已组合在一起而不是单独报告的选择模式，可以包含 `other`。

有关工作级别的详细信息，请参阅 [关于 GitHub Copilot Fusion](/zh/copilot/concepts/models/copilot-fusion#copilot-fusion-effort-levels)。

目前， `fusion_standard` 可以包含来自不支持 Copilot Fusion的客户端的自动平衡请求。 不要单独使用此值来衡量 Copilot Fusion 采用情况。 这些自动余额请求可在计费报告中显示为“自动”。

使用情况指标度量活动，而不是费用。 使用计费使用情况报告来确定可计费金额。 不要从`model_selection_mode`推断费用。 请参阅“[账单报告参考资料](/zh/billing/reference/billing-reports)”。

## 拉取请求活动字段

> [!IMPORTANT]
> 由于用户重复数据删除和归因时间差异，组织和企业级报告可能会显示不同的总计。 有关跨范围拉取请求指标解释指南，请参阅 [跨仪表板、API 和报表协调 Copilot 使用情况指标](/zh/copilot/reference/copilot-usage-metrics/reconciling-usage-metrics#interpreting-pull-request-lifecycle-metrics-across-scopes)。

该 `pull_requests` 对象显示在聚合的企业和组织报表以及存储库级报表中。 它会记录每日与拉取请求创建、评审、合并和建议相关的活动，包括由 Copilot cloud agent 和 Copilot code review 执行的活动。 该对象还会出现在每用户报告中，其中包含这些字段的一个子集。 请参阅 [“按用户拉取请求”字段](#per-user-pull-request-fields)。

| 领域                                                       | 类型        | 可为 Null | Description                                                                                                                                                                |
| :------------------------------------------------------- | :-------- | :------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `pull_requests.total_created`                            | `integer` | 否       | 在此特定日期创建的拉取请求总数。 <br/><br/>创建是一次性事件。 每个拉取请求仅在创建当天被计数。                                                                                                                      |
| `pull_requests.total_reviewed`                           | `integer` | 否       | 在此特定日期查看的拉取请求总数。 <br/><br/>如果一个拉取请求在多天内收到评论，它可能会被计入多个日期。 在一天内，即便有多次评审操作，每个拉取请求也仅计数一次。                                                                                      |
| `pull_requests.total_merged`                             | `integer` | 否       | 在此特定日期合并的拉取请求总数。 <br/><br/>合并是一次性事件。 每个拉取请求仅在其合并当天被统计。                                                                                                                     |
| `pull_requests.median_minutes_to_merge`                  | `number`  | 是的      | 对于在此特定日期合并的拉取请求，拉取请求创建和合并之间的中间时间（以分钟为单位）。 <br/><br/>中值用于减少运行时间异常长的拉取请求对异常值的影响。 当天未合并拉取请求时为 Null。                                                                           |
| `pull_requests.total_suggestions`                        | `integer` | 否       | 在特定日期内，不论作者是谁，生成的拉取请求评审建议的总数。                                                                                                                                              |
| `pull_requests.total_applied_suggestions`                | `integer` | 否       | 特定当天应用的拉取请求评审建议总数，无论提交者是谁。                                                                                                                                                 |
| `pull_requests.total_created_by_copilot`                 | `integer` | 否       | 在此特定日期创建的 Copilot cloud agent 拉取请求数。                                                                                                                                       |
| `pull_requests.total_reviewed_by_copilot`                | `integer` | 否       | 由 Copilot code review 在此特定日期审核的拉取请求数量。 <br/><br/>如果 Copilot code review 在不同的天多次审阅拉取请求，则该拉取请求可能会计入多个日期。                                                                     |
| `pull_requests.total_merged_created_by_copilot`          | `integer` | 否       | 在此特定日期被合并的 Copilot cloud agent 拉取请求的数量。 每个拉取请求仅在其合并当天被统计。                                                                                                                  |
| `pull_requests.total_merged_reviewed_by_copilot`         | `integer` | 否       | 在此特定日期合并的拉取请求数，这些请求在合并之前至少收到一次 Copilot code review 评审。 每个拉取请求仅在其合并当天被统计。                                                                                                   |
| `pull_requests.median_minutes_to_merge_copilot_authored` | `number`  | 是的      | 拉取请求的创建和合并之间的中值时间（以分钟为单位）对于在此特定日期创建的 Copilot cloud agent 拉取请求和合并请求之间的中间时间（ 以分钟为单位）。 当天未合并此类拉取请求时为 Null。                                                                    |
| `pull_requests.median_minutes_to_merge_copilot_reviewed` | `number`  | 是的      | 拉取请求从创建到合并的中位时间（单位：分钟），仅计算由 Copilot code review 审查的拉取请求。 当天未合并此类拉取请求时为 Null。                                                                                               |
| `pull_requests.total_copilot_suggestions`                | `integer` | 否       | 在这一天由 Copilot code review 生成的拉取请求评审建议数量。                                                                                                                                   |
| `pull_requests.total_copilot_applied_suggestions`        | `integer` | 否       | 由Copilot code review生成并在此特定日期应用的拉取请求评审建议数量。                                                                                                                                |
| `pull_requests.copilot_suggestions_by_comment_type`      | `array`   | 否       | 按所分配的批注类型（例如 Copilot code review 或 `security`）细分的 `bug_risk` 建议的汇总计数。 每个条目包括 `comment_type`、 `total_copilot_suggestions`和 `total_copilot_applied_suggestions`。 始终存在，但可以为空。 |

### 每用户拉取请求字段

该 `pull_requests` 对象显示在企业和组织每用户报告（`*-users-1-day` 和 `*-users-28-day`）中每个用户记录的顶层。 它使用与聚合对象相同的字段名称，但仅包含以下字段。 当 `client_telemetry_present` 为 `false` 时，对象为 null 或省略。 否则，每个字段都是一个整数，永远不会为 null。 记录当天没有拉取请求活动的用户具有值 `0`。

计数描述记录的 `day` 日期 (UTC)。 它们包括属于企业的存储库、企业报表或组织报表的拉取请求。 创建、合并和 `total_reviewed_by_copilot` 计数归因于拉取请求的作者或代理创建拉取请求时启动 Copilot cloud agent 的用户。
`total_reviewed` 归属于审查该拉取请求的每个用户。

| 领域                                                   | 类型        | 可为 Null | Description                                                                                                                |
| :--------------------------------------------------- | :-------- | :------ | :------------------------------------------------------------------------------------------------------------------------- |
| `pull_requests.total_created`                        | `integer` | 否       | 在此特定日期创建的拉取请求数，并将其归因于用户。                                                                                                   |
| `pull_requests.total_created_by_copilot`             | `integer` | 否       |                                                                                                                            |
| Copilot cloud agent 代表用户在 `total_created` 中创建的拉取请求数。 |           |         |                                                                                                                            |
| `pull_requests.total_reviewed`                       | `integer` | 否       | 用户在此特定日期评审过的不同拉取请求数。 <br/><br/>排除用户创作或启动的拉取请求的审核。 由两个用户审核的拉取请求为每个用户计数一次，因此，用户之间的总和可以超过聚合 `total_reviewed`。                 |
| `pull_requests.total_reviewed_by_copilot`            | `integer` | 否       | 归属于该用户（作为作者或发起者）且由 Copilot code review 在此特定日期评审的拉取请求数，无论审阅请求由谁提出。 <br/><br/>这与聚合字段不同，该字段计算所有由 Copilot code review 审阅的拉取请求。 |
| `pull_requests.total_merged`                         | `integer` | 否       | 在此特定日期合并并归属于该用户的拉取请求数量                                                                                                     |
| `pull_requests.total_merged_created_by_copilot`      | `integer` | 否       |                                                                                                                            |
| `total_merged` 在 Copilot cloud agent 中创建的拉取请求数       |           |         |                                                                                                                            |
| `pull_requests.total_merged_reviewed_by_copilot`     | `integer` | 否       | 在Copilot code review中在合并之前收到至少一次`total_merged`评审的拉取请求数。                                                                    |

每个用户记录中不包含中值、建议和 `copilot_suggestions_by_comment_type` 字段。 合并的中值时间仅在聚合报表和存储库级报表中可用。

每用户计数的总和可能低于聚合总计，因为：

* 用户仅会在其使用 Copilot 的日期出现在每用户报表中。
* 来自机器人帐户的拉取请求不会归属于任何用户，但由 Copilot cloud agent 创建的拉取请求除外，这些请求归属于启动代理的用户。

## 拉取请求评审时间字段

该 `pull_request_review_times` 数组仅显示在存储库级报表中。 它将已合并的拉取请求在审查三个阶段分别花费的时间细分展示出来，以便你了解拉取请求是在等待首次评审、等待评审者之间反复沟通，还是在最终评审后等待合并。

每个条目都涵盖在此特定日期合并到存储库中的拉取请求。 所有持续时间都归于合并当日，即使审核发生在更早的日期也是如此。

### 哪些拉取请求会被计入

一个拉取请求会在满足以下条件时被计入：有人创建了该拉取请求、它进入了可供审查状态，并且至少有另一人审查了它。 只有人工审核会被计时。 来自 Copilot code review、其他机器人以及拉取请求作者的评审将被忽略，因此，如果某个拉取请求同时经过人工和 Copilot code review 的评审，它仍会被纳入统计，其各阶段的计时以人工评审为准。 在第一次审查之前在草稿中花费的时间不计为计数。

当以下任一条件为真时，已合并的拉取请求将从 `pull_request_review_times` 中排除：

* 它是由一个机器人程序创建的，其中包括 Copilot cloud agent。
* 它从未收到合格的人工评审，包括未经任何评审合并的拉取请求。
* 其何时准备好供审核尚不清楚。
* 其时间戳无序。 例如，其最终评审是在合并后才记录的。

对于单个拉取请求，不报告排除项。 由于 `pull_requests.total_merged` 会统计当天合并的每个拉取请求，因此 `pull_request_review_times[].total_merged` 通常会更低。 比较这两个值，查看这些时长涵盖了多少个已合并的拉取请求。

### 数据可用性

* 数据自这些字段发布起开始生成，且不会回填。
* 在 2026 年 9 月 21 日之前变为可供审查的拉取请求不包含在此数组中，但仍计入 `pull_requests.total_merged`。
* 在仓库未合并任何符合条件的拉取请求的日子里，该数组为空（`[]`）。 空数组表示当天没有数据，而不是零分钟。

| 领域                                                                 | 类型        | 可为 Null | Description                                                                            |
| :----------------------------------------------------------------- | :-------- | :------ | :------------------------------------------------------------------------------------- |
| `pull_request_review_times[].authored_by`                          | `string`  | 否       | 谁打开了此条目中的拉取请求。 当前始终为 `human`。                                                          |
| `pull_request_review_times[].reviewed_by`                          | `string`  | 否       | 谁查看了此条目中的拉取请求。 当前始终为 `human`。                                                          |
| `pull_request_review_times[].total_merged`                         | `integer` | 否       | 该存储库在此特定日期合并的符合条件的拉取请求数量。 这仅统计上述拉取请求，不包括所有已合并的拉取请求。                                    |
| `pull_request_review_times[].median_minutes_ready_to_first_review` | `number`  | 否       | 从拉取请求开始审查到其第一次合格评审的中值时间（以分钟为单位）。                                                       |
| `pull_request_review_times[].p90_minutes_ready_to_first_review`    | `number`  | 否       | 从拉取请求变为可供评审到其首次符合条件的评审之间的第 90 百分位用时（以分钟为单位）。                                           |
| `pull_request_review_times[].median_minutes_first_to_final_review` | `number`  | 否       | 从第一次资格评审到最终资格审查的中位数时间（以分钟为单位）。 <br/><br/>只有一次合格评审的拉取请求贡献的时长为 `0`，因为其首次评审和最终评审是同一个事件。   |
| `pull_request_review_times[].p90_minutes_first_to_final_review`    | `number`  | 否       | 第90百分位时间，以分钟为单位，从第一次资格审查到最终资格审查。 <br/><br/>只有一次合格评审的拉取请求贡献的时长为 `0`，因为其首次评审和最终评审是同一个事件。 |
| `pull_request_review_times[].median_minutes_final_review_to_merge` | `number`  | 否       | 从最终资格评审到合并的中值时间（以分钟为单位）。                                                               |
| `pull_request_review_times[].p90_minutes_final_review_to_merge`    | `number`  | 否       | 从最终合格评审到合并所需时间的第 90 百分位值（单位：分钟）。                                                       |

中位数和第 90 百分位数是通过线性插值计算得出的精确值，并保留两位小数。

## Copilot code review 结果字段

该 `copilot_code_review` 对象仅显示在存储库级报表中。 它显示开发人员是否对 Copilot code review 注释采取行动，以及用户是否在查看拉取请求后 Copilot code review 仍请求更改。

### 如何计算批注

* 只有 Copilot code review 在拉取请求中发布的评论才会被计入。 不包括来自他人或其他审阅工具的注释，以及 Copilot code review 在 IDE 中的审阅。
* AI 模型在拉取请求合并时评估评论，以判断是否解决了每条评论提出的问题。 每个注释都计入其拉取请求合并的日期，而不是 Copilot code review 发布该注释的当天。
* 当开发人员执行以下任一操作时，评论被处理：
  * 应用建议的更改
  * 请求 Copilot code review 进行修复
  * 通过手动或使用任何智能体推送修补程序
  * 接受反馈，并显式将修补程序推迟到以后的拉取请求

未处理的评论仍计入评估总数，但不计入已处理总数。

这些计数与 `pull_requests` 中的建议计数不同。 建议计数仅包含具有可应用代码建议的注释。 仅当有人应用建议时，建议才会被计为应用。 这些 `copilot_code_review` 计数包括每条已评估的评论，无论开发人员是否或如何处理该评论。

### 细分数组

每个 `review_comments_by_*` 数组都按某一属性拆分已评估和已处理的评论。 仅当当天评估了至少一条具有该值的评论时，该值才会获得一个条目。

* 每个注释在严重性、审阅层和注释类型数组中计数一次。 严重性、审阅层级或类型未被记录的评论只计入总计，因此这些数组相加后可能小于总计。
* 使用了多个自定义项的注释，对其中每个自定义项都会计为一次，因此，`review_comments_by_customization` 的总和可能大于总计。

若要计算地址速率，请用 `total_comments_addressed` 除以 `total_comments_evaluated`。 对于严重性、评审层、自定义或注释类型，请使用同一数组条目中的两个计数。 跨天时，应先将各天的计数相加，再进行除法，而不是对每日百分比取平均值。 已评估计数为零表示该速率没有分母。

对于没有后续人工更改请求的已合并拉取请求占比，用 `total_merged_no_human_change_request_after_review` 除以 `pull_requests.total_merged_reviewed_by_copilot`。 未经 Copilot 审查而合并的数量为 `pull_requests.total_merged` 减去 `pull_requests.total_merged_reviewed_by_copilot`。

| 领域                                                                                                                                                                                                                             | 类型        | 可为 Null | Description                                                                                                                                                                                                                                                              |
| :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------- | :------ | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `copilot_code_review.total_comments_evaluated`                                                                                                                                                                                 | `integer` | 否       |                                                                                                                                                                                                                                                                          |
| Copilot code review当天合并的拉取请求的批注数，查看开发人员是否对其采取行动。                                                                                                                                                                               |           |         |                                                                                                                                                                                                                                                                          |
| `copilot_code_review.total_comments_addressed`                                                                                                                                                                                 | `integer` | 否       | 开发人员已处理的评估注释数。                                                                                                                                                                                                                                                           |
| `copilot_code_review.review_comments_by_severity`                                                                                                                                                                              | `array`   | 否       | 按严重性评估和处理意见。 每个条目包括 `severity` （`high`， `medium`或 `low`）， `total_comments_evaluated`和 `total_comments_addressed`。 始终存在，但可以为空。                                                                                                                                            |
| `copilot_code_review.review_comments_by_review_tier`                                                                                                                                                                           | `array`   | 否       | 根据发布这些评论的评审层级来评估和处理批注。 每个条目包括 `review_tier` （`lite`， `balanced`或 `max`）， `total_comments_evaluated`和 `total_comments_addressed`。 始终存在，但可以为空。                                                                                                                             |
| `copilot_code_review.review_comments_by_comment_type`                                                                                                                                                                          | `array`   | 否       | 按所引发的问题类型（例如 `bug`、 `security`、 `performance`、 `accessibility`或 `documentation`）来评估和处理评论。                                                                                                                                                                                |
| `custom` 表示注释与存储库自己的编码准则之一有关。                                                                                                                                                                                                  |           |         |                                                                                                                                                                                                                                                                          |
| `other` 表示该注释不属于任何预定义类型。 每个条目包括 `comment_type`、 `total_comments_evaluated`和 `total_comments_addressed`。 新类型可能会随着时间推移而出现。 与 `pull_requests.copilot_suggestions_by_comment_type` 不同，此数组不限于前 10 种类型，并且没有 `others` 条目。 始终存在，但可以为空。 |           |         |                                                                                                                                                                                                                                                                          |
| `copilot_code_review.review_comments_by_customization`                                                                                                                                                                         | `array`   | 否       | 根据 Copilot code review 在撰写这些评论时所依据的内容，评估并处理了这些评论。 每个条目包括 `customization` （`custom_instruction`、 `skill`、 `mcp_server`或 `none`） `total_comments_evaluated`和 `total_comments_addressed`。 始终存在，但可以为空。                                                                       |
| `copilot_code_review.total_merged_no_human_change_request_after_review`                                                                                                                                                        | `integer` | 否       | 在这一天由 Copilot code review 评审并合并的拉取请求数，其中在 Copilot code review 首次评审后，没有人请求更改。 <br/><br/>第一次评审后的更改请求将排除拉取请求，即使请求后来被消除或拉取请求获得批准也是如此。 在 Copilot code review 首次评审之前提出的更改请求不会算在内。 包括机器人打开的拉取请求，例如 Copilot cloud agent。 绝不会高于 `pull_requests.total_merged_reviewed_by_copilot`。 |

## AI 采用阶段字段

Copilot 根据用户的活动将用户分组到 AI 采用阶段。 阶段信息出现在两个位置：每个用户的 `ai_adoption_phase` 对象，以及聚合的 `totals_by_ai_adoption_phase` 数组。 有关阶段定义、参与阈值和分类信号，请参阅 [Copilot AI 采用阶段](/zh/copilot/reference/copilot-usage-metrics/ai-adoption-phases)。

每个用户的 `ai_adoption_phase` 对象包含：

| 领域                               | 类型        | 可为 Null | Description             |
| :------------------------------- | :-------- | :------ | :---------------------- |
| `ai_adoption_phase.phase_number` | `integer` | 否       | 数字阶段标识符（例如， `0` “无队列”）。 |
| `ai_adoption_phase.phase`        | `string`  | 否       | 人类可读的阶段名称。              |
| `ai_adoption_phase.version`      | `string`  | 否       | 使用的采用阶段模型的版本（例如 `v1`）。  |

聚合 `totals_by_ai_adoption_phase` 数组中的每个条目都包含两个单独的用户计数：

* `total_engaged_users` 是指被归类到该阶段且在该具体日期活跃的用户数量。
* `users_in_phase_28d` 是使用滚动的 28 天窗口（截至当天）划分为阶段的完整总体。

将 `users_in_phase_28d` 用作滚动阶段级计算的总体基数。 例如，要计算每个用户在 28 天内合并的拉取请求数：

1. 添加每日 `total_pull_requests_merged` 值。
2. 添加相应的每日 `users_in_phase_28d` 值。
3. 将第一个总计除以第二个，然后将结果乘以 28。

请勿将 `total_engaged_users` 用作分母，因为其中仅包含在某一天活跃的用户。

该字段不会更改现有 `avg_*` 字段或其计算、阶段分类规则或用户分配的阶段。 两个用户计数字段都无法标识个人。

当滚动快照中存在某个阶段但该阶段在当天没有任何活动时，报表可以包含一个合成条目，其中 `0` 设置为 `users_in_phase_28d`，`total_engaged_users` 为正值，并且所有活动指标均设置为零。

| 领域                                          | 类型        | 可为 Null | Description                                                                                 |
| :------------------------------------------ | :-------- | :------ | :------------------------------------------------------------------------------------------ |
| `phase`                                     | `string`  | 否       | 人类可读的阶段名称。                                                                                  |
| `phase_number`                              | `integer` | 否       | 数字阶段标识符。                                                                                    |
| `total_engaged_users`                       | `integer` | 否       | 被归类到此阶段且在当天活跃的用户数。                                                                          |
| `users_in_phase_28d`                        | `integer` | 是的      | 截至当日，被归类为此阶段的滚动 28 天总人数。 正值是测量的阶段总体， `0` 表示已测量该阶段且没有用户。 当日期早于此字段，或者企业或组织未出现在阶段快照中时，该字段会被省略。 |
| `avg_user_initiated_interactions`           | `number`  | 否       | 此阶段每个用户平均发起的交互数。                                                                            |
| `avg_code_generation_activities`            | `number`  | 否       | 此阶段每个用户的平均代码生成活动。                                                                           |
| `avg_code_acceptance_activities`            | `number`  | 否       | 此阶段每个用户的平均代码接受活动。                                                                           |
| `avg_loc_added`                             | `number`  | 否       | 此阶段中平均每位用户新增的代码行数。                                                                          |
| `avg_loc_deleted`                           | `number`  | 否       | 此阶段每个用户平均删除的代码行数                                                                            |
| `avg_pull_requests_reviewed`                | `number`  | 否       | 在此阶段中查看每个用户的平均拉取请求数。                                                                        |
| `avg_pull_requests_created`                 | `number`  | 否       | 此阶段每位用户创建的平均拉取请求数。                                                                          |
| `avg_pull_requests_merged`                  | `number`  | 否       | 此阶段每个用户合并的平均拉取请求数。                                                                          |
| `total_pull_requests_merged`                | `integer` | 否       | 此阶段用户合并的拉取请求总数。 适用于组织日和企业日聚合报表。                                                             |
| `avg_pull_requests_median_minutes_to_merge` | `number`  | 否       | 此阶段用户的每位用户合并耗时中位数（分钟）的平均值。                                                                  |
| `avg_pull_requests_minutes_to_review`       | `number`  | 否       | 从拉取请求创建到第一次评审的中值时间（以分钟为单位）范围限定为合并拉取请求，并归因于拉取请求的合并日。                                         |
| `avg_pull_requests_review_cycles`           | `number`  | 否       | 每个拉取请求的评审提交次数（评审周期）中位数，仅针对已合并的拉取请求，并按拉取请求的合并日期归属。                                           |

## 细分维度值

上面的细分对象使用其值来自固定集的维度字段。 这些是字段 **值**，而不是单独的字段。 例如，`agent_edit` 和 `chat_panel_*_mode` 的值是 `feature` 字段的值，而不是顶层字段。

维度 `feature` 标识 Copilot 活动所归因于的功能或模式：

| Value                                                                           | Description                                                    |
| :------------------------------------------------------------------------------ | :------------------------------------------------------------- |
| `code_completion`                                                               | 内联代码补全。                                                        |
| `chat_inline`                                                                   | 编辑器内的内联对话。                                                     |
| `chat_panel_ask_mode`                                                           | 聊天面板在选择“提问”模式时的交互。                                             |
| `chat_panel_edit_mode`                                                          | 聊天面板与所选编辑模式交互。                                                 |
| `chat_panel_agent_mode`                                                         | 已选择代理模式的聊天面板交互。                                                |
| `chat_panel_plan_mode`                                                          | 已选择“计划”模式时的聊天面板交互。                                             |
| `chat_panel_custom_mode`                                                        | 已选择自定义代理时的聊天面板交互                                               |
| `chat_panel_unknown_mode`                                                       | 模式未知时的聊天面板交互。                                                  |
| `agent_edit`                                                                    | 当 Copilot（在代理和编辑模式下）直接将更改写入 IDE 中的文件时新增和删除的行。 同时对自定义代理的编辑进行计数。 |
| `agent_edit` 不包含在基于建议的指标中，并且可能不会填充建议样式字段，例如 `user_initiated_interaction_count`。 |                                                                |
| `copilot_cli`                                                                   | 归因于 Copilot CLI 的活动                                            |
| `copilot_app`                                                                   | 归因于 Copilot 应用的活动。                                             |
| `others`                                                                        | 上述值未涵盖的任何功能。                                                   |

`ide` 维度用于标识活动发生所在的 IDE。 这不是详尽的列表，但观察到的值的示例包括`vscode`：、`visualstudio`、`intellij``eclipse``xcode``neovim`、 `vim``emacs`和。`zed`

维度 `model` 标识用于聊天活动的 AI 模型。 值包括特定的模型标识符（例如，`gpt-5.4`或`claude-sonnet-4.6`），`auto``unknown`和`others`。
`auto` 值表示使用了 auto model selection 的活动，且该请求未归属于特定模型。

`phase`维度标识用户被归入的 AI 采用阶段：`No Cohort`、`Phase 1`、`Phase 2` 或 `Phase 3`。