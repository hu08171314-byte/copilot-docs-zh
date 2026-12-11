# Copilot AI 采用阶段

了解在 Copilot 影响仪表板和使用情况指标报表中，开发人员如何被归入采用阶段。

Copilot 影响仪表板根据用户参与的功能将用户分组到采用分群中。 相同的分类适用于企业和组织 API 报表，包括 1 天和 28 天报表。

## 如何对用户进行分类

当用户在尾随的 28 天时段内在至少两个不同的日期使用过某项功能时，就对该功能处于活跃使用状态。 系统会将用户分配到其符合条件的最高阶段。 他们不需要先获得早期阶段的资格。

| 阶段                          | 参与标准                                                                                                       |
| :-------------------------- | :--------------------------------------------------------------------------------------------------------- |
| 聊天优先用户（`No Cohort` 在 API 中） | 用户未参与任何符合阶段条件的功能。 这并不意味着用户处于非活动状态。 他们仍然可以定期使用 Copilot 并消耗高级请求。                                             |
| 阶段 1：代码优先                   | 使用直接写入文件的内联代码补全或代理编辑功能。                                                                                    |
| 阶段 2：代理优先                   | 与这些代理表面中的一个恰好啮合：Copilot CLI、Copilot cloud agent 或 Copilot code review。 主动和被动 Copilot code review 合并计为一个表面。 |
| 阶段 3：多代理                    | 与 Copilot app 互动，或与第 2 阶段列出的两个或更多代理界面互动。                                                                   |

只有表中列出的第一方代理界面会影响用户所处的阶段。 来自合作伙伴构建的 agent apps 的活动不会影响该阶段。

使用尾随的 28 天窗口每天重新计算阶段分配。 用户阶段可能会随着较旧的活动离开窗口而改变，即使他们当前的习惯尚未更改。 这是预期行为，而不是数据错误。

## 为什么活动用户可以显示为聊天优先

使用 IDE 聊天或代理模式不符合第 1 阶段的用户资格，除非它生成内联代码完成或代理编辑活动。 例如，在代理模式下提出问题而不让 Copilot 编辑文件，这会被记录为聊天活动，而不是代理编辑。 将代码从聊天响应中复制也不会产生任何符合条件的信号。

活动完全是对话式的用户仍属于聊天优先组，即使他们正在积极使用 Copilot，仍会产生高级请求使用。

## API 报表中的分类信号

分类使用 28 天窗口内的功能级参与度。 一天的 `used_*` 指标不能说明参与度，`code_acceptance_activity_count` 不用于分类。 此计数包括不属于内联补全活动的基于聊天的接受，例如“应用于文件”和“**复制**”按钮。

| 符合条件的活动                                                                | API 信号                     |
| :--------------------------------------------------------------------- | :------------------------- |
| 内联代码完成                                                                 |                            |
| `code_completion`值的`feature`维度                                         |                            |
| 代理直接写入文件的编辑                                                            |                            |
| `agent_edit`维度的值`feature`                                              |                            |
| Copilot CLI                                                            |                            |
| `copilot_cli` `feature`维度的值                                            |                            |
| Copilot cloud agent                                                    | `used_copilot_cloud_agent` |
| Copilot code review                                                    |                            |
| `used_copilot_code_review_active` 或 `used_copilot_code_review_passive` |                            |
| Copilot app                                                            |                            |
| `copilot_app``feature`维度的值                                             |                            |

对话代理模式活动记录为 `chat_panel_agent_mode`，而不是 `agent_edit`。

有关 API 报表中的阶段对象和总体数量，请参阅 [AI 采用阶段字段](/zh/copilot/reference/copilot-usage-metrics/metrics-api-fields#ai-adoption-phase-fields)。 有关使用队列趋势规划启用的指南，请参阅 [解释 GitHub Copilot 的使用情况和采用指标](/zh/copilot/reference/copilot-usage-metrics/interpret-copilot-metrics)。