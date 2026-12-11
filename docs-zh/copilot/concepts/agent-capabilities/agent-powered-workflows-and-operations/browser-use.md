# 关于GitHub Copilot中的浏览器使用

Copilot 可以与浏览器交互，帮助你测试 Web 应用程序并完成基于浏览器的任务。

> [!NOTE]
> 浏览器使用处于 公开预览 阶段，并且后续可能变更。

## 关于浏览器使用

浏览器使用功能可让 Copilot 作为任务的一部分，在浏览器中与网站交互。 例如，可以要求 Copilot 测试 Web 应用程序、填写表单或从网页检索信息。 有关涉及桌面应用程序的任务，请参阅 [关于 GitHub Copilot 中的“计算机使用”功能](/zh/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/computer-use)。

浏览器使用功能可与浏览器扩展和 Copilot 界面配合使用。 若要使用它，请安装来自 **Chrome Web Store** 的 GitHub Copilot 扩展，并在 Copilot 界面中启用浏览器使用功能。

## 可在何处使用浏览器使用功能

可在以下 Copilot 界面中使用浏览器：

* GitHub Copilot CLI

* GitHub Copilot app

* Visual Studio Code

* JetBrains IDE系列

浏览器扩展适用于以下浏览器：

* Google Chrome
* Microsoft Edge（还必须安装 Google Chrome）

## 能力

启用后，浏览器使用功能允许 Copilot 在浏览器中与网站交互。 您可以要求 Copilot：

* 测试 Web 应用程序。
* 填写表单。
* 导航到网页并检索信息。

例如，可以要求 Copilot 测试网站、记录结果和在线电子表格中确认的问题，并为利益干系人起草电子邮件摘要。 请让 Copilot 在发送电子邮件之前先向你显示该电子邮件。

## 控制浏览器使用的访问权限

默认情况下禁用浏览器使用。 必须先安装浏览器扩展并在 Copilot 界面中启用浏览器使用，然后代理才能使用它。

在 GitHub Copilot app
中，必须先启用计算机使用，才能启用浏览器使用。

浏览器使用可与已登录的网站进行交互。 为代理提供有关站点和任务的说明，并查看其活动和结果，尤其是在任务可能会更改数据或影响其他人时。

企业管理员可以通过托管设置中的 `features.browserUse` 键控制用户能否启用浏览器使用功能。 将该键设置为 `false`，以防止用户启用浏览器使用。 将其设置为`true`，或省略该键，以允许用户控制其 Copilot 界面中的浏览器使用。 有关详细信息，请参阅“[企业管理设置](/zh/copilot/reference/enterprise-administrators/enterprise-managed-settings#featuresbrowseruse)”。

## 限制和风险

Web 界面可以更改，浏览器使用可以选择错误的控件、在错误的位置输入文本，或者很难使用动态页面和复杂的工作流。 页面状态或计时的更改可能会产生不同的结果或阻止任务完成。

> [!WARNING]
> 含糊的指令或意外的网页内容可能导致意外操作，从而影响您的数据或连接的帐户。 查看网站、请求的操作和结果，尤其是在允许更改影响他人的数据或操作之前。

网页可能会显示敏感信息，包括有关其他人的信息。 仅在你愿意将其可见内容作为上下文提供给 Copilot 的网站和任务中使用浏览器。 避免要求 Copilot 提交真实凭据或进行你尚未审阅的更改。 有关负责任的使用的详细信息，请参阅 [应用卡片：GitHub Copilot 智能体](/zh/copilot/responsible-use/agents)。

## 延伸阅读

* [使用 GitHub Copilot CLI 与浏览器交互](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/browser-use)
* [使用 GitHub Copilot 应用与浏览器交互](/zh/copilot/how-tos/github-copilot-app/browser-use)
* [在 IDE 中使用 GitHub Copilot 与浏览器进行交互](/zh/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/browser-use)