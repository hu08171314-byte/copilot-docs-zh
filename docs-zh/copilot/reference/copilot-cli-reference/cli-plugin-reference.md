# GitHub Copilot CLI 插件参考

查找 CLI 插件的命令和配置详细信息。

> [!NOTE]
> 可以通过在终端中输入 `copilot plugin [SUBCOMMAND] --help` 来查找有关使用插件的帮助。

有关插件是什么以及它们如何跨 Copilot 客户端工作的概述，请参阅 [用于 GitHub Copilot 的插件](/zh/copilot/concepts/customizations/plugins)。

## CLI 命令

可以在终端中使用以下命令来管理插件 Copilot CLI。
`copilot plugins`（复数）是 `copilot plugin` 的历史遗留别名——两者都解析为同一个命令。

| 命令                                                        | 说明                                                                          |
| --------------------------------------------------------- | --------------------------------------------------------------------------- |
| `copilot plugin install SPECIFICATION` （别名 `add`）         | 安装插件。 请参阅下面 [`install` 命令的插件规范](#plugin-specification-for-install-command)。 |
| `copilot plugin uninstall NAME`（别名 `remove`、`rm`）         | 删除插件                                                                        |
| `copilot plugin list`                                     | 列出已安装的插件                                                                    |
| `copilot plugin update NAME`                              | 更新命名插件。 用于 `--all` 一次性更新所有已安装的插件。                                           |
| `copilot plugin enable NAME`                              | 启用以前禁用的插件。 更改会保存到配置中，并在今后的会话中生效。 这适用于市场安装和直接安装（来自 `owner/repo`、URL 或本地路径）。  |
| `copilot plugin disable NAME`                             | 在不卸载插件的情况下禁用插件。                                                             |
| `--plugin-dir` 挂载将保持为只读，因为它没有可更改的持久化激活状态。                 |                                                                             |
| `copilot plugin marketplace add SPECIFICATION`            | 注册商城。 市场自己的名称（从其 `marketplace.json` 清单中）变为其注册密钥-没有设置自定义本地名称的选项。             |
| `copilot plugin marketplace list`                         | 列出已注册的交易平台                                                                  |
| `copilot plugin marketplace browse NAME`                  | 浏览应用市场插件                                                                    |
| `copilot plugin marketplace update [NAME]` （别名 `refresh`） | 重新获取应用市场的插件目录。 省略 `NAME` 以刷新每个已注册市场的目录。                                     |
| `copilot plugin marketplace remove NAME`                  | 注销市场。 如果仍安装了来自应用市场的插件，则会拒绝；传入 `--force` 以一并卸载这些插件。                          |

在 `copilot plugin` 按资源拆分成单独的命令之前，`copilot plugins` 还会使用 `--kind`、`--scope`、`--mcp` 和 `--skill` 标志来检查和切换 MCP 服务器、技能、指令和语言服务器。 这些跨种类标志已被删除。 请改用专用 [`copilot mcp`](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#copilot-mcp-subcommand)、 [`copilot skill`](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#managing-skills-non-interactively)命令 [`copilot instruction`](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#using-copilot-instruction)和 [`copilot lsp`](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#using-copilot-lsp) 命令。
`copilot plugin list --json` 现在输出的是扁平化的插件数组，而不是之前的 `{ plugins, errors }` 对象。

> [!NOTE]
> 由组织或 MDM 管理策略（`enabledPlugins`、`extraKnownMarketplaces`）固定的插件或应用市场项目无法在本地重新启用、禁用或重新指向——该条目将以托管值为准。
> `/plugin` 仪表板会用 `Managed` 标记标出这些行，并拒绝冲突的切换操作。 请参阅“[GitHub Copilot CLI 配置目录](/zh/copilot/reference/copilot-cli-reference/cli-config-dir-reference#mdm-managed-settings)”。
>
> 其激活状态当前由当前仓库的 `enabledPlugins` 覆盖层决定的插件，会拒绝 `copilot plugin enable`/`disable`，而不是静默保留一个在该仓库中不会生效的全局值。 该错误信息提到了实际控制该插件的配置文件。 请参阅“[GitHub Copilot CLI 配置目录](/zh/copilot/reference/copilot-cli-reference/cli-config-dir-reference#repository-settings-githubcopilotsettingsjson)”。

与受管理的需求不同，可以使用存储库本地设置中的显式条目关闭存储库默认值。 受管理的必需条目或阻止项始终具有更高优先级。 请参阅“[查找并安装插件适用于GitHub Copilot CLI](/zh/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing#turn-off-a-repository-default)”。

### `install` 命令的插件规范

| Format                      | 示例                           | 说明            |
| --------------------------- | ---------------------------- | ------------- |
| Marketplace                 | `plugin@marketplace`         | 来自已注册市场的插件    |
| GitHub                      | `OWNER/REPO`                 | 存储库的根目录GitHub |
| GitHub  子目录                 | `OWNER/REPO:PATH/TO/PLUGIN`  | 存储库中的子目录      |
| Git URL                     | `https://github.com/o/r.git` | 任何 Git 网址     |
| 本地路径                        |                              |               |
| `./my-plugin` 或 `/abs/path` | 本地目录                         |               |

### `copilot plugin list` 选项

| Option                   | 说明                                  |                                           |
| ------------------------ | ----------------------------------- | ----------------------------------------- |
| `--json`                 | 输出扁平的插件 JSON 数组，而不是文本。              |                                           |
| `--config-dir=DIRECTORY` | 配置目录的路径。 此选项已弃用。 改用 `COPILOT_HOME`。 | <!-- markdownlint-disable-line GHD046 --> |

每一 `--json` 行的形状均为 `{ name, marketplace?, version?, enabled, source, installedFrom? }`。

### `copilot plugin enable`/`disable` options

| Option                   | 说明                                  |                                           |
| ------------------------ | ----------------------------------- | ----------------------------------------- |
| `--config-dir=DIRECTORY` | 配置目录的路径。 此选项已弃用。 改用 `COPILOT_HOME`。 | <!-- markdownlint-disable-line GHD046 --> |

### `copilot plugin install` 选项

若要安装技能而不是插件，请改用 [`copilot skill add`](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#managing-skills-non-interactively)——这不属于插件安装，也不通过应用市场。

| Option                   | 说明                                  |                                           |
| ------------------------ | ----------------------------------- | ----------------------------------------- |
| `--config-dir=DIRECTORY` | 配置目录的路径。 此选项已弃用。 改用 `COPILOT_HOME`。 | <!-- markdownlint-disable-line GHD046 --> |

MCP 服务器从由策略配置的注册表中安装，该过程需要身份验证和交互式输入密钥。 使用仪表板的`copilot mcp add`视图或\*\*`/mcp`\*\* 命令来添加 MCP 服务器，而不是使用 `copilot plugin install`。

### `copilot plugin update` 选项

| Option                   | 说明                                  |                                           |
| ------------------------ | ----------------------------------- | ----------------------------------------- |
| `--all`                  | 更新每个已安装的插件                          |                                           |
| `--config-dir=DIRECTORY` | 配置目录的路径。 此选项已弃用。 改用 `COPILOT_HOME`。 | <!-- markdownlint-disable-line GHD046 --> |

> [!NOTE]
> 本地（目录源）插件市场中的基于路径的插件会直接从其真实目录实时加载——编辑后会在 `/restart` 上生效，或在新会话中生效，无需 `copilot plugin update`。

第一方插件（从内置 `awesome-copilot` 市场安装的插件）会在受信任的工作目录中每个会话开始时自动更新。 使用 `autoUpdate` 设置（设置为 `false`）或 `COPILOT_AUTO_UPDATE=false` 环境变量禁用此行为。 默认情况下，CI 中也会跳过自动更新。 请参阅“[GitHub Copilot CLI 配置目录](/zh/copilot/reference/copilot-cli-reference/cli-config-dir-reference#configuration-file-settings)”。

> [!NOTE]
> `copilot-plugins` 以前作为第二个内置默认市场与 `awesome-copilot` 并列提供。 现在它是一个普通的非默认市场（`github/copilot-plugins`），由你自行注册的 `copilot plugin marketplace add github/copilot-plugins`。 如果在此更改之前曾从中安装过插件，则一次性迁移会将其添加到你自己的`autoUpdate: true`，并使用`extraKnownMarketplaces`，以便这些插件继续接收更新。 从中安装插件之前，从未使用 `copilot-plugins` 过的全新安装必须手动注册它。

你自己添加的 marketplace 可以通过在其 `extraKnownMarketplaces` 条目上设置 `autoUpdate: true`，选择加入相同的会话启动自动更新。 此选择加入仅适用于交互式会话和 `-p` 会话 - SDK 和服务器会话不会自动更新。 它会遵循你自己的用户设置或受管控的（MDM/服务器）设置，但存储库级 `autoUpdate` 设置会被接受但忽略——它不能为某个市场启用自动更新，也不能将自动更新重定向到该市场。 在同名冲突时，内置的第一方市场项优先生效，其次是托管条目（它会替换整个同名的用户条目，因此如果托管条目中没有 `"autoUpdate": true`，就会移除用户的选择启用），最后才是用户自己的条目。 请参阅 [存储库设置](/zh/copilot/reference/copilot-cli-reference/cli-config-dir-reference#repository-settings-githubcopilotsettingsjson)。

在交互模式下，当上游有新版本可用时，`/plugin` 会标记安装的插件或市场，并从仪表板提供**更新**操作以拉取它。

### `copilot plugin marketplace`（别名 `marketplaces`）子命令

内置 `awesome-copilot` 默认市场随运行时一起提供，无法删除。

| 子命令                            | 说明                                              |
| ------------------------------ | ----------------------------------------------- |
| `list [--json]`                | 列出每个已注册的市场，包括内置的默认市场                            |
| `add SOURCE`                   | 添加应用市场（`owner/repo`、`owner/repo#ref`、URL 或本地路径） |
| `remove NAME [--force]`        | 删除应用市场；`--force` 还会卸载从该市场安装的插件                  |
| `browse NAME [--json]`         | 列出市场目录提供的插件                                     |
| `update [NAME]` （别名 `refresh`） | 刷新某个市场的插件目录；如果省略 `NAME`，则刷新全部市场的插件目录            |

当远程市场的 HTTPS 身份验证失败或获取插件失败时，CLI 会使用你已登录账户的 GitHub 令牌重试一次。 如果重试也失败，请运行 `/login`。

在交互模式下，运行 `/plugin marketplace update [NAME]`（别名 `/plugin marketplace refresh`），或者在 <kbd></kbd> 仪表板的 `/plugin` 视图中按 **R**，以刷新所有已注册市场的目录。

## `plugin.json`

所有插件都由一个插件目录组成，该目录中包含一个名为 `plugin.json` 的清单文件。 代理插件要求清单文件位于插件根目录下。 根据规范 §5.1，以 Agent Plugins 为目标的根 `plugin.json` 优先于 `.plugin/plugin.json` 和 `.claude-plugin/plugin.json`。 旧插件支持 [文件位置](#file-locations)中列出的替代位置。 有关共享格式的详细信息，请参阅 [插件与应用市场参考](/zh/copilot/reference/plugin-and-marketplace-reference)。 有关 CLI 创作指南，请参阅 [为 GitHub Copilot CLI 创建插件](/zh/copilot/how-tos/copilot-cli/customize-copilot/plugins-creating)。

Copilot CLI 同时支持旧插件清单和代理插件清单。
Copilot CLI识别 Agent Plugins（开放插件规范）v1.0.0（`$schema`）和 v1.1.0（`https://agent-plugins.org/schemas/1.1.0/plugin.schema.json`）的规范标准值 `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`，从而使插件采用 Agent Plugins 语义。 没有其中一个确切值的清单使用旧格式并像以前一样加载。 如果插件声明了不支持的代理插件版本 Copilot CLI ，CLI 将拒绝该插件，而不是以无提示方式回退到旧模式。 拒绝的插件不提供挂钩、LSP 服务器、MCP 服务器、技能、命令、代理、规则或扩展目录。

### 代理插件 1.0 清单字段

代理插件 1.0 定义了一个封闭的清单模式。 有关完整的格式要求，请参阅 [代理插件 1.0 规范](https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.0.0.md)。

允许以下字段：

| 领域            | 类型     | 必需 | 说明                                                         |
| ------------- | ------ | -- | ---------------------------------------------------------- |
| `$schema`     | 字符串    | 是的 | 必须是公认的 `$schema` 代理插件 URL（v1.0.0 或 v1.1.0）。 不支持的代理插件版本被拒绝。 |
| `name`        | 字符串    | 是的 | 插件名称。 请参阅 [名称约束](#name-constraints)。                       |
| `version`     | 字符串    | 否  | 版本字符串。 建议使用语义版本控制。                                         |
| `description` | 字符串    | 否  | 简要说明。                                                      |
| `author`      | 对象     | 否  | 可选的 `name`、`email` 和 `url` 字符串字段。                          |
| `homepage`    | 字符串    | 否  | 插件主页或文档。                                                   |
| `repository`  | 字符串    | 否  | 源存储库。                                                      |
| `license`     | 字符串    | 否  | 许可证标识符。 建议使用 SPDX 标识符。                                     |
| `keywords`    | 字符串\[] | 否  | 搜索和发现关键词。                                                  |
| `extensions`  | 对象     | 否  | 以反向域名命名空间为键的客户端特定数据。                                       |

对于未知的顶级字段，会报告并将其忽略。 组件路径字段，例如`agents`、`skills`、`hooks`和`mcpServers``lspServers`不是代理插件 1.0 清单字段。

#### 名称约束

代理插件 1.0 名称必须：

* 包含 1 到 64 个字符。
* 仅包含小写 ASCII 字母、数字、连字符和句点。
* 以字母数字字符开头和结尾。
* 不包含 `--` 或 `..`。

#### 组件

代理插件 1.0 定义了两种可移植组件类型：

* `SKILL.md` 的包含 `skills/` 文件的直接子目录中的技能。
* 位于插件根目录中的 `mcp.json` MCP 服务器。

这些位置是固定的，无法在 `plugin.json` 中进行配置。 技能仅从`skills/`加载——不会回退到根`SKILL.md`（旧版插件在不存在`SKILL.md`目录时，会回退到根`skills/`） 根节点`mcp.json`必须在其`plugin.json`字段中声明一个可识别的 Agent Plugins`$schema` 版本（与`$schema`中的版本相同）。 顶层封装采用封闭结构，并且会根据各自的传输模式对每个服务器条目进行验证；无效的服务器条目会被分别跳过，而有效的条目仍会加载。 CLI 接受`stdio`和 `streamable-http``sse` MCP 传输名称。

对于 `stdio` 服务器，CLI 在子进程环境中提供了 `PLUGIN_ROOT` 和 `PLUGIN_DATA`。 它会在服务器的 `${PLUGIN_DATA}`、`CLAUDE_PLUGIN_DATA` 值以及 `COPILOT_PLUGIN_DATA` 中展开 `args` 和 `env`（以及 `cwd` 和 `${PLUGIN_ROOT}` 别名）。
`PLUGIN_DATA` 指向已安装插件的持久可写目录。 远程 `http`、`sse` 和 `streamable-http` 服务器配置值会按字面值原样传递，不进行占位符或环境变量展开。

代理插件 1.0 不定义可移植代理、挂钩、命令、规则或 LSP 服务器。 这些仍然是针对特定客户的。 特定于客户端的清单数据应置于 `extensions` 中，并以反向域名命名空间为键。 特定于客户端的文件属于具有相同命名空间的顶级目录。 客户端忽略它们不支持的命名空间。

Copilot CLI 从 `com.github.copilot` 目录中读取其客户端特定组件：

| 组分      | 货位                                    |
| ------- | ------------------------------------- |
| 自定义代理   | `com.github.copilot/agents/`          |
| / 命令    | `com.github.copilot/commands/`        |
| 规则      | `com.github.copilot/rules/`           |
| 钩子      | `com.github.copilot/hooks/hooks.json` |
| LSP 服务器 | `com.github.copilot/lsp.json`         |

这些位置仅适用于代理插件 1.0 插件。 旧插件继续使用自己的组件位置和清单路径字段。

### 代理插件 1.0 `plugin.json` 文件示例

```json copy
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "my-dev-tools",
  "description": "React development utilities",
  "version": "1.2.0",
  "author": {
    "name": "Jane Doe",
    "email": "jane@example.com"
  },
  "license": "MIT",
  "keywords": ["react", "frontend"]
}
```

### 旧版清单字段

#### 必填字段

| 领域     | 类型  | 说明                                    |
| ------ | --- | ------------------------------------- |
| `name` | 字符串 | Kebab 大小写插件名称（仅字母、数字和连字符）。 最多 64 个字符。 |

#### 可选元数据字段

| 领域                                     | 类型     | 说明                  |
| -------------------------------------- | ------ | ------------------- |
| `description`                          | 字符串    | 简要说明。 最大 1024 个字符。  |
| `version`                              | 字符串    | 语义版本（例如 `1.0.0`， ）。 |
| `author`                               | 对象     |                     |
| `name` （必需）、 `email` （可选）、 `url` （可选）。 |        |                     |
| `homepage`                             | 字符串    | 插件主页 URL。           |
| `repository`                           | 字符串    | 源存储库 URL。           |
| `license`                              | 字符串    | 许可证标识符（例如， `MIT`）。  |
| `keywords`                             | 字符串\[] | 搜索关键字。              |
| `category`                             | 字符串    | 插件类别。               |
| `tags`                                 | 字符串\[] | 其他标记。               |

#### 组件路径字段

这些命令告知 CLI 在何处查找插件的组件。 所有选项都是可选的。 如果省略，CLI 将使用默认约定。

| 领域           | 类型                     | 默认        | 说明                                                                                                                     |
| ------------ | ---------------------- | --------- | ---------------------------------------------------------------------------------------------------------------------- |
| `agents`     | 字符串 \| 字符串\[]          | `agents/` | 智能体目录的路径（`.agent.md` 文件）。                                                                                              |
| `skills`     | 字符串 \| 字符串\[]          | `skills/` | 技能目录的路径（`SKILL.md` 文件）。                                                                                                |
| `commands`   | 字符串 \| 字符串\[]          | —         | 命令目录路径。                                                                                                                |
| `hooks`      | string \| 对象           | —         | 挂钩配置文件或内联挂钩对象的路径。                                                                                                      |
| `extensions` | 字符串 \| string\[] \| 对象 | —         | 扩展目录的路径。 使用 `{ paths: [...], exclusive: true }` 可禁用内置扩展。 在 [代理插件 1.0 清单中](#agent-plugins-10-manifest-fields)，此字段的含义不同。 |
| `mcpServers` | string \| 对象           | —         | MCP 配置文件的路径（例如 `.mcp.json`），或内联服务器定义。                                                                                  |
| `lspServers` | string \| 对象           | —         | 指向 LSP 配置文件的路径，或内联服务器定义。                                                                                               |

例如，使用默认位置的旧插件可以具有以下结构：

```text
my-plugin/
├── plugin.json
├── agents/
│   └── helper.agent.md
├── skills/
│   └── deploy/
│       └── SKILL.md
├── hooks.json
└── .mcp.json
```

可以使用其他清单位置并配置组件路径。 有关所有受支持的路径和发现顺序，请参阅 [文件位置](#file-locations)。

#### 插件随附的代理 MCP 服务器

内置于插件中的代理可以在其前置元数据中声明自己的 `mcp-servers`，将 MCP 服务器的作用范围限定为仅该代理使用，而不是通过插件共享的 `mcpServers` 配置将其暴露出去。 在该`mcp-servers`块中， `${PLUGIN_ROOT}` （或其`${CLAUDE_PLUGIN_ROOT}``${COPILOT_PLUGIN_ROOT}`/别名）扩展到插件的根目录，因此服务器`command`或`args`可以指向与插件捆绑的脚本：

```markdown
---
name: Plugin Linter
description: Runs the plugin's bundled linter via its own MCP server
mcp-servers:
    plugin-linter:
        command: node
        args: ["${PLUGIN_ROOT}/tools/serve.js"]
        tools: ["*"]
---

You are a linting specialist for this plugin's bundled rules.
```

此替换仅适用于插件随附的代理自身的 frontmatter 中的 `mcp-servers`——不适用于 `${PLUGIN_DATA}`，也不适用于服务器的环境变量。 工作区和用户代理都没有插件根目录，因此其前置元数据保持不变。

### LSP 服务器配置

若要在插件中包含 LSP（语言服务器协议）服务器，请在插件目录中创建`lsp-config/servers.json`文件，或使用该`lspServers`字段指定路径或内联对象`plugin.json`。

示例 `lsp-config/servers.json`（或通过 `lspServers` 在 `plugin.json` 中内联）：

```json
{
    "lspServers": {
        "my-lsp": {
            "command": "my-language-server",
            "fileExtensions": { ".myext": "mylang" }
        }
    }
}
```

对于跨平台支持，请使用`bash`，而不是`powershell``command`：

```json
{
    "lspServers": {
        "my-lsp": {
            "bash": "${PLUGIN_ROOT}/scripts/start-lsp.sh",
            "powershell": "${PLUGIN_ROOT}/scripts/start-lsp.ps1",
            "fileExtensions": { ".myext": "mylang" }
        }
    }
}
```

| 领域                      | 类型     | 必需 | 说明                                                      |
| ----------------------- | ------ | -- | ------------------------------------------------------- |
| `command`               | 字符串    | \* | 用于启动语言服务器的可执行文件。                                        |
| `bash`                  | 字符串    | \* | 用于启动服务器的 Bash 脚本（Linux/macOS）：通过 `bash -c SCRIPT`. 执行 。 |
| `powershell`            | 字符串    | \* | 用于启动服务器（Windows;）的 PowerShell 脚本通过 `pwsh -c SCRIPT` 执行。 |
| `cwd`                   | 字符串    | 否  | 工作目录。 相对于配置文件的绝对路径或相对路径。 支持 `${PLUGIN_ROOT}`。           |
| `args`                  | 字符串\[] | 否  | 传递给 `command` 的参数（对 `bash` 和 `powershell` 会被忽略）。        |
| `env`                   | 对象     | 否  | 在生成服务器时要设置的环境变量。                                        |
| `fileExtensions`        | 对象     | 是的 | 文件扩展名到语言 ID 的映射（例如 `{ ".ts": "typescript" }`）。          |
| `rootUri`               | 字符串    | 否  | 项目根目录相对于 git 根目录（默认值：`.`）。                              |
| `initializationOptions` | 任意     | 否  | 在 LSP `initialize` 请求中发送到服务器的选项。                        |

(\*) `command`、`bash`或`powershell`中至少有一项为必填项。 如果同时指定了 `bash` 和 `powershell`，则会自动选择适合平台的一个（Windows上的 PowerShell、Bash 其他地方）。

使用 `${PLUGIN_ROOT}` 引用插件目录中的路径。

## `marketplace.json`

可以通过创建一个 `marketplace.json` 文件并将其保存到 `.github/plugin/` 存储库的目录来创建插件市场，供用户用来发现和安装插件。 还可以将 `marketplace.json` 文件存储在本地文件系统中。 例如，将文件保存为 `/PATH/TO/my-marketplace/.github/plugin/marketplace.json` 允许你使用以下命令将其添加到 CLI：

```shell
copilot plugin marketplace add /PATH/TO/my-marketplace
```

> [!NOTE]
> Copilot CLI 还会在 `.claude-plugin/` 目录中查找 `marketplace.json` 文件。

有关详细信息，请参阅“[在 GitHub 上创建和共享插件市场](/zh/copilot/how-tos/copilot-on-github/customize-copilot/create-and-share-plugin-marketplaces)”。

### 示例 `marketplace.json` 文件

```json copy
{
  "name": "my-marketplace",
  "owner": {
    "name": "Your Organization",
    "email": "plugins@example.com"
  },
  "metadata": {
    "description": "Curated plugins for our team",
    "version": "1.0.0"
  },
  "plugins": [
    {
      "name": "frontend-design",
      "description": "Create a professional-looking GUI ...",
      "version": "2.1.0",
      "source": "./plugins/frontend-design"
    },
    {
      "name": "security-checks",
      "description": "Check for potential security vulnerabilities ...",
      "version": "1.3.0",
      "source": "./plugins/security-checks"
    }
  ]
}
```

> [!NOTE]
> 每个插件的 `source` 字段值是插件目录的路径，相对于存储库的根目录。 不需要在路径的开头使用 `./` 。 例如，`"./plugins/plugin-name"` 和 `"plugins/plugin-name"` 指向同一目录。

### `marketplace.json` 字段

#### 顶级字段

| 领域                            | 类型  | 必需 | 说明                                                                                           |
| ----------------------------- | --- | -- | -------------------------------------------------------------------------------------------- |
| `name`                        | 字符串 | 是的 | 串式命名法的市场名称。 最大 64 个字符。 对于 `acme.tools` 插件，也接受使用点号（例如，[](#agent-plugins-10-manifest-fields)）。 |
| `owner`                       | 对象  | 是的 |                                                                                              |
| `{ name, email? }` — 市场所有者信息。 |     |    |                                                                                              |
| `plugins`                     | 数组  | 是的 | 插件条目列表（请参阅下表）。                                                                               |
| `metadata`                    | 对象  | 否  | `{ description?, version?, pluginRoot? }`                                                    |

#### 插件输入字段（数组中的 `plugins` 对象）

| 领域            | 类型            | 必需 | 说明                                                                                               |
| ------------- | ------------- | -- | ------------------------------------------------------------------------------------------------ |
| `name`        | 字符串           | 是的 | kebab-case 插件名称。 最大 64 个字符。 句点（.）也适用于 [Agent Plugins 1.0](#agent-plugins-10-manifest-fields) 插件。 |
| `source`      | string \| 对象  | 是的 | 获取插件的途径（相对路径、GitHub 或 URL）。                                                                      |
| `description` | 字符串           | 否  | 插件说明。 最大 1024 个字符。                                                                               |
| `version`     | 字符串           | 否  | 插件版本。                                                                                            |
| `author`      | 对象            | 否  | `{ name, email?, url? }`                                                                         |
| `homepage`    | 字符串           | 否  | 插件主页 URL。                                                                                        |
| `repository`  | 字符串           | 否  | 源存储库 URL。                                                                                        |
| `license`     | 字符串           | 否  | 许可证标识符。                                                                                          |
| `keywords`    | 字符串\[]        | 否  | 搜索关键字。                                                                                           |
| `category`    | 字符串           | 否  | 插件类别。                                                                                            |
| `tags`        | 字符串\[]        | 否  | 其他标记。                                                                                            |
| `commands`    | 字符串 \| 字符串\[] | 否  | 命令目录路径。                                                                                          |
| `agents`      | 字符串 \| 字符串\[] | 否  | 代理目录路径。                                                                                          |
| `skills`      | 字符串 \| 字符串\[] | 否  | 技能目录路径。                                                                                          |
| `hooks`       | string \| 对象  | 否  | 挂钩配置的路径或内联挂钩对象。                                                                                  |
| `mcpServers`  | string \| 对象  | 否  | 安装插件时要激活的 MCP 服务器。 接受内联服务器映射，或 JSON 配置文件路径。 当插件源未交付自己的 MCP 配置时使用。                                |
| `lspServers`  | string \| 对象  | 否  | LSP 配置或内联服务器定义的路径。                                                                               |
| `strict`      | 布尔            | 否  | 当 `true`（默认值）时，插件必须符合完整的架构和验证规则。 当 `false` 时，使用宽松验证，允许更大的灵活性，特别是对于直接安装或旧版插件。                     |

#### 插件源类型

`source`插件条目上的字段接受相对路径字符串，或描述GitHub存储库或 Git URL 源的对象：

```json
{
    "source": {
        "source": "github",
        "repo": "owner/repo",
        "ref": "v1.0.0",
        "path": "plugins/my-plugin"
    }
}
```

除了`github``url`（或而不是）`sha`外，源类型还接受可选`ref`字段以将安装固定到确切提交：

```json
{
    "source": {
        "source": "github",
        "repo": "owner/repo",
        "sha": "a94a8fe5ccb19ba61c4c0873d391e987982fbbd3",
        "path": "plugins/my-plugin"
    }
}
```

`sha` 必须是完整的 40 个字符的提交 SHA 值。 固定到某个 `sha`，以实现可重现的安装，并且不受强制推送或标签/分支变动的影响。

## 文件位置

| 物品                                                                                                                            | 路径                                                                                                                                                                                                                                            |
| ----------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 已安装的插件                                                                                                                        |                                                                                                                                                                                                                                               |
| `~/.copilot/installed-plugins/MARKETPLACE/PLUGIN-NAME` （通过市场安装）和 `~/.copilot/installed-plugins/_direct/SOURCE-ID/` （直接安装）     |                                                                                                                                                                                                                                               |
| 市场缓存                                                                                                                          | 平台缓存目录： `~/.cache/copilot/marketplaces/` （Linux）、 `~/Library/Caches/copilot/marketplaces/` （macOS）。 可使用 `COPILOT_CACHE_HOME` 覆盖。                                                                                                              |
| 插件清单                                                                                                                          | 代理插件（v1.0.0 或 v1.1.0）： `plugin.json` 在插件根目录中。 根据规范第 5.1 节，面向代理插件的根清单优先于 `.plugin/plugin.json` 和 `.claude-plugin/plugin.json`。 旧插件： `.plugin/plugin.json`、 `plugin.json`、 `.github/plugin/plugin.json`或 `.claude-plugin/plugin.json` （按此顺序选中）。 |
| 市场清单                                                                                                                          |                                                                                                                                                                                                                                               |
| `marketplace.json`、 `.plugin/marketplace.json`、 `.github/plugin/marketplace.json`或 `.claude-plugin/marketplace.json` （按此顺序选中） |                                                                                                                                                                                                                                               |
| Agents                                                                                                                        | 旧版插件：`agents/`（默认，可在清单文件中覆盖）。                                                                                                                                                                                                                 |
| 技能                                                                                                                            | 代理插件：`skills/`（已修复，不再回退到 root `SKILL.md`）。 旧版插件：`skills/`（默认，可在清单文件中覆盖）；如果不存在 `SKILL.md` 目录，则回退到根级 `skills/`。                                                                                                                                 |
| 挂钩配置                                                                                                                          | 旧插件： `hooks.json` 或 `hooks/hooks.json`。                                                                                                                                                                                                       |
| MCP 配置                                                                                                                        | 代理插件： `mcp.json`. 旧插件：`.mcp.json`、`.github/mcp.json`，或 `mcpServers` 清单字段。                                                                                                                                                                     |
| LSP 配置                                                                                                                        | 旧插件： `lsp.json` 或 `.github/lsp.json`。                                                                                                                                                                                                         |
| 插件数据                                                                                                                          | 对于代理插件 1.0 MCP 服务器， `${PLUGIN_DATA}` （也可用 `${COPILOT_PLUGIN_DATA}` 和 `${CLAUDE_PLUGIN_DATA}`）指向每个已安装插件唯一的持久可写目录。 将此用于特定于插件的运行时数据，而不是安装插件缓存目录中的路径。                                                                                             |

## 加载顺序和优先级

如果安装多个插件，则某些自定义代理、技能、MCP 服务器或通过 MCP 服务器提供的工具可能具有重复的名称。 在这种情况下，CLI 会根据优先顺序确定要使用的组件。

* **智能体和技能**采用“先找到者优先”的优先级。

  如果项目级自定义代理或技能的名称或 ID 与所安装的插件中的名称或 ID 相同，则插件中的代理或技能将被无提示忽略。 该插件无法替代项目级或个人配置。 自定义代理使用其 ID 删除重复数据，该 ID 派生自其文件名（例如，如果文件命名 `reviewer.agent.md`，则代理 ID 为 `reviewer`）。 技能通过其在 `SKILL.md` 文件中的名称字段进行去重。

* **MCP 服务器** 使用最后胜出优先权。

  如果安装一个插件，该插件使用与已安装的 MCP 服务器相同的服务器名称来定义 MCP 服务器，则插件的定义优先。 可以使用 `--additional-mcp-config` 命令行选项替代使用插件安装的相同名称的 MCP 服务器配置。 如果两个或多个插件声明具有相同名称的 MCP 服务器，CLI 将使用上次加载的插件中的版本，并显示一个警告，命名每个先前定义的插件。

* **内置工具和智能体**始终存在，不能被用户定义的组件覆盖。

下图说明了加载顺序和优先规则。

```text
┌──────────────────────────────────────────────────────────────────┐
│  BUILT-IN - HARDCODED, ALWAYS PRESENT                            │
│  • tools: bash, view, apply_patch, glob, rg, task, ...           │
│  • agents: explore, task, code-review, general-purpose, research │
└────────────────────────┬─────────────────────────────────────────┘
                         │
  ┌──────────────────────▼──────────────────────────────────────────────┐
  │  CUSTOM AGENTS - FIRST LOADED IS USED (dedup by ID)                 │
  │  1. ~/.copilot/agents/           (user, .github convention)         │
  │  2. <project>/.github/agents/    (project)                          │
  │  3. <parents>/.github/agents/    (inherited, monorepo)              │
  │  4. <project>/.claude/agents/    (project)                          │
  │  5. <parents>/.claude/agents/    (inherited, monorepo)              │
  │  6. <add-dir>/.github/agents/    (added root, --add-dir)            │
  │  7. PLUGIN: agents/ dirs         (plugin, by install order)         │
  │  8. Remote org/enterprise agents (remote, via API)                  │
  └──────────────────────┬──────────────────────────────────────────────┘
                         │
  ┌──────────────────────▼──────────────────────────────────────────────┐
  │  AGENT SKILLS - FIRST LOADED IS USED (dedup by name)                │
  │  1. <project>/.github/skills/        (project)                      │
  │  2. <project>/.agents/skills/        (project)                      │
  │  3. <project>/.claude/skills/        (project)                      │
  │  4. <parents>/.github/skills/ etc.   (inherited)                    │
  │  5. ~/.copilot/skills/               (personal-copilot)             │
  │  6. ~/.agents/skills/                (personal-agents)              │
  │  7. PLUGIN: skills/ dirs             (plugin)                       │
  │  8. COPILOT_SKILLS_DIRS env + config (custom)                       │
  │  --- then commands (.claude/commands/), skills override commands ---│
  └──────────────────────┬──────────────────────────────────────────────┘
                         │
  ┌──────────────────────▼──────────────────────────────────────────────┐
  │  MCP SERVERS - LAST LOADED IS USED (dedup by server name)           │
  │  1. ~/.copilot/mcp-config.json       (lowest priority)              │
  │  2. PLUGIN: MCP configs              (plugins)                      │
  │  3. --additional-mcp-config flag     (highest priority)             │
  └─────────────────────────────────────────────────────────────────────┘
```

## 延伸阅读

* [关于企业管理的插件标准](/zh/copilot/concepts/enterprise/plugin-standards)
* [GitHub Copilot CLI](/zh/copilot/how-tos/copilot-cli)
* [GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference)
* [GitHub Copilot 命令行界面编程参考](/zh/copilot/reference/copilot-cli-reference/cli-programmatic-reference)