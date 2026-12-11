# 对 GitHub Copilot CLI 进行身份验证

进行身份验证 Copilot CLI ，以便可以直接从命令行使用 Copilot 。

## 关于身份验证

GitHub如果使用自己的 LLM 提供程序 API 密钥（BYOK），或者使用 Microsoft Entra 帐户登录，则不需要进行身份验证。

任何其他 GitHub Copilot CLI 用法都需要身份验证。

需要身份验证时， Copilot CLI 支持多种方法。 使用的方法取决于是以交互方式工作，还是在自动化环境中工作。

* **OAuth**：用于交互式使用的默认和建议方法。 有两种 OAuth 流程。 浏览器（Web）流程会打开您的浏览器，以授权登录，并通过本地回环回调完成登录。 设备代码流会显示一个一次性代码，您需要在浏览器中输入该代码。 在本地桌面环境中默认使用浏览器流程，而在已知的远程或无头环境（包括 SSH、GitHub Codespaces开发容器和 CI）中，则默认使用设备代码流程。 请参阅 [使用 OAuth 进行身份验证](#authenticating-with-oauth)。
* **环境变量**：建议用于 CI/CD 管道、容器和非交互式环境。 将受支持的令牌设置为环境变量（`COPILOT_GITHUB_TOKEN`或`GH_TOKEN``GITHUB_TOKEN`），CLI 会自动使用它而不提示。 请参阅 [使用环境变量进行身份验证](#authenticating-with-environment-variables)。
* **GitHub CLI 回退**：如果你已安装并认证GitHub CLI（`gh`，注意：是`gh` CLI，而不是`copilot`），Copilot CLI可以自动使用其令牌。 这是最低优先级的方法，仅在未找到其他凭据时激活。 请参阅[GitHub CLI的身份验证](#authenticating-with-github-cli)。

进行身份验证后，Copilot CLI 会记住您的登录信息，并自动为所有 Copilot API 请求使用令牌。 可以使用多个帐户登录，CLI 将记住上次使用的帐户。 令牌生存期和过期时间取决于如何在帐户或组织设置上创建令牌。

## 使用Copilot CLI而不使用GitHub身份验证

如果使用以下任一方式发出 AI 模型请求，GitHub **则不需要**身份验证：

* **你自己的 LLM 提供程序 API 密钥（BYOK）**： Copilot CLI 无需 GitHub 帐户或令牌即可直接连接到配置的提供程序。
* **Microsoft Entra帐户**：如果Microsoft Entra租户使用 OpenID Connect（OIDC）进行连接GitHubEnterprise Managed Users，则可以使用Microsoft Entra帐户登录Windows或 macOS。 如果该Microsoft Entra用户存在智能 Microsoft 365 Copilot 副驾驶®许可证，模型请求可以转到智能 Microsoft 365 Copilot 副驾驶®。 请参阅[使用Microsoft Entra进行身份验证](#authenticating-with-microsoft-entra)。

但是，如果没有 GitHub 身份验证，则 **以下功能不可用**：

* `/delegate`：需要 Copilot cloud agent，在 GitHub的服务器上运行
* GitHub MCP 服务器：需要身份验证才能访问 GitHub API
* GitHub 代码搜索：需要身份验证才能查询 GitHub的搜索索引

你可以将 BYOK 或 Microsoft Entra 身份验证与GitHub身份验证结合使用，从而兼得两者优势：既可使用你偏好的模型生成 AI 响应，又可访问由GitHub托管的`/delegate`和代码搜索等功能。

### 脱机模式

如果将环境变量`true`设置为`COPILOT_OFFLINE`，Copilot CLI则以脱机模式运行：

* 没有尝试进行GitHub 身份验证。
* 模型请求使用配置的提供程序。
* 第一方客户端遥测已禁用。 仍可以发送由你或你的企业配置的 OpenTelemetry 导出。

脱机模式不强制实施网络隔离。 对于气隙环境，模型提供程序和任何配置的 MCP 服务器、遥测导出器和 shell 命令都必须保留在隔离的环境中。 如果 `COPILOT_PROVIDER_BASE_URL` 指向远程或 Internet 可访问的终结点，则仍会通过网络将提示和代码上下文发送到该提供程序。 如果没有脱机模式，即使在不使用 GitHub 身份验证的情况下使用 BYOK，遥测仍会正常发送。

### 支持的令牌类型

| 令牌类型              | 前缀            | 已支持 | 注释                                     |
| ----------------- | ------------- | --- | -------------------------------------- |
| OAuth 令牌（浏览器或设备流） | `gho_`        | 是的  | 默认方法通过`copilot login`                  |
| 细粒度 PAT           | `github_pat_` | 是的  | 必须由你的个人帐户（而非组织）拥有，并具有**Copilot请求**帐户权限 |
| GitHub 应用用户到服务器   | `ghu_`        | 是的  | 通过环境变量                                 |
| 经典 PAT            | `ghp_`        | 否   | 不支持 Copilot CLI                        |

### COPILOT CLI 如何存储凭据

默认情况下，CLI 会将 OAuth 令牌存储在操作系统的密钥链中，并使用服务名称 `copilot-cli`。

| 平台      | 密钥链                                   |
| ------- | ------------------------------------- |
| macOS   | 钥匙串访问                                 |
| Windows | 凭据管理器                                 |
| Linux   | Secret Service（GNOME Keyring，KWallet） |

如果系统密钥链不可用（例如，在没有可访问的机密服务密钥环的无头 Linux 服务器上），则 CLI 会提示你在默认情况下将令牌存储在纯文本配置文件中 `~/.copilot/config.json`。

运行命令时， Copilot CLI 按以下顺序检查凭据：

1. `COPILOT_GITHUB_TOKEN` 环境变量
2. `GH_TOKEN` 环境变量
3. `GITHUB_TOKEN` 环境变量
4. 来自系统密钥链的 OAuth 令牌
5. GitHub CLI （`gh auth token`）后备

> [!NOTE]
>
> * 环境变量以无提示方式替代存储的 OAuth 令牌。 如果您为另一个工具设置了`GH_TOKEN`，CLI 将使用该令牌，而不是从`copilot login`获得的 OAuth 令牌。 为了避免意外行为，请取消设置那些不希望 CLI 使用的环境变量。 有一个例外：在 GitHub Codespaces 中，当 `GH_TOKEN` 带有 `COPILOT_GITHUB_TOKEN` 或 `/login` 前缀，且 `ghs_` 和 `ghu_` 的值都非空时，已存储的 `GITHUB_TOKEN` 帐户优先。 即使您自己设置了 `GITHUB_TOKEN`，也是如此。
> * 配置 BYOK 提供程序环境变量时（例如，`COPILOT_PROVIDER_BASE_URL`，`COPILOT_PROVIDER_API_KEY`），无论您的身份验证状态如何，Copilot CLI 都将这些变量用于 AI 模型请求。 仅对GitHub托管功能需要GitHub令牌。

## 使用 OAuth 进行身份验证

OAuth 是用于交互式使用的默认身份验证方法。 可以通过从`/login`运行Copilot CLI或者从终端运行`copilot login`来进行身份验证。 两者都提供浏览器（Web）流和设备代码流。

### 使用 `/login` 进行身份验证

1. 从 Copilot CLI中运行 `/login`。

   ```bash copy
   /login
   ```

2. 选择要进行身份验证的帐户。 对于具有数据驻留的GitHub Enterprise Cloud，请在出现提示时输入实例的主机名。 如果选择**组织（Microsoft Entra），** 请按照提示登录，然后跳过其余步骤。

   ```text
   What account do you want to log into?
    1. GitHub.com
    2. GitHub Enterprise Cloud with data residency (*.ghe.com)
    3. Your organization (Microsoft Entra)
   ```

3. 选择要登录的方式。 建议的选项首先列出，具体取决于你的环境：本地终端上的浏览器流，或远程或无外设环境中的设备代码流。 以下示例显示本地终端中的提示：

   ```text
   How do you want to sign in?
    1. Sign in with your browser (recommended)
    2. Sign in with a device code
   ```

4. 完成所选流程。

   * **浏览器**： Copilot CLI 打开浏览器，以便你可以授权登录。 如果浏览器没有自动打开，终端会显示一个你可以转而访问的 URL。

   * **设备代码**：CLI 显示一次性用户代码，并且可以将其复制到剪贴板并打开浏览器。

     ```text
     Waiting for authorization...
     Enter one-time code: 1234-5678 at https://github.com/login/device
     Press any key to copy to clipboard and open browser...
     ```

     如果浏览器未自动打开，请导航到 CLI 中显示的验证 URL，然后将一次性代码粘贴到页面上的字段中。

5. 如果组织使用 SAML SSO，请单击每个要授予访问权限的组织旁边的 **Authorize**。

6. 查看请求的权限，然后单击 **Authorize GitHub Copilot CLI**。

7. 返回到终端。 身份验证完成后，CLI 会显示一条成功消息。

   ```text
   Signed in successfully as Octocat. You can now use Copilot.
   ```

### 使用 `copilot login` 进行身份验证

1. 从终端运行 `copilot login`。 如果你使用的是实现数据驻留的 GitHub Enterprise Cloud，请传递实例的主机名。

   ```bash copy
   copilot login
   ```

   对于 GitHub Enterprise Cloud：

   ```bash copy
   copilot login --host HOSTNAME
   ```

2. 授权登录。

   在本地桌面上， `copilot login` 默认使用浏览器流。 它会打开浏览器以完成登录授权，并通过本地回环回调捕获结果。

   ```text
   Opening your browser to authenticate...
   If it doesn't open automatically, visit:
   URL
   Waiting for authorization...
   ```

   已知的远程或无外设环境（包括 SSH、 GitHub Codespaces开发容器和 CI）改用设备代码流。 CLI 显示一次性代码，当环境支持时，可以将它复制到剪贴板并打开浏览器。

   ```text
   To authenticate, visit https://github.com/login/device and enter code 1234-5678
   Waiting for authorization...
   ```

   若要强制特定流，请添加 `--web-flow` 或 `--device-code` 选项。

3. 如果浏览器未自动打开，请导航到终端中显示的 URL。 对于设备代码流，请将一次性代码粘贴到页面上的字段中。

4. 如果组织使用 SAML SSO，请单击每个要授予访问权限的组织旁边的 **Authorize**。

5. 查看请求的权限，然后单击 **Authorize GitHub Copilot CLI**。

6. 返回到终端。 身份验证完成后，CLI 会显示一条成功消息。

   ```text
   Signed in successfully as Octocat.
   ```

## 使用Microsoft Entra进行身份验证

> [!NOTE]
> 在中使用 Microsoft Entra 处于阶段，并且可能会发生变化。

版本 1.0.113 及更高版本中的 Windows 和 macOS Copilot CLI 支持使用 Microsoft Entra 帐户进行身份验证。

### 使用 GitHub Enterprise Managed Users 的先决条件

Microsoft Entra租户必须使用 OIDC 连接到 GitHub Enterprise Managed Users。 有关详细信息，请参阅“[关于企业管理的应用授权](/zh/enterprise-cloud@latest/admin/managing-iam/configuring-authentication-for-enterprise-managed-users/about-enterprise-managed-authorization)”。

### 使用智能 Microsoft 365 Copilot 副驾驶®模型的先决条件

Copilot CLI 仅支持 [Frontier](https://learn.microsoft.com/microsoft-365/admin/manage/get-started-frontier?view=o365-worldwide) 客户的 智能 Microsoft 365 Copilot 副驾驶® 许可证。 若要使用此功能，必须具备：

* 有权通过组织访问智能 Microsoft 365 Copilot 副驾驶®的Microsoft Entra帐户。
* 管理员必须在[Microsoft 365 管理中心](https://admin.cloud.microsoft.com/)中启用以下设置：
  * Microsoft Copilot **代码**针对[基于用量的计费](https://learn.microsoft.com/microsoft-365/copilot/usage-based-billing-overview-copilot-credits)的支出策略。 组织的 [计费管理员](https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference#billing-administrator) 或 [全局管理员可以](https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference#global-administrator) 启用此策略。
  * **Copilot Frontier** 设置。 组织的 [AI 管理员](https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference#ai-administrator) 或全局管理员可以更新此设置。
  * **GitHub Copilot 访问权限（前沿）** 设置，该设置默认处于禁用状态。 组织的全局管理员可以更新此设置。

### 使用你的组织帐户登录

1. 在Copilot CLI中运行`/login`。
2. 选择**你的组织（Microsoft Entra），** 然后按照提示选择帐户或登录。

登录后，您的授权允许的模型将显示在 `/model` 选取器中。 有关此操作如何与智能 Microsoft 365 Copilot 副驾驶®配合使用的详细信息，请参阅 [GitHub Copilot 命令行界面 (CLI)](/zh/copilot/concepts/copilot-surfaces/copilot-cli#using-microsoft-365-copilot-models)。

## 使用环境变量进行身份验证

对于非交互式环境，可以通过使用支持的令牌设置环境变量进行身份验证。 这非常适合 CI/CD 流水线、容器或无头服务器。

1. 访问 [Fine-grained personal access tokens](https://github.com/settings/personal-access-tokens/new)。
2. 在 **“资源所有者**”下，选择 **个人帐户**。 请勿选择组织。
   \*\*
   Copilot请求\*\*权限仅适用于用户拥有的 fine-grained personal access tokens。
3. 在 **存储库访问**下，选择适合用例的访问级别：
   * **公共存储库**，如果你只需要使用公共存储库。
   * **所有存储库** 如果需要跨所有当前和将来的存储库进行访问。
   * 仅当想要限制对特定存储库的访问时 **，才选择存储库**。
4. 在 **“权限**”下，选择“ **帐户** ”选项卡。
5. 单击“ **添加权限** ”并选择“ **Copilot 请求**”。
6. 单击“生成令牌”。\*\*\*\*
7. 在终端或环境配置中导出令牌。 使用`COPILOT_GITHUB_TOKEN`、`GH_TOKEN`或`GITHUB_TOKEN`环境变量（按优先级顺序）。

## 使用 GitHub CLI 进行身份验证

如果安装了 GitHub CLI 并完成身份验证，Copilot CLI 可以将其令牌作为备用。 此方法的优先级最低，仅在未设置环境变量且未找到存储令牌时激活。

1. 验证 GitHub CLI 是否已认证。

   ```bash copy
   gh auth status
   ```

   如果使用 GitHub Enterprise Cloud 的数据驻留功能，请验证正确的主机名是否经过身份验证。

   ```bash copy
   gh auth status --hostname HOSTNAME
   ```

2. 运行 `copilot`。 Copilot CLI 自动使用 GitHub CLI 令牌。

3. 运行 `/user` 以验证 CLI 中经过身份验证的帐户。

## 在帐户之间切换

Copilot CLI 支持多个帐户。 可以列出可用帐户，并从 CLI 中切换它们。
要列出可用帐户，请在 `/user list` 提示符下运行 Copilot CLI。
若要切换到其他帐户，请在提示符上键入 `/user switch` 。

若要添加另一个帐户，请从新的终端会话运行 `copilot login` ，或者从 CLI 中运行登录命令，并使用其他帐户授权。

## 退出登录并删除凭据

若要注销使用`/login`或`copilot login`添加的帐户，请在`/logout`提示符处键入Copilot CLI。 这会删除本地存储的令牌，但不会在GitHub上撤销它。 该命令不会删除环境变量令牌，也不会退出GitHub CLI登录。 可以同时配置这些凭据源，因此注销一个凭据源可能会让另一个源在重新启动 CLI 时可用。 若要停止 CLI 使用这些源，请退出 CLI，取消设置每个已配置`COPILOT_GITHUB_TOKEN`或`GH_TOKEN``GITHUB_TOKEN`环境变量，并在还使用GitHub CLI帐户时运行`gh auth logout`。

若要撤消 OAuth 应用授权 GitHub 并将其阻止在其他位置使用，请执行以下步骤。

1. 导航到 **“设置** > **应用程序** > **授权的 OAuth 应用**”。
2. 导航到设置页面：
   1. 在任何页面 GitHub的右上角，单击个人资料图片。
   2. 单击“设置”。
3. 在左侧栏中，单击“ **应用程序**”。
4. 在 **“授权的 OAuth 应用”** 下，单击 **GitHub Copilot CLI** 旁边的 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-kebab-horizontal" aria-label="The horizontal kebab icon" role="img"><path d="M8 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3ZM1.5 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Zm13 0a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Z"></path></svg> 以展开菜单，然后选择“**撤销**”。

## 后续步骤

如果遇到身份验证问题，请参阅 [排查 GitHub Copilot CLI 身份验证问题](/zh/copilot/how-tos/copilot-cli/set-up-copilot-cli/troubleshoot-copilot-cli-auth)。