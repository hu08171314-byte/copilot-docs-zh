# 使用 GitHub Copilot 应用与浏览器交互

从中测试 Web 应用程序并完成基于浏览器的任务 GitHub Copilot app。

> [!NOTE]
> 浏览器使用处于 公开预览 阶段，并且后续可能变更。

## 关于浏览器使用

使用浏览器可让 Copilot 与浏览器中的网站进行交互。 例如，可以要求它测试 Web 应用程序或从网页检索信息。 有关概述，请参阅“[关于GitHub Copilot中的浏览器使用](/zh/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/browser-use)”。

计算机使用允许 Copilot 与其他桌面应用程序进行交互。 有关详细信息，请参阅“[使用 GitHub Copilot 应用与桌面应用程序交互](/zh/copilot/how-tos/github-copilot-app/computer-use)”。

## 先决条件

安装 [Node.js](https://nodejs.org/en/download) 22 或更高版本，并确保 `node` 在您的 `PATH` 上可用。 浏览器使用需要 Node.js 才能运行其插件。

## 设置浏览器使用

默认情况下禁用浏览器使用。 若要启用它，请安装浏览器扩展并在应用设置中打开浏览器使用。

1. 在 Chrome 或 Microsoft Edge 中，从 **Chrome Web Store** 安装 GitHub Copilot 扩展。
2. 打开应用设置。
3. 在边栏中，选择“ **计算机使用**”。
4. 打开 **“启用浏览器使用”** 开关。
   * 必须启用计算机使用才能启用浏览器使用。 如果 **“启用计算机使用** ”处于关闭状态，请先将其打开。

> [!NOTE]
> 在 macOS 27 上，“**计算机使用**应用设置”页上的 **“先决条件**”下的**GitHub Copilot浏览器扩展**卡可能会显示 **“未安装**”，即使安装了该扩展。 浏览器使用仍然有效。 若要更新状态，请启动会话并发送消息。 该扩展会在几秒内完成连接，随后卡片会显示正确状态。

在浏览器扩展的设置中，可以管理权限和实验功能。

## 使用浏览器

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