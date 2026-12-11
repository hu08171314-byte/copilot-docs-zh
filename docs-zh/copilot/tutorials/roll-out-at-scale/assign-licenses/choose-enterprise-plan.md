# 选择您的企业的 GitHub Copilot 计划

比较企业访问费用、使用限额和功能，以选择适合您部署的 Copilot 计划。

## Introduction

GitHub Copilot 计划允许企业向用户授予访问权限，并使用策略和审核日志满足安全要求。 若要选择计划，请将访问成本和预期使用情况与公司所需的功能进行比较。

若要确定哪个计划适合你的公司，请执行以下操作：

1. 定义希望通过 Copilot 推出实现的总体目标。 考虑下游目标（例如减少安全债务），而不是早期的成功指标（例如开发人员满意度或功能采用率）。
2. 使用下面的选项比较计划功能、访问费用以及包含的 AI credits。
3. 根据用户数和预期消耗估算每月总成本，然后选择支持目标的计划和支出控制。

## 计划和 AI credits

这些计划因访问和按流量计费的方式而异：

* **Copilot Business**（每位用户每月 $19 USD）：包含每位用户 1,900AI credits，以及 IDE 和 Copilot 中的大多数 GitHub 功能。
* **Copilot Enterprise**（每位用户每月 $39 USD）：每位用户包含 3,900AI credits，通常还可提前使用新功能和模型。
* **Copilot 访问权限**（仅限符合条件的企业）：提供与 Copilot Enterprise 相同的功能和模型适用资格，受管理员策略和支出控制约束。 对于已获许可的用户，通过 GitHub Enterprise Cloud 增购访问权限的费用为 0 美元；对于没有 GitHub Enterprise Cloud 许可证的用户，作为 Copilot Standalone 时，费用为每位用户每月 $10 USD。 这两个选项都不包括抵扣额度，因此按量计费从首次使用起开始收费。

若要检查是否有资格访问 Copilot，请参阅 [GitHub企业版和Copilot计费发生的变化](/zh/copilot/get-started/whats-changing-with-github-enterprise-and-copilot)。

Copilot Enterprise企业帐户Copilot Business所有者可以为每个组织选择一个计划。 可以在其功能最能发挥作用的组织中试点 Copilot Enterprise 或启用它。

AI credits 被按流量计费的功能和模型（包括 AI 代理）使用。 对于包含配额的计划，额度将在整个企业中共用，因此使用量较高的用户可以使用使用量较低的用户未使用的部分。 默认情况下，使用量可能会超出该池，并产生额外费用。 在每个套餐中，预算控制使你可以控制消耗和按流量计费的支出。 请参阅“[组织和企业的基于使用情况的计费](/zh/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing)”。

## 如何 Copilot Enterprise 支持业务目标？

下表显示了公司可能为 Copilot 推出设定的目标示例，以及如何 AI credits 和其他 Copilot Enterprise 功能可帮助你实现这些目标。

Copilot访问计划提供相同的功能使用资格，但所有额度消耗都按用量计费，而不是从包含的额度池中扣减。

| 目标                   | 要解决的问题                                                     | 如何 Copilot Enterprise 帮助                                                                   |
| -------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| **减少积压工作 (backlog)** | 团队可能无法处理开发过程中出现的积压工作 (backlog) 议题或非必要议题。 这可能导致功能质量逐渐下降。    | 随着纳入更多 AI credits，用户可以将更多问题分配给 **Copilot cloud agent**，后者可在后台完成修复缺陷或添加功能增强等任务。             |
| **加速处理拉取请求**         | 在合并拉取请求时，团队通常会因审查周期冗长而遇到延迟。 这可能会导致开发过程中出现瓶颈，并降低功能的交付和改进速度。 | 拥有更多包含的 AI credits 后，用户可以从 **Copilot code review** 获得更多关于拉取请求的审阅，通常能在人工审阅者介入之前标记出错误或可能的改进。 |
| **减少技术债务**           | 低效代码或可读性差的代码可能会随着时间推移而累积，使团队成员更难熟悉和了解代码的新领域。               | 通过更多包含 AI credits 和访问最新模型，用户可以在其 IDE 中使用代理模式重构代码，从而选择更适合复杂重构等任务的 **上下文意识** 更高的模型。          |

## Copilot Enterprise 是最具成本效益的选择吗？

我们建议将AI credits计划中包含的Copilot Business视为基准，而非上限。 使用代理式工作流（包括代理模式、Copilot cloud agent 和 Copilot code review 等功能）的开发人员，很可能会超出所含额度。

如果你的公司从代理工作流中获得价值，你可能希望向开发人员提供更多 AI credits 的可用内容。 根据使用模式，最具成本效益的方法要么是将用户升级到 Copilot Enterprise，要么是在实施适当预算控制的情况下，允许超出所含额度的额外使用。

如果你的企业有资格获得 Copilot 访问权限，则还要将其访问权限和按流量计费的使用成本与你当前计划的总成本进行比较。 包括当前由您的资源池涵盖的使用量，而不仅仅是超额费用。

若要查看企业的使用情况，请参阅企业计费设置中的 AI 使用情况仪表板。 有关管理支出的指导，请参阅 [优化预算配置](/zh/copilot/tutorials/budgets/optimizing-your-budget-configuration)。