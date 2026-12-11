# 在 Visual Studio Code 中使用插件

通过从插件市场或本地源安装插件来为 Visual Studio Code 添加可重用功能。

插件可将相关的自定义项打包，以便你可以将它们一起安装。 有关概述，请参阅“[用于 GitHub Copilot 的插件](/zh/copilot/concepts/customizations/plugins)”。

若要在 Visual Studio Code 中浏览并安装插件：

1. 从“聊天侧边面板”或“智能体”窗口打开**自定义**。
2. 在 **“浏览”** 页上，搜索插件，然后选择 **“安装”**。

还可以[在 Visual Studio Code 中打开“浏览”。](vscode://chat-customizations/open?page=discover) <!-- markdownlint-disable-line GHD003 -->

添加市场并浏览其插件：

1. 从命令面板运行 **Chat: 管理插件市场**。
2. 选择 **“添加市场...”**，然后输入市场源。
3. 打开 **“自定义设置”**，从市场搜索插件，然后选择 **“安装”**。

有关创建和发布 GitHub 托管的市场的说明，请参阅 [在 GitHub 上创建和共享插件市场](/zh/copilot/how-tos/copilot-on-github/customize-copilot/create-and-share-plugin-marketplaces)。

## 从源安装插件

可以直接从 Git 存储库或本地文件夹安装插件，而无需添加其插件市场。

1. 运行 **Chat: Install Plugin from Source**。
2. 输入存储库或本地文件夹路径。

## 关闭插件

可以关闭已安装的插件，包括存储库默认设置启用的插件。

1. 在“聊天”侧边面板或“智能体”窗口中打开**自定义**。
2. 选择 **插件**。
3. 在已安装的插件列表中，关闭插件旁边的开关。 若要重新打开插件，请打开开关。

如果切换不可用，企业托管设置要求启用该插件或阻止该插件，并且它显示为按策略进行管理。 不能更改它。

## 延伸阅读

* [在 GitHub 上创建和共享插件市场](/zh/copilot/how-tos/copilot-on-github/customize-copilot/create-and-share-plugin-marketplaces)
* [查找并安装插件适用于GitHub Copilot CLI](/zh/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing)
* [代理插件参考](https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference)