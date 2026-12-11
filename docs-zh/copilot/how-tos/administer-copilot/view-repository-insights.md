# 查看仓库洞察

使用存储库见解了解团队如何根据 Copilot code review 反馈采取行动，并确定改进评审做法的机会。

在决定如何改进团队的评审过程时，请使用存储库见解查看 Copilot code review 在哪些方面缺少覆盖，以及开发人员会采纳哪些反馈。 它将评审结果与拉取请求活动一起，因此你可以将其与吞吐量和合并时间一起考虑。

使用此概述可以确定应在何处调查未处理的反馈、扩大评审覆盖范围或调整评审做法。 这些信号支持这些决策，但不证明代码无缺陷或 Copilot 导致改进。

## Prerequisites

<!-- Confirm before publication with the PM/privacy reviewers: Confirm subscription eligibility and rollout restrictions. -->

存储库见解适用于组织所拥有的存储库。 需要对存储库具有读取访问权限。

仅当组织同时启用Copilot使用情况指标策略和Copilot code review策略时，才会显示该Copilot code review部分。 “ **拉取请求** ”部分对可以查看页面的任何人可见。

有关启用这些策略的信息，请参阅 [管理组织中GitHub Copilot的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies)。

## 访问“仓库洞察”

<!-- Confirm before publication in a feature-enabled repository: The page heading "Repository insights" and section headings "Pull requests" and "Copilot code review" follow the prototype descriptions. Verify the final headings, stale-data indication, and page-level waiting state. -->

1. 在 GitHub 上，导航到存储库的主页面。
2. 在存储库名称下，单击“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-graph" aria-label="graph" role="img"><path d="M1.5 1.75V13.5h13.75a.75.75 0 0 1 0 1.5H.75a.75.75 0 0 1-.75-.75V1.75a.75.75 0 0 1 1.5 0Zm14.28 2.53-5.25 5.25a.75.75 0 0 1-1.06 0L7 7.06 4.28 9.78a.751.751 0 0 1-1.042-.018.751.751 0 0 1-.018-1.042l3.25-3.25a.75.75 0 0 1 1.06 0L10 7.94l4.72-4.72a.751.751 0 0 1 1.042.018.751.751 0 0 1 .018 1.042Z"></path></svg> Insights”选项卡\*\*\*\*。

   ![存储库的主页的屏幕截图。 在水平导航栏中，以橙色框出了标有图形图标和“见解”的选项卡。](/assets/images/help/repository/repo-nav-insights-tab.png)
3. 在 **“存储库见解”** 页上，查看 **“拉取请求”** 部分，了解活动和合并时间相关信息，然后查看 **Copilot code review** 部分，了解反馈结果。

每周报告期涵盖截至最新完整发布日的七个日历日。 检查页面上显示的日期。 如果最新数据比预期更旧，页面将指示数据已延迟。

如果看到“等待数据”，请等待几天，数据才会可用。 此状态并不意味着存储库没有活动。 每月 address-rate 趋势具有单独的报告周期，并且历史记录可能更少。

有关指标定义、报告限制和有关选择后续操作的指导，请参阅 [存储库见解指标](/zh/copilot/reference/copilot-usage-metrics/repository-insights-metrics)。