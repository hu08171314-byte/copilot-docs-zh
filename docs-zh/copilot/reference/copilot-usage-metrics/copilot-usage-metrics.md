# Copilot仪表板指标

查找在 Copilot 使用情况、影响和代码生成仪表板中显示的指标。

可在企业和组织级别查看 Copilot 使用情况指标仪表板。 此参考定义每个仪表板中的指标。

若要访问仪表板并导出 NDJSON 报表，请参阅 [查看 Copilot 使用情况指标仪表板](/zh/copilot/how-tos/administer-copilot/view-usage-and-adoption)。

<!-- Anchors preserve links to API field definitions previously included in this article. -->

<a name="api-and-export-fields"></a> <a name="ai-adoption-phase-fields"></a> <a name="report-identification-fields"></a> <a name="per-user-report-fields"></a> <a name="aggregated-enterprise-and-organization-report-fields"></a> <a name="28-day-report-fields"></a> <a name="copilot-feature-engagement-fields"></a> <a name="user-teams-fields"></a> <a name="repository-level-fields"></a> <a name="repository-level-fields-api-only"></a> <a name="activity-breakdown-objects"></a> <a name="copilot-cli-metrics-fields"></a> <a name="customization-fields-api-only"></a> <a name="copilot-cli-customization-fields-api-only"></a> <a name="copilot-app-metrics-fields"></a> <a name="metrics-fields-for-the-copilot-app"></a> <a name="byok-metrics-fields"></a> <a name="comparing-byok-and-copilot-hosted-usage"></a> <a name="vs-code-agents-window-metrics-fields"></a> <a name="agent-apps-metrics-fields"></a> <a name="client-metrics-fields"></a> <a name="pull-request-activity-fields"></a> <a name="pull-request-review-time-fields"></a> <a name="copilot-code-review-outcome-fields"></a> <a name="how-comments-are-counted"></a> <a name="breakdown-arrays"></a> <a name="breakdown-dimension-values"></a>

如需相关信息，请参阅：

* 有关指标表明的内容以及如何对其执行操作的指导：[解释 GitHub Copilot 的使用情况和采用指标](/zh/copilot/reference/copilot-usage-metrics/interpret-copilot-metrics)。
* 支持的 IDE 和数据收集要求： [Copilot使用情况指标的覆盖范围和要求](/zh/copilot/reference/copilot-usage-metrics/usage-metrics-coverage)。
* 存储库级别的仪表板指标，包括拉取请求活动和 Copilot code review 结果： [存储库见解指标](/zh/copilot/reference/copilot-usage-metrics/repository-insights-metrics)。
* AI 采用阶段定义和分类规则： [Copilot AI 采用阶段](/zh/copilot/reference/copilot-usage-metrics/ai-adoption-phases)。
* API 报告和 NDJSON 导出字段： [Copilot使用情况指标 API 和导出字段](/zh/copilot/reference/copilot-usage-metrics/metrics-api-fields)。 仪表板标签并不总是与 API 字段名称匹配，某些指标仅在一个源中可用。

## Copilot 仪表板使用情况指标

这些指标显示在使用情况仪表板中 Copilot 。 这些图表**不包括**Copilot CLI使用情况。

| 指标               | Description                     |
| :--------------- | :------------------------------ |
| 代理采用             | 当前日历月中尝试代理的 Copilot 授权活动用户的百分比。 |
| 每个活动用户的平均聊天请求数   | 每个活动用户的平均聊天请求数。                 |
| 代码自动完成功能（建议/已接受） | 显示和接受的内联代码建议的总数。                |
| 代码完成验收率          | 用户接受的建议百分比。                     |
| 每日活动用户           | 在给定日期使用 Copilot 的唯一用户数。         |
| 每周活动用户           | 在七天窗口中使用 Copilot 的唯一用户数。        |
| 活动用户总数           | 在当前日历月中处于活动状态的许可用户。             |
| 语言的使用            | 与 Copilot 一起使用的编程语言分布。          |
| 每天的语言使用情况        | 所用语言的每日使用情况细分。                  |
| 模型使用             | 用于聊天的 AI 模型的分布。                 |
| 每天的模型使用情况        | 聊天模型使用情况的每日细分。                  |
| 每个聊天模式的模型使用情况    | 按 Copilot 功能（提问、编辑、计划、代理）使用模型。  |
| 每个语言的模型用法        | 按模型细分的语言分布。                     |
| 最常用的聊天模型         | 过去 28 天内最常用的聊天模型。               |
| 每个聊天模式的请求数       | 按模式（询问、编辑、计划、代理）的聊天请求数。         |

## 影响力仪表板指标

这些指标显示在影响力仪表板中，该仪表板会按采用情况将用户划分为不同分组，并将采用情况与拉取请求产出关联起来。

| 指标              | Description                                                                                                                                                          |
| :-------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 采用队列分布          | 该时期内，许可用户在各采用阶段（聊天优先用户、阶段 1、阶段 2、阶段 3）中的占比分布。 聊天优先用户对应于 `No Cohort` API 中的值。                                                                                         |
| 功能参与度           | 在包含首尾两天的 28 天窗口期内，至少在两个不同日期使用过每个所包含Copilot功能的活跃用户数量。                                                                                                                 |
| 采纳倍数            | 将参与用户（阶段 1、2 或 3）与聊天优先用户在代码交付方面（每位用户每月合并的拉取请求）以及合并拉取请求所需时间进行比较。 代码交付倍数的计算方式是：将参与组的合并率除以聊天优先组的合并率。 例如，每个月 20 个拉取请求除以 10，可提供 2 倍乘数。                                    |
| 潜在投资回报          | 比较聊天优先和代码优先用户（阶段 0-1）与智能体优先用户（阶段 2-3）在以下方面的差异：每位开发人员每月的 Copilot 成本、成本占开发人员薪酬的百分比，以及每位开发人员每月平均拉取请求数。 仅在仪表板中可用，而不适用于 API 或 NDJSON 导出。                                  |
| 参与趋势            | 在过去六个月中，组织的采用队列组合和拉取请求吞吐量（每月合并的拉取请求总数）是如何变化的。                                                                                                                        |
| 行业比较            | 将智能体的采用情况和利用情况与参与同行的汇总结果进行比较。 有关定义、资格条件和隐私保护，请参阅 [Industry comparisons for Copilot usage metrics](/zh/copilot/reference/copilot-usage-metrics/industry-comparisons)。 |
| Recommendations | 建议的操作（例如，根据组织的当前队列分布配置 Copilot cloud agent 或启用 Copilot code review）。                                                                                                 |

投资回报率成本估算基于实际 AI credits 消耗。 选择薪酬等级会更新取决于开发人员薪酬的估计。 将这些数字视为估计值，而不是确切的财务结果，并结合采用乘数中“代码已交付”和“合并所需时间”的比较进行查看。

<!-- Anchor preserves links to classification guidance previously included in this article. -->

<a name="classification-logic"></a>

### AI 采用阶段

系统会根据用户在过去28天窗口内至少两天的参与情况，将其归入其符合条件的最高阶段。 如果用户的活动不符合某个阶段的条件，则用户可以处于活动状态，但仍显示为“聊天优先”。

## 代码生成仪表板指标

这些指标显示在代码生成仪表板中，并提供如何跨用户发起的活动和代理发起的活动生成代码的细分。 所有值都派生自 IDE 中添加或删除的代码行（LoC）。

| 指标              | Description                               |
| :-------------- | :---------------------------------------- |
| 使用 AI 修改代码行     | 在过去 28 天内在所有模式下添加和删除的代码行总数。               |
| 代理贡献            | 在过去 28 天内，代理添加和删除的代码行（包括编辑、代理和自定义模式）的百分比。 |
| 代理删除的平均行数       | 代理系统在当前日历月内代表活跃用户自动删除的平均行数。               |
| 每天添加和删除行的总数     | 每天在所有模式下添加到代码库和从代码库中删除的行总数。               |
| 用户启动的代码更改       | 用户通过代码补全和聊天面板操作（插入、复制或应用）建议或手动添加的行。       |
| 代理启动的代码更改       | 代理代表用户在编辑、代理和自定义模式下自动添加或从代码库中删除的代码行。      |
| 用户每个模型发起的代码更改   | 用户自主创建的代码行，按 IDE 中使用的模型分组。                |
| 由代理发起的每个模型的代码更改 | 由代理发起的代码行，根据执行代理操作的模型进行分组。                |
| 每种语言的用户发起的代码更改  | 用户启动的代码行，按编程语言分组。                         |
| 代理启动的代码更改（每种语言） | 代理启动的代码行，按编程语言分组。                         |