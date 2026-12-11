# 使用 GitHub Copilot CLI 与浏览器交互

从中测试 Web 应用程序并完成基于浏览器的任务 GitHub Copilot CLI。

> [!NOTE]
> 浏览器使用处于 公开预览 阶段，并且后续可能变更。

## 关于浏览器使用

使用浏览器可让 Copilot 与浏览器中的网站进行交互。 例如，可以要求它测试 Web 应用程序或从网页检索信息。 有关概述，请参阅“[关于GitHub Copilot中的浏览器使用](/zh/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/browser-use)”。

计算机使用允许 Copilot 与其他桌面应用程序进行交互。 有关详细信息，请参阅“[使用 GitHub Copilot CLI 与桌面应用程序交互](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/computer-use)”。

## Prerequisites

安装 [Node.js](https://nodejs.org/en/download) 22 或更高版本，并确保 `node` 在您的 `PATH` 上可用。 浏览器使用需要 Node.js 才能运行其插件。

## 设置浏览器使用

默认情况下禁用浏览器使用。 若要启用它，请安装浏览器扩展并启用 `browser-use` 插件。

1. 在 Chrome 或 Microsoft Edge 中，从 [Chrome Web Store](https://chromewebstore.google.com/detail/github-copilot/hblomdgalaelcilcdepgohfcogjiijhe) 安装**GitHub Copilot** 扩展。
2. 启动交互式 Copilot CLI 会话。
3. 进入 `/plugin`，查找 `browser-use` 插件并启用它。
4. 启动新 Copilot CLI 会话。
5. （可选）单击浏览器扩展图标并检查其状态是否为 **“已连接”**。

在浏览器扩展的设置中，管理权限和实验功能。

## 浏览器使用

启用浏览器使用后， Copilot 在询问与浏览器相关的任务时自动使用它。 你还可以使用 `/browser-use` 命令，告诉它使用你的浏览器。

例如，要求 Copilot 打开网站：

```text copy
Open github.com in my browser.
```

有关更详细的任务，请指定站点、所需结果以及任何约束。 例如：

```text copy
Open MY_TEST_APP_URL and check that the sign-in form
shows a validation message when the fields are empty.
Do not submit real credentials or change any data.
Summarize what you find.
```

将 `MY_TEST_APP_URL` 替换为您可以访问的测试应用程序的 URL。 查看代理的活动和结果。

## Troubleshooting

如果浏览器使用不起作用，请确认 `browser-use` 插件已启用，并且浏览器扩展显示 **“已连接**”。

运行 `/browser-use:doctor` 并按照其指南检查设置。