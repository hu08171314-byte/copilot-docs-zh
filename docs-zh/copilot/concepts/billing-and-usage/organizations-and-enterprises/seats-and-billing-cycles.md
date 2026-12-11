# 组织和企业的 GitHub Copilot 席位和计费周期

了解 Copilot 的席位和计费周期。

## 可用计划

组织和企业通过已分配的许可证席位提供 Copilot 。 每用户访问费用和包含的用量取决于所选计划：

* **Copilot Business**每位用户每月$19 USD，包括1,900AI credits每位用户，并可访问丰富的模型目录。
* **Copilot Enterprise**在$39 USD每个用户的每月，包括3,900AI credits每个用户（GitHub Enterprise Cloud仅限），以及对新模型和功能的优先级访问。
* **Copilot访问权限**，符合条件的企业可通过GitHub Enterprise Cloud以 0 美元增量费用向已获许可的用户提供，或者在没有Copilot Standalone许可证的情况下，作为GitHub Enterprise Cloud按每位用户每月$10 USD收费。 此计划不包括使用额度。

有关模型的适用条件和比较，请参阅 [GitHub企业版和Copilot计费发生的变化](/zh/copilot/get-started/whats-changing-with-github-enterprise-and-copilot)。

符合数据驻留和 FedRAMP 标准的 Copilot 请求，模型计费倍率上浮 10%。 请参阅“[拥有数据驻留权的GitHub Copilot](/zh/enterprise-cloud@latest/admin/data-residency/github-copilot-with-data-residency#pricing-changes)”。

## GitHub AI Credits

按流量计费的使用情况以 AI credits 计量。 在 Copilot Business 和 Copilot Enterprise，每个许可证为共享池提供额度，并且超出池的使用情况单独计费。 在 Copilot 访问计划下，按量计费的用量从首次使用起计费。

内联代码完成和 next edit suggestions 不消耗额度，且仍然不限量，包括在用户拥有 0 美元预算或达到强制支出限制时。

有关 AI credits 的工作原理的完整说明，包括池化、其他用法以及额度用完时会发生什么，请参阅 [组织和企业的基于使用情况的计费](/zh/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing)。

## 席位分配

Copilot授权席位是一个用户的许可证。 即使访问权限没有增量费用，也仍需要进行指派。

通过 Copilot 访问或 Copilot Business，企业所有者可以直接将许可席位分配给个人或企业团队。 分配的团队的每个成员都会获得一个席位许可。

组织范围的分配因计划不同而有所差异。 通过 Copilot 访问权限，企业所有者可以将许可证席位分配给组织的所有成员。 通过使用Copilot Enterprise或Copilot Business，企业所有者为组织启用Copilot，然后组织所有者为其成员分配席位。

通过组织在 Copilot Business 或 Copilot Enterprise
分配的许可证，在同一企业中拥有来自多个组织席位的用户仅计费一次。 选择一个组织并为该用户席位计费。 若要标识它，请请求详细的使用情况报告并引用该 `organization` 列。 请参阅“[账单报告参考资料](/zh/billing/reference/billing-reports)”。

有关作业说明，请参阅 [为您的企业用户提供 GitHub Copilot](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-access/grant-access) 或 [为组织成员授予对GitHub Copilot的访问权限](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-access/grant-access)。

## 计费周期

可以在计费周期内添加或删除席位。 对计费和访问权限的影响取决于你的套餐和所采取的操作。

### Copilot 通过 GitHub Enterprise Cloud 或作为 Copilot Standalone 访问

通过 **移除访问权限** 删除成员席位后，其访问权限将保留到计费周期结束。 失去基础GitHub Enterprise Cloud许可证或离开企业都会立即失去访问权限。 有关每个更改的计费效果，请参阅 [对 GitHub Copilot 许可证进行更改](/zh/copilot/reference/copilot-billing/license-changes#copilot-access)。

### Copilot Business 和 Copilot Enterprise

计费用户数量在每个计费周期末按照已分配的 GitHub Copilot 席位数量来计算。 可以在计费周期内随时添加或删除席位。

当您添加席位时，这些新增席位在当前计费周期的剩余时间内将按比例收费。 为席位包含的 AI credits 也可能按比例分摊。 如果通过信用卡或PayPal付款，则需要提前支付按比例计算的金额，以覆盖当前计费周期剩余部分的席位。

前期按比例计费可能会进行取整。 在当前计费周期结束、完成计费时，系统将收取任何剩余余额，每购买一个席位，该余额可能低至 0.01 美元。 在发票上，此调整可能显示为“GitHub Copilot 使用情况”，并与任何其他使用费一同列出。

删除席位时，这些席位的计费将持续到当前计费周期结束。

> [!IMPORTANT]
> 被暂停或从您的组织或企业中移除的用户将立即失去对 Copilot 的访问权限，但其席位仍会计费至当前计费周期结束。

有关详细信息，请参阅“[对 GitHub Copilot 许可证进行更改](/zh/copilot/reference/copilot-billing/license-changes)”。

#### 信用卡或PayPal付款日期

如果通过信用卡或PayPal付款，将按以下时间收费：

* 在每个日历月开始时，适用于所有已分配 GitHub Copilot 的许可证
* 在计费周期开始时，对于上一个周期中超出您套餐包含额度的任何使用情况
* 每当需要付费才能继续使用 AI credits
* 每当您在计费周期内购买额外许可证时

你将在每次付款时收到收据和发票，你可以在“付款历史记录”页面上查看该收据和发票。

## 管理成本

可以使用 AI credits 用户、成本中心和企业级的预算控制来控制支出。 有关预算控制工作原理的概述，请参阅 [基于使用情况的计费预算](/zh/copilot/concepts/billing-and-usage/organizations-and-enterprises/budgets)。 有关选择配置的指导，请参阅 [优化预算配置](/zh/copilot/tutorials/budgets/optimizing-your-budget-configuration)。

## Reference

有关计费选项的详细参考信息以及计费周期内更改的影响，请参阅 [GitHub Copilot 账单](/zh/copilot/reference/copilot-billing)。