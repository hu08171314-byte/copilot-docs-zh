# 管理公司对 GitHub Copilot 的支出

了解如何跟踪支出、查看使用情况和优化许可证分发。

在企业中采用 GitHub Copilot 时，需要设置预算并跟踪支出，以确保推出是可持续的。
GitHub 提供计费工具，帮助你直观了解支出模式，使用预算控制来管理 AI credits 用量，在达到预算阈值时接收提醒，并优化许可证使用情况。

## 了解谁可以授予许可证

为了控制支出，请务必了解谁可以通过向用户授予许可证来影响你的账单。 这些人员在启用\*\*\*\* 的组织中具有GitHub Copilot角色。 组织所有者可以通过 GitHub UI 接收来自成员的访问权限请求。

我们建议你确定担任此角色的人员，并就你的公司分发许可证的策略与他们进行沟通。 例如，你可能有一项预算或有限的试点项目，或者你可能会通过内部网站来分发许可证。

有关详细信息，请参阅“[查看企业中的人员](/zh/enterprise-cloud@latest/admin/managing-accounts-and-repositories/managing-users-in-your-enterprise/viewing-people-in-your-enterprise#viewing-members)”。

## 管理 AI credits 的使用

每个 Copilot 许可证都包含 AI credits，可在整个企业范围内汇总使用。 当池耗尽时，额外使用量将按每 $0.01 USDAI credit 的标准收费，并受预算控制约束。

### 跟踪用法

若要跟踪 AI credits 使用情况，请在企业设置中导航到 **计费和许可** > **AI 使用情况** 。 可以按用户、模型、组织或成本中心筛选使用情况，并导出数据以供进一步分析。

### 通过预算控制使用量

可以在用户、成本中心和企业级设置预算，以控制 AI credits 如何使用。 有关预算控制工作原理的概述，请参阅 [基于使用情况的计费预算](/zh/copilot/concepts/billing-and-usage/organizations-and-enterprises/budgets)。 有关选择正确配置的指南，请参阅 [优化预算配置](/zh/copilot/tutorials/budgets/optimizing-your-budget-configuration)。

## 将支出映射到用户组

可以创建成本中心，以便将支出映射到各个业务部门或用户组。 成本中心使你能够跟踪与不同计划相关的成本，并将这些成本计入业务中的特定领域。

例如，如果你正在为 GitHub Copilot Enterprise 一组员工运行试点计划，则可能需要创建一个成本中心来跟踪他们的支出，并独立于公司的其余部分设置预算。

有关详细信息，请参阅“[大规模控制和跟踪成本](/zh/billing/tutorials/control-costs-at-scale)”。

## 防止超支

可以设置预算来控制 Copilot 多个级别的支出。

* **用户级预算**限制每个计费周期内单个用户可消耗的 AI credits 数量，包括来自共享池和额外用量的部分。
* **成本中心预算**和**企业支出限额**会在共享池耗尽后对按量计费费用封顶。

对创建的每个支出限制启用“在达到预算限制时停止使用”。 如果没有它，达到限制时会发送通知，但不会阻止继续使用，费用也会继续累积。

有关分步说明，请参阅 [设置预算以控制按流量计费的产品的支出](/zh/billing/how-tos/set-up-budgets)。

## 可视化支出趋势

可以通过查看特定时间范围内使用情况图 Copilot 来了解支出趋势。 使用量包括 Copilot 许可证的费用以及超出所含池的任何额外 AI credits 的费用。

有关更详细的见解，可以按计划类型 Copilot 对使用情况进行分组，企业可以按成本中心筛选结果。

1. 转到企业或组织帐户设置，然后单击“ **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-credit-card" aria-label="credit-card" role="img"><path d="M10.75 9a.75.75 0 0 0 0 1.5h1.5a.75.75 0 0 0 0-1.5h-1.5Z"></path><path d="M0 3.75C0 2.784.784 2 1.75 2h12.5c.966 0 1.75.784 1.75 1.75v8.5A1.75 1.75 0 0 1 14.25 14H1.75A1.75 1.75 0 0 1 0 12.25ZM14.5 6.5h-13v5.75c0 .138.112.25.25.25h12.5a.25.25 0 0 0 .25-.25Zm0-2.75a.25.25 0 0 0-.25-.25H1.75a.25.25 0 0 0-.25.25V5h13Z"></path></svg> 计费和许可**”。

2. 在左侧边栏中，单击**使用情况**。 企业用户请单击 **流量计费的使用情况**。

3. 在“计量使用”部分的搜索字段中，输入 `product:copilot`。 若要按成本中心进行筛选，请添加类似于 `cost_center:ce-pilot-group` 的查询。

4. 为了了解 Copilot Business 和 Copilot Enterprise 计划之间的支出差异，请选择 **“组：无”** 下拉菜单，然后单击 **“分组依据：SKU”**。

   ![“Usage”页面的屏幕截图。 折线图跟踪当前月份按 SKU 分组的 Copilot 支出情况。](/assets/images/help/copilot/track-spending.png)

5. 若要详细直观显示 AI credits 消耗量，请在“按流量计费”下的左侧边栏中单击 **“AI 使用情况**”。

6. 默认情况下，图表和表显示按模型分组的使用情况。 使用筛选器、“分组依据”和“时间范围”控件来显示您所需的数据。

   ![“AI 用法”页的屏幕截图。 折线图跟踪当前月份的 AI 使用情况，按模型分组。](/assets/images/help/copilot/track-spending-prs.png)

## 后续步骤

除了管理许可证上的支出，还必须确保有效使用许可证。 当你开始在公司推出 Copilot 时，你最初可能会看到低采用率。 有效的启用过程对于推动公司采用 Copilot 至关重要。 根据公司的需求和目标定制此过程，并对其进行设计，以帮助团队了解如何有效使用 Copilot 。

若要确保有效使用许可证，可以使用 API 识别非活动状态用户。 建议向这些用户发送一条消息，其中包含关于入门的建议和资源。 如果某个用户一直为非活动状态，你可以撤销其许可证，并将许可证分配给另一位用户。

如果您不确定如何最好地分发许可证，许多成功的案例表明，提供一个完全自助服务的模型，使GitHub 开发人员可以在无需批准的情况下获取许可证。 这样，人们就可以快速开始使用，并确保你将许可证提供给计划使用它们的人员。

有关详细指导，请参阅：

* [推动您的公司采用GitHub Copilot](/zh/copilot/tutorials/roll-out-at-scale/enable-developers/drive-adoption)
* [为 GitHub Copilot 许可证设置自助服务过程](/zh/copilot/tutorials/roll-out-at-scale/assign-licenses/set-up-self-serve-licenses)
* [提醒非活动用户使用其GitHub Copilot 许可证](/zh/copilot/tutorials/roll-out-at-scale/assign-licenses/remind-inactive-users)