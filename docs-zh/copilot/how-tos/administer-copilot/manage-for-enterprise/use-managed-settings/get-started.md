# 企业管理设置入门

配置企业托管设置，以集中控制 Copilot 企业中的客户端行为。

使用企业托管设置，可以集中定义和分发受 GitHub Copilot 支持客户端的配置设置。 这可确保每个人都在定义的护栏内工作，并可以选择为不同的团队专门设置。 例如，可以阻止代理执行敏感操作、安装批准的代理插件，或确保会话在沙盒中运行。

本指南将逐步介绍如何在 GitHub 上创建 `managed-settings.json` 文件、向用户部署这些设置，以及为企业团队覆盖特定设置。 作为低摩擦示例，我们将确保新对话在大多数用户的自动模型模式下启动，并覆盖特定企业团队的此设置。 此示例允许你测试托管设置部署，而不会对用户造成中断。

> [!NOTE] 如果你为 Copilot Business 使用专用企业，则还有额外的指南需要考虑。 请参阅“[在没有组织机构的情况下使用企业管理设置](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/copilot-business-only)”。

## 支持的客户端

支持以下客户端，但并非每个客户端都支持每个属性：

* Copilot CLI

* VS Code

* GitHub Copilot app

* Copilot in the cloud

* JetBrains IDEs

有关受支持密钥的完整参考，请参阅 [企业管理设置](/zh/copilot/reference/enterprise-administrators/enterprise-managed-settings)。

## 1.创建 `.github-private` 存储库

您可以将`.github-private`文件托管在企业内由指定组织拥有的`managed-settings.json`仓库中。 这样，您就可以将托管设置放在自定义代理配置文件旁边，并置于企业成员可查看的位置。

有关 **创建存储库并将其选择为企业客户端治理源**的说明，请参阅 [创建 \`.github-private\` 存储库](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-agents/create-github-private-repo)。

此存储库中的治理设置适用于从企业或其任何组织接收 Copilot 许可证的所有用户，无论用户是否有权访问 `.github-private` 该存储库或拥有该存储库的组织。 我们建议提供存储库内部可见性，以便企业成员可以查看治理设置，并将文件的编辑 `managed-settings.json` 限制为管理员和 AI 经理。

> [!TIP] 这称为“服务器托管”部署。 还有其他方法可向用户分发托管设置，包括移动设备管理（MDM）和本地文件传送。 有关详细信息，请参阅“[选择如何将企业管理的设置部署到用户](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/deploy-managed-settings)”。

## 2.创建 `managed-settings.json` 文件

在此示例中，我们使用一种非常简单的配置，可确保用户的对话以自动模式启动。 这意味着 Copilot 将从企业允许的模型自动为用户任务选择最佳模型，从而降低用户的速率限制问题。

1. 在 `.github-private` 仓库中，在 `copilot/managed-settings.json` 处创建一个文件。

2. 将配置添加到文件。 例如：

   ```json copy
   {
     "model": "auto"
   }
   ```

3. 将更改提交到默认分支。

在实际部署时，**请检查受支持的密钥及其在各客户端中的覆盖情况**。 请参阅“[企业管理设置](/zh/copilot/reference/enterprise-administrators/enterprise-managed-settings)”。

## 3. 为特定团队替代该设置

你可以针对企业团队替代 `managed-settings.json` 文件的受支持属性。 在此示例中，我们将为一个因专门工作需要固定使用特定模型的团队禁用自动模型默认设置。

完成本部分后， `.github-private` 存储库将具有以下结构：

* **`.github-private/`**
  * **`copilot/`**
    ***

`managed-settings.json`
\*\*: `{ "model": { "overridable": "auto" } }`
\* \*\*
`team-mappings.json`
\*\*: `{ "no-auto.json": ["special-team"] }`
\* **`teams/`**
\* \*\*
`no-auto.json`
\*\*: `{ "model": "unmanaged" }`

### 步骤

1. 创建包含不应接收自动模式默认值的用户的企业团队。 在此示例中，我们将其称为 `special-team`。 请参阅“[创建企业团队](/zh/enterprise-cloud@latest/admin/managing-accounts-and-repositories/managing-users-in-your-enterprise/create-enterprise-teams)”。

2. 在 `copilot/managed-settings.json` 文件中，使用 `{ "overridable": VALUE }` 语法将该键标记为可被重写。 当团队文件不为给定键声明其他值时，这是 `VALUE` 默认值。

   例如，我们将使 `model` 企业团队可替代，为 `auto` 其他人保留默认值：

   ```json copy
   {
     "model": { "overridable": "auto" }
   }
   ```

3. 在您的 `.github-private` 仓库中，在 `copilot/teams/` 下为企业团队创建一个专用设置文件。 例如： `copilot/teams/no-auto.json`。

   在此文件中，添加提供可重写属性值的配置。

   以下示例删除自动模型模式上的控件。 其他所有内容仍受文件 `managed-settings.json` 控制。

   ```json copy
   {
     "model": "unmanaged"
   }
   ```

4. 在存储库`copilot/team-mappings.json`中创建 `.github-private` 。 在此文件中，将企业团队的名称映射到其特殊配置文件。 键是设置文件名，值是由团队短标识（slug）组成的数组，因此你可以将同一个文件应用于多个团队。

   ```json copy
   {
     "no-auto.json": ["special-team"]
   }
   ```

5. 提交更改并将其推送到默认分支。

稍后，可以为其他密钥和其他团队添加不同的替代项。
**有关更完整的示例**，请参阅 [为企业团队覆盖企业托管设置](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/override-settings-for-teams)。

## 4.验证并检查设置

验证基于存储库的设置，然后确认支持的客户端是否收到预期的配置。

### 验证由服务器管理的设置

对于服务器管理的部署， GitHub 会自动验证所选 `.github-private` 存储库中的设置。 验证程序检查以下文件：

* `copilot/managed-settings.json`
* `copilot/team-mappings.json`
* 被 `copilot/team-mappings.json` 引用的 `copilot/teams/` 中的任何文件

查看配置问题：

1. 导航到您的企业。 例如，从 GitHub.com 上的 [公司](https://github.com/settings/enterprises?ref_product=ghec\&ref_type=engagement\&ref_style=text) 页面。
2. 在页面顶部，单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg> AI 控件**。
3. 在 **“代理**”选项卡上，找到“Copilot设置验证”部分。
4. 查看错误和警告。 每个问题都标识受影响的文件和 JSON 路径。
5. 若要修复问题，请更新受影响的文件，并将更改提交到存储库的默认分支 `.github-private` 。 然后重新加载 **“代理”** 页以检查更新的配置。

如果验证程序找不到问题，则不会显示“Copilot设置验证”部分。 如果验证暂时不可用，则现有设置将继续应用。 稍后重新加载 **“代理** ”页以再次检查。

### 检查客户端上的设置

检查是否存在验证问题后，确认你的设置已对用户生效，并已针对特定团队进行覆盖。 在此示例中，新对话应以自动模式开始，供企业中的大多数 Copilot 用户使用。 对于 `special-team` 企业团队的成员，新对话不应以自动模式开始。

对于服务器管理的部署，支持的客户端上的用户将在大约一小时内看到指定的设置。 这包括 `copilot/managed-settings.json`、`copilot/team-mappings.json` 以及 `copilot/teams/` 中的文件。 重启客户端或再次登录会触发即时刷新。

如果用户看不到这些设置，请确保他们已通过您的企业或其下属某个组织获得对 Copilot 的访问权限。 如果用户从多个计费实体收到许可证，请确保他们在 [个人 Copilot 设置](https://github.com/settings/copilot/features)的“按使用情况计费”下拉列表中选择了你的企业。

对于由 MDM 管理的部署，客户端每小时检查一次是否有策略更新。 对于基于文件的部署，请重启客户端以加载更新的文件。 无论其 Copilot 许可证来自何处，这些部署方法都适用于计算机上安装了设置的所有用户。

## 后续步骤

现在，您已经创建了一个简单的托管设置，可以：

* 向文件添加其他治理属性。 请参阅“[企业管理设置](/zh/copilot/reference/enterprise-administrators/enterprise-managed-settings)”。
* 确定是否通过其他方法将设置部署到用户。 请参阅“[选择如何将企业管理的设置部署到用户](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/deploy-managed-settings)”。