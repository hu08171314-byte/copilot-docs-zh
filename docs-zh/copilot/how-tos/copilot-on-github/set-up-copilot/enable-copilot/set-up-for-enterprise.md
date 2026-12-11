# 为你的企业设置 GitHub Copilot

准备策略、支出控制以及在整个企业中推出 GitHub Copilot 所需的部署条件。

## 选择计费模式

在启用 Copilot 之前，请选择符合企业需求的计费模型。
Copilot Business 和 Copilot Enterprise 包含一定的使用额度，而面向符合条件企业的 Copilot 从首次使用起按计量用量计费。 请参阅“[GitHub Copilot计划](/zh/copilot/get-started/plans)”。

## 启用 GitHub Copilot

**企业所有者**可以设置Copilot并控制整个企业的访问权限。 激活取决于计划：

* 若要**Copilot访问权限**，企业必须与GitHub或 Microsoft 帐户团队合作。 在 [GitHub企业版和Copilot计费发生的变化](/zh/copilot/get-started/whats-changing-with-github-enterprise-and-copilot) 中检查资格和激活或转换选项。 请联系你的帐户团队激活新企业或将现有企业迁移到新状态。

* 对于 **在 GitHub.com 上的 Copilot Business 或 Copilot Enterprise**，如果通过信用卡或 PayPal 付款，可以 [在此处订阅](https://github.com/github-copilot/purchase?ref_product=copilot\&ref_type=purchase\&ref_style=button\&utm_source=reusable-subscribe-enterprise-doc-purchase\&utm_medium=docs\&utm_campaign=universe-2026)。

  即使是付费企业，Copilot Business 和 Copilot Enterprise 的自助注册功能也可能会逐步推出。 如果看到“Copilot 激活当前不可用于此企业”，请稍后重新查看。 当激活可供企业使用时，此通知将消失。

  > [!NOTE] 如果你当前正在试用 GitHub Enterprise Cloud，则必须转换为付费企业，然后才能购买 GitHub Copilot。

* 对于**Copilot Business或GHE.com使用任何其他付款方式，或在Copilot Enterprise**，请[联系GitHub的销售团队](https://github.com/enterprise/contact?ref_product=copilot\&ref_type=engagement\&ref_style=text\&utm_source=reusable-subscribe-enterprise-contact-sales\&utm_medium=docs\&utm_campaign=universe-2026)。

## 设置策略

你将使用企业策略来管理治理的两个方面：

* **可用性**：企业中提供了哪些 Copilot 功能、模型和 MCP 服务器？
* **控件**：哪些限制适用于这些功能？ 例如，是否排除某些文件或阻止与公共代码匹配的建议？

通常，企业所有者可以为整个企业设置每个策略，也可以“让组织决定”。 使用后一个选项时，用户将遵循他们获得 Copilot 许可证的组织的政策，或遵循“企业分配用户策略”设置中定义的默认策略。

若要管理策略，请参阅 [管理企业中 GitHub Copilot 的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies)。

## 设置支出控制

在用户开始使用 AI credits之前，请设置每用户预算和支出限制。 按用户预算限制总消耗量。 支出限制控制按流量计费的费用，这些费用在 Copilot Business 和 Copilot Enterprise 上的池耗尽后开始，或者具有 Copilot 访问权限时自首次使用起开始。

在“支出限制”中启用**达到预算上限时停止使用**，以强制执行这些限制。 请参阅“[预算控制入门](/zh/copilot/tutorials/budgets/getting-started-with-budget-controls)”。

默认为所有计费模型启用企业 AI 控件设置中的**AI credits付费使用**策略。 通过Copilot Standalone访问Copilot或将其用作GitHub Enterprise Cloud时，它必须对使用信用额度的功能保持启用状态，因为所有消耗信用额度的使用量都是付费使用。

## 配置网络

如果企业网络限制用户的流量，请将所需的 URL 添加到防火墙或代理的允许列表。 请参阅“[Copilot 允许列表参考](/zh/copilot/reference/copilot-allowlist-reference)”。

如果通过代理服务器路由流量，则可能需要要求用户在其环境中配置代理设置。 可能还需要在用户的计算机上安装自定义证书。 有关详细信息，请参阅“[GitHub Copilot 的网络设置](/zh/copilot/concepts/security-governance-and-network-settings/network-settings)”。

如果您的企业在GHE.com上，用户还需要配置其环境，以便从开发环境进行身份验证。 请参阅“[通过 GHE.com 上的帐户使用 GitHub Copilot](/zh/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom)”。

## 分配许可证

每个用户都需要一个分配的Copilot席位，即使访问权限没有增量费用。
GitHub Enterprise Cloud 和 Copilot 工作分配仍然分开。

为贵企业的计划选择分配路径：

* **Copilot 访问权限**：企业所有者为个人、企业团队或组织分配访问权限。 这适用于通过Copilot Standalone获得访问权限以及作为GitHub Enterprise Cloud的用户。
* **Copilot Business**：企业所有者可以直接将许可证分配给用户或企业团队。
* **通过组织使用 Copilot Business 或 Copilot Enterprise**：企业所有者启用组织，然后组织所有者将许可证分配给成员。 企业所有者为每个组织选择计划。

有关说明，请参阅“[为您的企业用户提供 GitHub Copilot](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-access/grant-access)”。

## 帮助开发人员入门

要求开发人员使用具有企业提供访问权限的帐户登录到其 IDE，然后完成其第一项任务。 他们可以关注 [在 IDE 中使用GitHub Copilot快速入门](/zh/copilot/get-started/quickstart-for-using-github-copilot-in-your-ide)。

## 查看使用情况和支出

推出后，至少每月检查 AI 使用情况仪表板：

* 将消费与您已批准的支出限额进行比较。
* 确定被封禁或需要不同预算的用户。
* 随着使用情况的变化，调整控制设置。

有关使用历史消耗优化预算的指导，请参阅 [优化预算配置](/zh/copilot/tutorials/budgets/optimizing-your-budget-configuration)。