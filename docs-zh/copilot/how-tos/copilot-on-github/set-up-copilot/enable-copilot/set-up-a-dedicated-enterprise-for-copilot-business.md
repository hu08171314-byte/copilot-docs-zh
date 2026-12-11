# 仅为 GitHub Copilot Business 设置企业

使用企业帐户管理 Copilot Business 许可证，而无需使用 GitHub Enterprise Cloud 许可证。

在开始之前，请参阅 [关于 Copilot Business 的企业帐户](/zh/copilot/concepts/enterprise/about-enterprise-accounts-for-copilot-business)，了解如何在不使用GitHub Enterprise Cloud许可证的情况下使用Copilot Business标准企业帐户。

## 创建企业帐户

如果要通过信用卡或PayPal付款，可以创建企业帐户并自行购买 Copilot Business 。

> [!NOTE] 对于其他付款方式，请联系 [GitHub销售团队](https://github.com/enterprise/contact?ref_product=copilot\&ref_type=engagement\&ref_style=text\&utm_source=setting-up-enterprise-business-article-contact-sales-cta\&utm_medium=docs\&utm_campaign=universe-2026) 并请求已启用的企业帐户 Copilot 。

1. 开始试用 GitHub Enterprise Cloud。

<a href="https://github.com/account/enterprises/new?ref_product=ghec&ref_type=trial&ref_style=button&ref_plan=enterprise&utm_source=set-up-enterprise-business-article-enterprise-account-trial&utm_medium=docs&utm_campaign=universe-2026" target="_blank" class="btn btn-primary mt-3 mr-3 no-underline">
<span>设置试用版 GitHub Enterprise Cloud</span><svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-link-external" aria-label="link external icon" role="img"><path d="M3.75 2h3.5a.75.75 0 0 1 0 1.5h-3.5a.25.25 0 0 0-.25.25v8.5c0 .138.112.25.25.25h8.5a.25.25 0 0 0 .25-.25v-3.5a.75.75 0 0 1 1.5 0v3.5A1.75 1.75 0 0 1 12.25 14h-8.5A1.75 1.75 0 0 1 2 12.25v-8.5C2 2.784 2.784 2 3.75 2Zm6.854-1h4.146a.25.25 0 0 1 .25.25v4.146a.25.25 0 0 1-.427.177L13.03 4.03 9.28 7.78a.751.751 0 0 1-1.042-.018.751.751 0 0 1-.018-1.042l3.75-3.75-1.543-1.543A.25.25 0 0 1 10.604 1Z"></path></svg></a>

1. 立即结束试用版，并添加信用卡或PayPal作为付款方式。 之所以需要这样做，是因为试用企业无法注册Copilot Business。 但是，使用本文中所述的设置，即使试用期结束 **，也不会为**GitHub Enterprise Cloud许可证付费。

## 将用户添加到您的企业

拥有企业帐户后，添加将接收 Copilot Business 许可证的人员。 添加用户的方式取决于你的企业类型：直接邀请个人帐户加入企业，或通过 SCIM 从你的标识提供者 (IdP) 预配 托管用户帐户。 有关详细步骤，请参阅 [将用户添加到您的企业中](/zh/enterprise-cloud@latest/admin/managing-accounts-and-repositories/managing-users-in-your-enterprise/add-users)。

将用户**直接添加到企业中**，使其保持未关联状态。 将用户添加到组织会分配 GitHub Enterprise 许可证，而将用户直接添加到企业会使您的配置仅限于 Copilot Business。

预配的托管用户会自动显示在企业 **的人员** 列表中。 然后，可以将许可证直接分配给 Copilot Business 这些用户或与 IdP 同步的企业团队。

## 创建企业团队（可选）

通过创建企业团队将用户分组以缩放许可证分配。 非关联用户可以是企业团队的成员，因此无需创建组织即可将许可证分配给 Copilot Business 整个团队。 请参阅“[创建企业团队](/zh/enterprise-cloud@latest/admin/managing-accounts-and-repositories/managing-users-in-your-enterprise/create-enterprise-teams)”。

## 为企业启用Copilot

企业所有者必须购买 Copilot Business 计划，以便你可以开始向用户分配许可证。

如果您使用信用卡或 PayPal 付款，您可以[自行订阅Copilot Business](https://github.com/github-copilot/purchase?ref_product=copilot\&ref_type=purchase\&ref_style=button\&ref_plan=business\&utm_source=set-up-enterprise-business-article-business-cta\&utm_medium=docs\&utm_campaign=universe-2026)。

对于其他付款方式， [请联系 GitHub销售团队](https://github.com/enterprise/contact?ref_product=copilot\&ref_type=engagement\&ref_style=text\&utm_source=set-up-enterprise-business-article-contact-enterprise-sales\&utm_medium=docs\&utm_campaign=universe-2026)。

## 分配 Copilot 许可证

通过向用户或企业团队分配Copilot许可证，授予他们Copilot Business的访问权限。

有关详细步骤，请参阅 [为您的企业用户提供 GitHub Copilot](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-access/grant-access#assigning-seats-directly)。

## 管理企业中对 Copilot 的使用

分配许可证后，可以集中管理成员如何使用 Copilot：

* **策略**。 使用 AI 控件中的策略控制功能可用性。
* **企业管理设置**。 从集中定义的源分发客户端治理和扩展性配置。 例如，可以禁用绕过模式、限制插件，并为新对话设置默认模型。 请参阅“[企业管理设置入门](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/get-started)”。

若要使用由服务器管理的设置，您需要有组织和 `.github-private` 存储库，而创建它们的用户需要具有 GitHub Enterprise 许可证。 或者，无需创建组织即可通过 MDM 或基于文件的部署部署部署托管设置。

## 如果您的企业中已经包含一个组织

如果你只需要 Copilot Business，但你的企业中已经有一个组织，那么你正在占用 GitHub Enterprise Cloud 许可证，并将为此付费。

### 步骤 1：检查未关联用户策略

如果企业使用个人账户，且非关联用户策略设置为移除用户，则无法再访问任何组织的用户将被移出企业，并失去企业授予的所有权限和许可证，包括 Copilot 许可证。 企业所有者和计费经理不受此策略的影响。 在删除任何组织之前，请确保此策略设置为“ **保留在企业中**”。 请参阅“[使用独立用户策略控制用户登出](/zh/enterprise-cloud@latest/admin/enforcing-policies/enforcing-policies-for-your-enterprise/control-offboarding)”。

### 步骤 2：删除组织

> [!IMPORTANT]
> 在采取操作之前，请确保查阅链接的文档中有关移除或删除组织所产生影响的说明。

* 如果您的企业使用个人账户，请将该组织从您的企业中移除。 请参阅“[从你的企业中移除组织](/zh/enterprise-cloud@latest/admin/managing-accounts-and-repositories/managing-organizations-in-your-enterprise/removing-organizations-from-your-enterprise)”。
* 如果使用 Enterprise Managed Users，可以删除组织。 请参阅“[删除组织帐户](/zh/organizations/managing-organization-settings/deleting-an-organization-account)”。

如果无法移除或删除，则可以通过移除该组织中的大多数成员来减少许可证占用。 但是，至少需要保留一个组织所有者，一些非成员可能会继续使用许可证。 请参阅“[在组织中使用许可证的人员](/zh/billing/reference/github-license-users#organizations-on-github-enterprise-cloud)”。

### 步骤 3：确认您的成员彼此没有关联

在企业的 **“人员** ”页面上，确认需要 Copilot Business 的人员仍在企业中，现在被列为非关联用户，并且他们仍持有其 Copilot 许可证。

### 步骤 4：更新许可证计数

根据计费方式，减少许可证消耗可能不会自行减少帐单。

* **基于使用情况的许可证计费**：无需执行任何操作。 系统将按你使用的许可证数量收费。 若要监视支出，可以设置预算和警报。 请参阅“[设置预算以控制按流量计费的产品的支出](/zh/billing/how-tos/set-up-budgets)”。
* **批量许可计费**：您必须自行减少付费许可证数量。 请参阅“[管理组织或企业的用户许可证](/zh/billing/how-tos/manage-plan-and-licenses/manage-user-licenses#self-serve-customers-with-volume-licenses)”。
* **发票结算**：请在[GitHub 的销售团队](https://github.com/enterprise/contact)联系您的客户经理。

如果你已被收取你并不打算使用的 GitHub Enterprise Cloud 许可证费用，请联系 通过[GitHub 支持门户](https://support.github.com)或联系您的站点管理员。

## 后续步骤

帮助开发人员开始使用 Copilot 并衡量其影响。 请参阅“[推动您的公司采用GitHub Copilot](/zh/copilot/tutorials/roll-out-at-scale/enable-developers/drive-adoption)”。