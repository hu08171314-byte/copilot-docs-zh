# 使用代理应用

可从议题、拉取请求评论或 GitHub 上的 Agents UI 中启动合作伙伴构建的代理。

> [!NOTE] Agent apps are currently in 公开预览 and subject to change.

## Introduction

Agent apps 让您可以在 GitHub 中将工作委托给合作伙伴构建的代理。 有关概述，请参阅“[代理应用](/zh/copilot/concepts/agent-capabilities/about-agents/agent-apps)”。

在您使用 agent app 之前，必须先将 GitHub App 安装到拥有该仓库的帐户或组织中，并为该应用启用代理功能。 如果存储库归属于企业的组织所有，则还必须在企业设置中启用“Agent apps” Copilot 策略。

## 安装代理应用

1. 查看可用的应用。[GitHub Marketplace](https://github.com/marketplace?type=apps\&category=agent-apps)
2. 在应用页上，单击“ **添加**”，然后在个人帐户或组织上安装应用。

## 授权代理应用

第一次使用 agent app 时，GitHub 会提示你通过 OAuth 流程授权该应用。 按照提示在代理运行之前授权应用。 有关详细信息，请参阅“[授权GitHub应用](/zh/apps/using-github-apps/authorizing-github-apps)”。

## 从代理界面启动代理

1. 打开代理面板或选项卡：

   * 在存储库中打开 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-agent" aria-label="The Agents icon" role="img"><path d="M14.5 8.9v-.052A2.956 2.956 0 0 0 11.542 5.9a.815.815 0 0 1-.751-.501l-.145-.348A3.496 3.496 0 0 0 7.421 2.9h-.206a3.754 3.754 0 0 0-3.736 4.118l.011.121a.822.822 0 0 1-.619.879A1.81 1.81 0 0 0 1.5 9.773v.14c0 1.097.89 1.987 1.987 1.987H4.5a.75.75 0 0 1 0 1.5H3.487A3.487 3.487 0 0 1 0 9.913v-.14C0 8.449.785 7.274 1.963 6.75A5.253 5.253 0 0 1 7.215 1.4h.206a4.992 4.992 0 0 1 4.586 3.024A4.455 4.455 0 0 1 16 8.848V8.9a.75.75 0 0 1-1.5 0Z"></path><path d="m8.38 7.67 2.25 2.25a.749.749 0 0 1 0 1.061L8.38 13.23a.749.749 0 1 1-1.06-1.06l1.719-1.72L7.32 8.731A.75.75 0 0 1 8.38 7.67ZM15 13.45h-3a.75.75 0 0 1 0-1.5h3a.75.75 0 0 1 0 1.5Z"></path></svg> 代理** 选项卡。
   * **导航到 GitHub Copilot “所有会话”页**：转到 [github.com/copilot](https://github.com/copilot?ref_product=copilot\&ref_type=engagement\&ref_style=text\&utm_source=open-agent-panel-reusable-home\&utm_medium=docs\&utm_campaign=universe-2026)。 还可以通过打开顶部导航栏中的 GitHub Copilot 菜单，然后单击 **查看所有会话**，进入此页面。
   * **打开代理面板**：在存储库中的“代码”选项卡中，单击“转到文件”搜索栏右侧的 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-agent" aria-label="The Agents icon" role="img"><path d="M14.5 8.9v-.052A2.956 2.956 0 0 0 11.542 5.9a.815.815 0 0 1-.751-.501l-.145-.348A3.496 3.496 0 0 0 7.421 2.9h-.206a3.754 3.754 0 0 0-3.736 4.118l.011.121a.822.822 0 0 1-.619.879A1.81 1.81 0 0 0 1.5 9.773v.14c0 1.097.89 1.987 1.987 1.987H4.5a.75.75 0 0 1 0 1.5H3.487A3.487 3.487 0 0 1 0 9.913v-.14C0 8.449.785 7.274 1.963 6.75A5.253 5.253 0 0 1 7.215 1.4h.206a4.992 4.992 0 0 1 4.586 3.024A4.455 4.455 0 0 1 16 8.848V8.9a.75.75 0 0 1-1.5 0Z"></path><path d="m8.38 7.67 2.25 2.25a.749.749 0 0 1 0 1.061L8.38 13.23a.749.749 0 1 1-1.06-1.06l1.719-1.72L7.32 8.731A.75.75 0 0 1 8.38 7.67ZM15 13.45h-3a.75.75 0 0 1 0-1.5h3a.75.75 0 0 1 0 1.5Z"></path></svg>。
2. 在提示框下方，选择您要使用的 agent app。
3. 键入描述请求的提示，然后启动任务。

## 从议题启动代理

您可以像分配agent app一样，将Copilot cloud agent分配给问题。

1. 转到您希望代理处理的问题。
2. 在侧边栏的“受理人”下，将 agent app 分配给该问题。

代理开始处理问题，并报告其进度。

## 从拉取请求评论启动代理

你可以在拉取请求评论中提及 agent app，让其进行更改或执行其他任务。

1. 转到你希望代理处理的拉取请求。
2. 添加一个注释，其中提到代理并描述你想要它执行的操作，例如 `@AGENT-NAME add a feature flag for the new checkout flow`。 从自动完成选取器中选择代理。

代理响应批注，并处理请求的更改。

## 在 GitHub Mobile 上使用代理应用

您可以从agent apps上的相同入口开始GitHub Mobile。 有关在移动设备上使用代理的详细信息，请参阅 [在云端的 GitHub Mobile 中使用 Copilot](/zh/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-on-mobile)。

## Billing

Agent apps 由 Copilot 提供支持。 当您使用agent app时，AI 使用量将计入您的Copilot订阅并据此计费，而会话消耗AI credits的方式与Copilot相同。 请参阅“[GitHub Copilot 账单](/zh/billing/concepts/product-billing/github-copilot-billing)”。