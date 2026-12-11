# GitHub Copilot 席位分配

了解组织和企业中GitHub Copilot席位分配如何运作，包括计费、用户资格和分配管理。

本文介绍在组织和企业中，Copilot 的席位是如何分配的。

## 什么是 Copilot 座位？

\*\*
Copilot席位\*\*是授予唯一用户帐户的 Copilot 使用许可证。

每个用户都需要在组织或企业计划下分配一个席位，即使通过GitHub Enterprise Cloud访问时也不额外收费。

## 席位分配管理

拥有 Copilot 访问权限时，企业所有者将席位分配给各个成员、企业团队或整个组织。 这既适用于GitHub Enterprise Cloud，也适用于Copilot Standalone。 对于大规模部署，请为企业团队或组织分配席位，以便一次性为其所有成员分配席位。

借助Copilot Business，企业所有者可以直接将席位分配给单个用户或企业团队。

通过Copilot Business或Copilot，企业所有者可以为组织启用Copilot Enterprise。 然后，组织所有者为其成员分配席位。

为企业启用 Copilot 不会分配单个席位。 有关企业分配过程，请参阅 [为您的企业用户提供 GitHub Copilot](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-access/grant-access)。

如果你有有效的 Copilot Pro、Copilot Max 或 Copilot Business 计划，随后如果你通过 Copilot Enterprise、Copilot 或 Copilot 访问被分配了席位，你的个人 Copilot Pro+ 计划将被自动取消。 这包括通过 GitHub Enterprise Cloud 访问 Copilot，或作为 Copilot Standalone 访问。 你将收到个人计划当前计费周期剩余部分的按比例退款。 然后，可以根据公司设置的策略继续使用 Copilot 。

## 组织分配和计费规则

以下规则适用于通过组织分配的 Copilot Business 和 Copilot Enterprise 许可证。

组织所有者通过组织设置或通过 REST API 将席位分配给特定用户帐户。 请参阅 [为组织成员授予对GitHub Copilot的访问权限](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-access/grant-access)。

* **如果删除了所有已分配的席位，则取消组织的 Copilot 计划。**
* 如果单个用户从同一企业中的多个组织收到一个席位，则每个计费周期中仅针对该唯一用户向企业收费一次\*\*\*\*。 每月会从向该用户分配了 Copilot 的组织中随机选择一个，由其为该席位付费。
* **如果某个用户被分配了来自同一企业内不同组织的 Copilot Business 席位和 Copilot Enterprise 席位**，则仅对 Copilot Enterprise 席位计费。 自分配 Copilot Enterprise 座位之时起，按 Copilot Enterprise 费率收费。 用户将有权访问计划下 Copilot Enterprise 提供的所有特性和功能。
* **如果用户自动收到席位，因为它们已添加到具有 Copilot 访问权限的团队** （例如通过 SCIM 或团队同步），则 `copilot.cfb_seat_added` 审核日志事件会将操作归因于最初授予 Copilot 对该团队的访问权限的人员，而不是添加新团队成员的帐户。 成员身份变更本身会被正确归因于相应的 `team.add_member` 或 `org.add_member` 事件中的实际执行者。 请参阅 [查看 GitHub Copilot 的审核日志](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/review-audit-logs)。