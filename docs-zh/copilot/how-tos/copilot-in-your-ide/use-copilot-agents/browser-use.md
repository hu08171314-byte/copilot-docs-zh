# 在 IDE 中使用 GitHub Copilot 与浏览器进行交互

从 IDE 使用 Copilot 测试 Web 应用程序并完成基于浏览器的任务。

> [!NOTE]
> 浏览器使用处于 公开预览 阶段，并且后续可能变更。

## 关于浏览器使用

使用浏览器可让 Copilot 与浏览器中的网站进行交互。 例如，可以要求它测试 Web 应用程序或从网页检索信息。 有关概述，请参阅“[关于GitHub Copilot中的浏览器使用](/zh/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/browser-use)”。

Visual Studio Code 和 JetBrains IDE 均支持浏览器使用功能。 设置步骤因编辑器而异，因此请单击上述选项卡以获取 IDE 的说明。

## Prerequisites

安装 [Node.js](https://nodejs.org/en/download) 22 或更高版本，并确保 `node` 在您的 `PATH` 上可用。 浏览器使用需要 Node.js 才能运行其插件。

## 设置浏览器使用

默认情况下禁用浏览器使用。 若要启用它，请安装浏览器扩展，并在 IDE 设置中打开浏览器使用。

在 Chrome 或 Microsoft Edge 中，从 **Chrome Web Store** 安装 GitHub Copilot 扩展。

<!-- --------------------- -->

<!-- VS Code -->

<!-- --------------------- -->

<div class="ghd-tool vscode">

## 启用浏览器功能

1. 打开 **“设置”** 并搜索 `browser use`。
2. 启用 **Browser Use: Enabled** 设置。

在浏览器扩展的设置中，管理权限和实验功能。

## 使用浏览器

启用浏览器使用后， Copilot 在询问与浏览器相关的任务时自动使用它。 你还可以使用 `/browser-use` 命令，告诉它使用你的浏览器。

在 Visual Studio Code 中启用浏览器功能后，要求 Copilot 在浏览器中打开一个网站。 例如：

```text copy
Open github.com in my browser.
```

查看代理的活动和结果。

</div>

<!-- --------------------- -->

<!-- JetBrains -->

<!-- --------------------- -->

<div class="ghd-tool jetbrains">

## 启用浏览器功能

1. 打开**设置**。
2. 选择 **GitHub Copilot**，然后 **“聊天”**。
3. 启用 **“启用浏览器使用**”。
4. 开始新的聊天会话。

在浏览器扩展的设置中，管理权限和实验功能。

## 使用浏览器

启用浏览器使用后， Copilot 在询问与浏览器相关的任务时自动使用它。 你还可以使用 `/browser-use` 命令，告诉它使用你的浏览器。

在你的 JetBrains IDE 中启用浏览器使用后，要求 Copilot 在浏览器中打开网站。 例如：

```text copy
Open github.com in my browser.
```

查看代理的活动和结果。

</div>