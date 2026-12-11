# 使用 Copilot 使用情况指标跟踪许可证激活和初始使用情况

通过使用指标识别 GitHub Copilot 采纳信号和激活情况，并据此采取行动。

在企业中分配 Copilot 许可证后，可以使用 Copilot 使用情况指标仪表板和 API 来验证许可证是否处于活动状态并监视早期使用趋势。 这有助于评估你的推广是否触及正确的人群，并在采用速度低于预期的情况时迅速采取行动。

若要更广泛地了解采用情况，可以将仪表板见解与定性反馈相结合，例如短期调查或团队简报。

## 先决条件

若要访问 Copilot 使用情况指标，必须启用 **“Copilot 使用情况指标”** 策略：

* [管理企业中 GitHub Copilot 的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies#defining-policies-for-your-enterprise)
* [管理组织中GitHub Copilot的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies#enabling-copilot-features-and-models-in-your-organization)

## 步骤 1：访问使用情况指标仪表板

1. 导航到您的企业。 例如，从 GitHub.com 上的 [公司](https://github.com/settings/enterprises?ref_product=ghec\&ref_type=engagement\&ref_style=text) 页面。
2. 单击“见解”\*\*\*\* 选项卡。

仪表板显示来自开发人员 IDE 的聚合遥测数据，并且每天更新。 给定日期的数据在该日结束后的两个完整 UTC 日内可用。

## 步骤 2：跟踪许可证激活

使用“IDE 活动用户”和“IDE 每日活跃用户”图表确认开发人员已开始使用其分配的许可证。

| 指标         | 它告诉你什么                            | 如何行动                                                |
| :--------- | :-------------------------------- | :-------------------------------------------------- |
| IDE 活动用户   | 本日历月至少使用过一次 Copilot 的已获许可开发人员有多少？ | 与分配的许可证总数进行比较。 如果数字要低得多，请验证 IDE 配置或向团队传达激活步骤。       |
| IDE 每日活跃用户 | 每天有多少独立用户使用 Copilot。              | 在上线后的前两周关注是否存在上升趋势。 若呈现一条平直曲线，可能表明用户需要额外的启用支持或设置指导。 |
| IDE 每周活动用户 | 7 天滚动的活跃用户总数。                     | 使用此来跟踪一致性。 稳定或增加的 WAU 表示成功激活和重复使用。                  |

> [!NOTE]
> Copilot 使用情况指标主要反映受支持 IDE 中的活动。 服务器端遥测对客户端 IDE 遥测进行补充，以显示其他活动用户。 在 GitHub.com、GitHub Mobile、Copilot code review 或 Copilot CLI 上的 Copilot Chat 使用情况不包含在仪表板数据中。

## 步骤 3：识别早期采用信号

许可证激活后，应重点关注能够反映早期健康采用情况的指标。

| 信号         | 在仪表板中的位置      | 需要注意的事项                               |
| :--------- | :------------ | :------------------------------------ |
| 一致的 DAU 增长 | “IDE 每日活跃用户”图 | 第一个月每日用户稳步增长。                         |
| 功能多样性      | “每个聊天模式的请求数”图 | 尝试多种聊天模式（询问、编辑、计划、代理）的开发人员表现出好奇心和参与感。 |
| 初始代理使用情况   | “代理采用情况”卡片    | 即使在早期只有 5–10% 的代理采用率，也是一种积极的试验信号。     |

健康的早期采用通常表现为：首月内 60–80% 的已分配用户出现活动。

> [!TIP]
> 这些信号显示开发人员是否正在尝试 Copilot，但不显示该使用情况是否正在深化到代理驱动的工作流中。 要查看基于队列的采用深度视图，请参阅 [查看 Copilot 影响力仪表板](/zh/copilot/how-tos/administer-copilot/view-impact-dashboard)。

## 步骤 4：针对采用率有限的信号采取行动

如果指标显示采用有限，请尝试以下策略之一。

| 症状      | 可能的原因                         | 要做什么                         |
| :------ | :---------------------------- | :--------------------------- |
| 活动用户总数低 | 用户尚未激活许可证或在 IDE 中配置 Copilot 。 | 重新共享载入材料或运行简短的“激活检查”会话。      |
| 每日使用量恒定 | 开发人员尝试过 Copilot 一次，但未返回。      | 提供启用资源，例如 Copilot 提示或内部成功案例。 |
| 无代理使用情况 | Teams 可能并不了解 Copilot agent。   | 分享高级用例的示例，以鼓励探索。             |

还可以用于 Copilot Chat 帮助诊断问题。 例如：

```copilot copy prompt
What patterns might explain low adoption across some teams in the Copilot metrics export?
```

## 步骤 5：以编程方式跟踪激活

现在，你已经了解了可用的采用数据，以及这些数据如何反映你的推广进程，请考虑使用 API 来持续监视采用情况。

1. 使用 **企业使用情况终结点** 检索企业中所有组织的聚合数据。
2. 按`day`或`user_login`筛选导出以标识新激活的用户。
3. 比较 `user_initiated_interaction_count` 并 `code_acceptance_activity_count` 查看用户是否在许可证分配后积极参与。

## 步骤 6：导出用户级数据进行更深入的分析

在某些情况下，可能需要用户级活动数据进行更深入的分析或与内部 BI 工具集成。 在您想要分析长期趋势或将技术采用率与其他指标（例如生产力或赋能活动）进行关联时，数据导出最有用。

1. 在仪表板中，单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-download" aria-label="download" role="img"><path d="M2.75 14A1.75 1.75 0 0 1 1 12.25v-2.5a.75.75 0 0 1 1.5 0v2.5c0 .138.112.25.25.25h10.5a.25.25 0 0 0 .25-.25v-2.5a.75.75 0 0 1 1.5 0v2.5A1.75 1.75 0 0 1 13.25 14Z"></path><path d="M7.25 7.689V2a.75.75 0 0 1 1.5 0v5.689l1.97-1.969a.749.749 0 1 1 1.06 1.06l-3.25 3.25a.749.749 0 0 1-1.06 0L4.22 6.78a.749.749 0 1 1 1.06-1.06l1.97 1.969Z"></path></svg> 右上角的“导出 JSON** ”。
2. 下载 NDJSON 文件，并使用 [Copilot Chat](https://github.com/copilot?ref_product=copilot\&ref_type=engagement\&ref_style=text) 分析数据。 例如，询问：

   ```copilot copy prompt
    * Summarize which organizations show the largest increase in `loc_added_sum` this month.
    * Identify users with high `user_initiated_interaction_count` but low `code_acceptance_activity_count`.
   ```

## 延伸阅读

* [查看 Copilot 影响力仪表板](/zh/copilot/how-tos/administer-copilot/view-impact-dashboard)
* [提醒非活动用户使用其GitHub Copilot 许可证](/zh/copilot/tutorials/roll-out-at-scale/assign-licenses/remind-inactive-users)
* [推动您的公司采用GitHub Copilot](/zh/copilot/tutorials/roll-out-at-scale/enable-developers/drive-adoption)