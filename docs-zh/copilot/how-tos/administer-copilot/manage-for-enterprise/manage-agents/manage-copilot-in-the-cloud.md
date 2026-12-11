# 为企业或组织管理云中的GitHub Copilot

允许用户在GitHub上使用Copilot，并从本地客户端启动云会话。

Copilot in the cloud是一种连接体验，允许用户在GitHub网站、GitHub Mobile、Copilot CLI以及Copilot app中启动和恢复云会话。 请参阅“[GitHub.com 和 GitHub Mobile 上的GitHub Copilot](/zh/copilot/concepts/copilot-surfaces/copilot-on-github)”。

该**Copilot in the cloud** 策略决定：

* 用户是否可以访问聊天界面，或在GitHub网站和GitHub Mobile上将工作分配给Copilot
* 用户是否可以从本地客户端（Copilot CLI 和 Copilot app）启动云沙盒会话

默认情况下，根据企业和组织策略，为符合条件的成员启用该功能。 默认情况下，聊天会话的范围限定为一个组织或用户的个人存储库。 如果组织需要单一登录（SSO），用户必须使用 SSO 进行身份验证才能访问与其存储库关联的会话数据。

有关先前策略与当前可用控制项的比较，请参阅 [在云中使用Copilot更改的内容](/zh/copilot/get-started/whats-changing-with-copilot-in-the-cloud)。

<a id="what-if-i-already-set-policies-for-copilot-cloud-agent-and-copilot-chat-in-github"></a>

## 如何迁移现有设置

该 **Copilot in the cloud** 策略取代了有关在 GitHub.com 上聊天、在 GitHub Mobile 上聊天以及将工作分配给 Copilot 的单独策略。 若要查看哪些组织现在可以使用该功能，请查看企业 **AI 控件** 选项卡中的当前策略。如果企业允许组织决定，请在组织的 Copilot 设置中检查策略。

组织的 **存储库访问** 选择已传递。 如果您之前已将某个存储库从委派工作中排除，即使启用了新策略，该存储库仍会保持排除状态。 用户无法在 GitHub.com 或 GitHub Mobile 上与 Copilot 讨论该存储库。

若要检查哪些控件适用于部署，请参阅 [用于安全和治理的控件](/zh/copilot/get-started/whats-changing-with-copilot-in-the-cloud#controls-for-security-and-governance)。

## Prerequisites

启用 Copilot in the cloud之前，可能需要查看企业策略、存储库保护和 runner 设置，以确保代理在安全环境中运行。 请参阅“[为企业中的智能体构建安全云环境](/zh/copilot/tutorials/cloud-agent/build-guardrails)”。

## 管理 Copilot in the cloud 策略

1. 导航到您的企业。 例如，从 GitHub.com 上的 [公司](https://github.com/settings/enterprises?ref_product=ghec\&ref_type=engagement\&ref_style=text) 页面。

2. 在页面顶部，单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg> AI 控件**。

3. 在边栏中，单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>Copilot**。

4. 在“功能与客户端”下，单击“ **配置功能和客户端**”。

5. 选择全局策略Copilot in the cloud，然后与您的组织沟通您的决策。

   如果选择 **“为所选组织启用”**，请单击 **“管理组织”**，然后选择 **“选择组织”**。 在“Copilot in the cloud”对话框中，选择要启用的组织，然后单击“ **保存**”。

6. 要求组织所有者查看所选组织中的 **存储库访问权限** 。 必须包含存储库供用户聊天或委派工作。 请参阅 [配置存储库访问权限](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-copilot-in-the-cloud#disabling-the-cloud-agent-in-your-repositories)。

## 为工具调用配置权限

默认情况下，云沙盒会话以交互式模式运行，并得到辅助工具批准。 用户还可以启用“允许全部”模式，除非企业已阻止此选项。

若要禁用“允许全部”模式或辅助审批，或配置特定操作的权限，可以使用贵企业的`managed-settings.json`文件。 请参阅“[企业管理设置入门](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/get-started)”。

## 配置 MCP 服务器和 Web 访问

Copilot 自动有权访问少量的默认 MCP 服务器。 请参阅“[模型上下文协议 （MCP）](/zh/copilot/concepts/agents/cloud-agent/mcp-and-cloud-agent#default-mcp-servers)”。

可以为您的企业启用第三方 MCP 服务器。

1. 在边栏中，单击 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-mcp" aria-label="mcp" role="img"><path d="M5.52 1.12a3.578 3.578 0 0 1 6.078 2.98 3.578 3.578 0 0 1 2.982 6.08l-3.292 3.293a.252.252 0 0 0 0 .354l.843.843a.749.749 0 1 1-1.06 1.06l-.844-.843a1.75 1.75 0 0 1 0-2.474L13.52 9.12a2.08 2.08 0 0 0 0-2.94 2.08 2.08 0 0 0-2.94 0L7.731 9.03A.75.75 0 0 1 6.67 7.97l2.85-2.85a2.08 2.08 0 0 0 0-2.94 2.08 2.08 0 0 0-2.94 0l-4.799 4.8A.75.75 0 0 1 .72 5.92Z"></path><path d="M7.52 3.12a.749.749 0 1 1 1.06 1.06L5.731 7.03A2.079 2.079 0 0 0 8.67 9.97l2.85-2.85a.749.749 0 1 1 1.06 1.06l-2.849 2.85A3.578 3.578 0 0 1 4.67 5.97Z"></path></svg> **MCP**。
2. **为 MCP 服务器设置策略Copilot**。

对于云沙盒会话，可以限制哪些服务器可以使用企业文件中的 `managed-settings.json` 允许列表或拒绝列表运行。 这些列表不适用于在 GitHub Actions上运行的会话。 请参阅“[为企业配置 MCP 服务器允许列表](/zh/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist)”。

组织所有者可以为其组织配置防火墙，以确定云代理可以访问的外部主机和 URL。 有关详细信息，请参阅“[自定义或禁用GitHub Copilot的防火墙](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall)”。

## 配置会话环境

代理会话可以在GitHub云沙盒中运行，或在GitHub Actions上运行。 这两个环境的计算成本都基于同一个每月额度。

* 云沙盒是一个更快速、轻量级的环境，允许用户在 GitHub 的聊天界面或其他客户端中恢复会话。
* GitHub Actions 可让你更好地控制环境，例如机密和变量、安装依赖项的设置步骤，以及访问自承载运行程序或专用网络。

有关详细比较，请参阅 [GitHub.com 和 GitHub Mobile 上的GitHub Copilot](/zh/copilot/concepts/copilot-surfaces/copilot-on-github#comparison-of-the-two-experiences)。

目前，策略和企业托管设置的覆盖范围因环境而异。 在用户可以在这些环境之间进行选择的情况下，云沙盒是默认设置。 但是，目前某些界面只能在 GitHub Actions 上使用（例如将议题分配给 Copilot 或在拉取请求中提及 `@Copilot`）。

有关默认环境（按入口点），请参阅[“使用云沙盒的位置Copilot](/zh/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes#where-copilot-uses-cloud-sandboxes)”。 检查 [支持 GitHub Copilot 策略的界面](/zh/copilot/reference/supported-surfaces-for-policies) 和 [按密钥划分的客户端支持](/zh/copilot/reference/enterprise-administrators/enterprise-managed-settings#client-support-by-key) 中该环境对应的列。

启用 **Copilot in the cloud** 策略会自动使云沙盒可供用户使用，并且无法单独禁用云沙盒。 请参阅“[管理组织或企业的云沙盒](/zh/copilot/how-tos/cloud-and-local-sandboxes/enabling-or-disabling-cloud-sandboxes-for-your-organization)”。

有关配置 GitHub Actions 环境的详细信息，请参阅 [在 GitHub Actions 上为代理配置开发环境](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment) 和 [在组织中为 GitHub Copilot 云智能体配置运行器](/zh/copilot/how-tos/administer-copilot/manage-for-organization/configure-runner-for-coding-agent)。

## 启用 agent apps 和第三方代理

企业所有者可以为组织启用第三方代理，包括 agent apps。 在企业级启用后，组织所有者可以选择允许的代理。 有关详细信息，请参阅 [代理应用](/zh/copilot/concepts/agent-capabilities/about-agents/agent-apps) 和 [第三方编码代理](/zh/copilot/concepts/agent-capabilities/about-agents/about-third-party-coding-agents)。