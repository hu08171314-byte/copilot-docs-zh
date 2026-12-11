# 查找并安装插件适用于GitHub Copilot CLI

通过安装社区或您的组织创建的插件来扩展Copilot。

插件是用于扩展Copilot CLI功能的包。 可以从您已通过 CLI 注册的市场中安装插件。

有关概述，请参阅“[用于 GitHub Copilot 的插件](/zh/copilot/concepts/customizations/plugins)”。

> [!NOTE]
> 可以通过在终端中输入 `copilot plugin [SUBCOMMAND] --help` 来查找有关使用插件的帮助。

## 查找插件

插件汇集于市场中。 插件市场是一个可供浏览和安装插件的目录。
Copilot CLI默认包含`awesome-copilot`市场。

若要列出已注册的市场，请输入：

```shell copy
copilot plugin marketplace list
```

在交互式会话中，输入：

```copilot copy
/plugin marketplace list
```

若要在已注册的应用市场中浏览插件，请输入：

```shell copy
copilot plugin marketplace browse MARKETPLACE-NAME
```

将 `MARKETPLACE-NAME` 替换为市场名称。

在交互式会话中，输入：

```copilot copy
/plugin marketplace browse MARKETPLACE-NAME
```

## 安装插件

若要从已注册的市场安装插件，请输入：

```shell copy
copilot plugin install PLUGIN-NAME@MARKETPLACE-NAME
```

例如，若要从`database-data-management`中安装`awesome-copilot`，请输入：

```shell copy
copilot plugin install database-data-management@awesome-copilot
```

在交互式会话中，输入：

```copilot copy
/plugin install PLUGIN-NAME@MARKETPLACE-NAME
```

还可以从 GitHub 存储库、Git URL、存储库子目录或本地路径安装插件。 有关接受的格式，请参阅[`install`命令的插件规范](/zh/copilot/reference/copilot-cli-reference/cli-plugin-reference#plugin-specification-for-install-command)。

## 管理已安装的插件

使用以下命令管理已安装的插件：

```shell copy
copilot plugin list
copilot plugin update PLUGIN-NAME
copilot plugin uninstall PLUGIN-NAME
copilot plugin disable PLUGIN-NAME
copilot plugin enable PLUGIN-NAME
```

`disable` 可在不卸载插件的情况下将其关闭。
`uninstall` 将其删除。 有关所有命令和选项，请参阅 [GitHub Copilot CLI 插件参考](/zh/copilot/reference/copilot-cli-reference/cli-plugin-reference)。

## 添加市场平台

若要注册在 GitHub 存储库中托管的市场，请输入：

```shell copy
copilot plugin marketplace add OWNER/REPOSITORY
```

将 `OWNER/REPOSITORY` 替换为托管市场的存储库。 例如：

```shell copy
copilot plugin marketplace add anthropics/claude-code
```

在交互式会话中，输入：

```copilot copy
/plugin marketplace add OWNER/REPOSITORY
```

还可以从本地目录或托管在其他位置的 Git 存储库添加市场源。 对本地源使用市场目录路径：

```shell copy
copilot plugin marketplace add /PATH/TO/MARKETPLACE-DIRECTORY
```

对于托管在其他位置的 Git 存储库，请使用其 Git URL：

```shell copy
copilot plugin marketplace add https://gitlab.com/OWNER/REPO.git
```

有关发布 GitHub托管市场的指导，请参阅 [在 GitHub 上创建和共享插件市场](/zh/copilot/how-tos/copilot-on-github/customize-copilot/create-and-share-plugin-marketplaces)。

## 删除应用市场

若要取消注册应用市场，请输入：

```shell copy
copilot plugin marketplace remove MARKETPLACE-NAME
```

在交互式会话中，输入：

```copilot copy
/plugin marketplace remove MARKETPLACE-NAME
```

添加市场时，可以通过其源标识它。 删除它时，请使用市场列表中显示的市场名称。 如果仍安装了来自市场的插件，该命令将失败。 添加 `--force` 以也卸载这些插件。

## 关闭存储库默认设置

存储库默认值是可选的。 若要关闭由存储库设置启用的插件，请在`false`中的`.github/copilot/settings.local.json`里添加`enabledPlugins`条目：

```json copy
{
  "enabledPlugins": {
    "PLUGIN-NAME@MARKETPLACE-NAME": false
  }
}
```

将标识符替换为插件的名称和市场名称。 保存文件并启动新会话。 若要重新打开插件，请将条目设置为 `true`.

不要提交此本地设置文件。 企业托管设置优先于存储库默认值和本地覆盖。 有关详细信息，请参阅 [GitHub Copilot CLI 配置目录](/zh/copilot/reference/copilot-cli-reference/cli-config-dir-reference#repository-settings-githubcopilotsettingsjson)。

## 延伸阅读

* [为 GitHub Copilot CLI 创建插件](/zh/copilot/how-tos/copilot-cli/customize-copilot/plugins-creating)
* [GitHub Copilot CLI 插件参考](/zh/copilot/reference/copilot-cli-reference/cli-plugin-reference)