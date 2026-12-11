# 关于 Copilot Business 的企业帐户

企业账户使你只能管理 Copilot Business 许可证，而不占用 GitHub Enterprise Cloud 许可证。

## 我的企业如何仅使用 GitHub Copilot ？

若要使用 GitHub Copilot，用户必须在具有 GitHub 许可证的 Copilot 上对帐户进行身份验证。 如果用户是你管理的组织或企业的成员，则可以通过 Copilot Business 订阅向用户分配许可证。

如果尚未通过组织或企业管理用户，可以专门创建用于分配 Copilot Business 许可证的企业帐户。 这样，就可以访问与标识提供者的企业级集成，以便进行身份验证和预配，而无需支付 GitHub Enterprise 许可证费用。

无需特殊类型的企业帐户即可执行此操作。 在任何企业帐户中，不属于组织的成员通常不会使用 GitHub Enterprise Cloud 许可证，但可以将其添加到企业团队，并直接从企业分配 Copilot 许可证。 请参阅“[企业中角色的能力](/zh/enterprise-cloud@latest/admin/managing-accounts-and-repositories/managing-roles-in-your-enterprise/abilities-of-roles#unaffiliated-users)”。

这意味着，对于没有组织的企业，你只需为 Copilot Business 付费。 一旦用户加入组织，该用户就会使用 GitHub Enterprise Cloud 许可证。 如果企业已包含组织，则其成员已使用许可证，即使没有添加其他人也是如此。 请参阅“[在组织中使用许可证的人员](/zh/billing/reference/github-license-users#organizations-on-github-enterprise-cloud)”。

> [!NOTE]
> GitHub 不再为 Copilot Business 提供一种特殊类型的企业账户。 在没有组织的情况下，可以在标准企业帐户中实现相同的结果。

## 如何管理用户的访问权限？

创建企业帐户时，可以选择企业成员是使用其个人 GitHub 帐户进行身份验证，还是使用将从外部标识管理系统创建和管理的新帐户进行身份验证。 将用户添加到企业和管理许可证分配的方式将取决于你选择的方式。

### 个人帐户

* 你将通过向其个人\*\*\*\* 帐户发送GitHub，将用户添加到企业。
* （可选）你将在企业 **中创建团队** 来缩放许可证管理。 您可以在 GitHub 或通过 REST API 管理团队的成员身份。
* 你将向用户和团队 **分配许可证** 。
* 当用户收到许可证时，他们可以**从其开发环境**GitHub\*\*\*\* 并获取访问权限Copilot。
* 你可以选择配置 **SAML 单一登录** (SSO)，这样用户除了个人帐户外，还必须向外部标识系统进行身份验证。

### Enterprise Managed Users

* 你将通过使用 SCIM 从身份提供程序（IdP）**配置 托管用户帐户** 来向企业添加用户。
* 你将在企业 **中创建团队** 来管理哪些用户会收到 Copilot Business 许可证。 可以从 IdP、在 GitHub 上或通过 REST API 管理团队成员资格。
* 当用户收到许可证时，他们可以使用**单一登录**从GitHub向帐户\*\*\*\* 进行身份验证并获取其访问权限Copilot。

## 入门

若要开始操作，请参阅 [仅为 GitHub Copilot Business 设置企业](/zh/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-a-dedicated-enterprise-for-copilot-business)。