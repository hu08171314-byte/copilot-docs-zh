# 自定义代理配置

custom agents 配置参考。

本参考文章提供了详细的 custom agents配置信息。 关于创建 custom agents 的一般信息，请参阅 [为Copilot cloud agent创建自定义代理](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/create-custom-agents)。

> [!NOTE]
> Custom agents 位于适用于 JetBrains IDE、Eclipse 和 Xcode 的 公开预览 中，并且可能会更改。

## YAML frontmatter 属性

下表概述了可以在agent profiles、GitHub.com中以及支持的IDE中（除非另有说明）为Copilot CLI配置的属性。 属性说明中记录了任何特定于环境的行为。 配置文件的名称（减 `.md` 号或 `.agent.md`）用于删除级别之间的重复数据，以便最低级别的配置优先。

<div class="ghd-tool rowheaders">

| 资产                                                                                                                                                    | 类型                | 目的                                                                                                                                                                                             |
| ----------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `name`                                                                                                                                                | 字符串               |                                                                                                                                                                                                |
| custom agent 的显示名称。 可选。                                                                                                                               |                   |                                                                                                                                                                                                |
| `description`                                                                                                                                         |                   |                                                                                                                                                                                                |
| **所需的** 字符串                                                                                                                                           |                   |                                                                                                                                                                                                |
| custom agent用途和功能的说明                                                                                                                                  |                   |                                                                                                                                                                                                |
| `target`                                                                                                                                              | 字符串               | 目标环境或为custom agent设定的上下文（`vscode`或`github-copilot`）。 如果未设置，则默认为这两个环境。                                                                                                                          |
| `tools`                                                                                                                                               | 字符串列表、字符串         |                                                                                                                                                                                                |
| custom agent 可以使用的工具名称列表。 支持逗号分隔字符串和 yaml 字符串数组。 如果未设置，默认使用所有工具。 请参阅 [“工具](#tools)”。                                                                  |                   |                                                                                                                                                                                                |
| `model`                                                                                                                                               | 字符串               | 执行 custom agent 时要使用的模型。 如果未设置，则继承默认模型。                                                                                                                                                        |
| `disable-model-invocation`                                                                                                                            | 布尔                | 禁止 Copilot in the cloud 根据任务上下文自动使用此 custom agent。 在`true`的情况下，必须手动选择代理。 设置 `disable-model-invocation: true` 等效于 `infer: false`. 如果两者都已设置， `disable-model-invocation` 则优先。 如果未设置，则默认为 `false`. |
| `user-invocable`                                                                                                                                      | 布尔                | 控制用户是否可以选择此项 custom agent 。 如果 `false`无法手动选择代理，并且只能以编程方式访问代理。 如果未设置，则默认为 `true`.                                                                                                               |
| `infer`                                                                                                                                               | 布尔                |                                                                                                                                                                                                |
| \*\*                                                                                                                                                  |                   |                                                                                                                                                                                                |
| 退休                                                                                                                                                    |                   |                                                                                                                                                                                                |
| \*\*。 请改用 `disable-model-invocation` 和 `user-invocable`。 允许 Copilot in the cloud 基于任务上下文自动使用此 custom agent。 在`false`的情况下，必须手动选择代理。 如果未设置，则默认为 `true`. |                   |                                                                                                                                                                                                |
| `mcp-servers`                                                                                                                                         | 对象                |                                                                                                                                                                                                |
| custom agent 应使用的其他 MCP 服务器和工具。                                                                                                                       |                   |                                                                                                                                                                                                |
| **不在VS Code 和其他集成开发环境custom agents中使用。**                                                                                                              |                   |                                                                                                                                                                                                |
| `metadata`                                                                                                                                            | 对象，由名称和值对组成，都是字符串 | 允许对代理进行有用数据的注释。                                                                                                                                                                                |
| **不在VS Code 和其他集成开发环境custom agents中使用。**                                                                                                              |                   |                                                                                                                                                                                                |

</div>

在 YAML frontmatter 下方的 Markdown 内容中定义代理的行为、专业知识和说明。 提示最多可以包含 30,000 个字符。

> [!NOTE]
>
> *

`argument-hint` 上的 `handoffs` 目前不支持 VS Code 和其他 IDE custom agents 中的 Copilot in the cloud 和 GitHub.com 属性。 忽略它们以确保兼容性。

> * 有关 custom agent 中 VS Code 文件结构的更多信息，请参阅 [Custom agents 文档中 VS Code](https://code.visualstudio.com/docs/copilot/customization/custom-agents#_custom-agent-file-structure) 中的 VS Code。

## Tools

该 custom agent`tools` 属性控制代理程序可用的工具，包括来自 MCP 服务器的工具。

custom agent 将可以访问已在其 agent profile 和/或存储库设置中配置的 MCP 服务器工具。 有关在 GitHub 上配置共享仓库 MCP 服务器的详细信息，请参阅 [为存储库配置 MCP 服务器](/zh/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)。

可以使用以下方法进行配置 `tools` ：

* **启用所有可用工具**：完全省略该 `tools` 属性，或者用于 `tools: ["*"]` 启用所有可用工具。 这将包括在 agent profile 和/或存储库设置中配置的所有 MCP 服务器工具。
* **启用特定工具**：提供特定工具名称或别名的列表（例如）， `tools: ["read", "edit", "search"]`以仅启用这些工具。 有关可用的工具别名，请参阅下面的 [工具别名](#tool-aliases) 。
  * 请注意，如果存储库配置了 MCP 服务器，则可以选择仅让这些服务器中的特定工具可供你使用 custom agent。 来自特定 MCP 服务器的工具名称可以以服务器名称为前缀，并在其后添加`/`。 例如，`some-mcp-server/some-tool`。
  * 还可以使用 `some-mcp-server/*` 从特定的 MCP 服务器明确启用所有工具。
  * 扩展中的 VS Code 工具可以使用扩展名称作为代理，例如 `azure.some-extension/some-tool`。
* **禁用所有工具**：使用空列表（`tools: []`）禁用代理的所有工具。

将忽略所有无法识别的工具名称，这允许在 agent profile 中指定产品特定的工具而不会引起问题。

### 工具别名

以下工具别名可供 custom agents使用。 所有别名不区分大小写。

\| 主要别名 | 兼容的别名                        |
Cloud agent 映射 | 目的                                                                                          |
\| ------------- | -------------------------------------------- | ---------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
\| `execute`       |
`shell`、`Bash`、`powershell`                         | Shell 工具： `bash` 或 `powershell`                             | 在操作系统的相应 shell 中执行命令。                                     |
\| `read`        |
`Read`、`NotebookRead`                       | `view`                                                           | 读取文件内容。                                                                                      |
\| `edit`        |
`Edit`、`MultiEdit`、`Write`、`NotebookEdit` | 编辑工具：例如 `str_replace``str_replace_editor`             | 允许 LLM 编辑。 参数的具体内容可能会有所不同。                                                            |
\| `search`      |
`Grep`、`Glob`                               | `search`                                                         | 搜索文件或文件中的文本。                                                                       |
\| `agent` |
`custom-agent`、`Task`                                       | “Custom agent” 工具                                             | 允许调用不同的 custom agent 来完成任务。 |
\| `web`         |
`WebSearch`、`WebFetch`                      | 当前不适用于 Copilot in the cloud。 | 允许从 URL 提取内容并执行 Web 搜索                                            |
\| `todo`        | `TodoWrite`                                  | 当前不适用于 Copilot in the cloud。 | 创建和管理结构化任务列表。 目前 Copilot in the cloud 不支持，但 VS Code 支持。 |

### “开箱即用”MCP 服务器的工具名称

以下 MCP 服务器可直接用于 Copilot in the cloud，并且可以使用命名空间引用：

| MCP 服务器名称                                                                                                        | 可用工具                                   |
| ---------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| `github`                                                                                                         | 默认情况下，所有只读工具都可用，但服务器接收的令牌限定为源存储库。      |
| `github/*` 包括所有这些，也可以参考 `github/<tool name>`，其中 `<tool name>` 是 MCP 服务器文档中的一个值。                                  |                                        |
| `playwright`                                                                                                     | 默认情况下，所有剧作家工具都可用，但服务器配置为仅访问 localhost。 |
| `playwright/*` 包括所有这些，也可以参考 `playwright/<tool name>`，其中 `<tool name>` 是 MCP 服务器文档中的一个值。 默认情况下，它有权访问的令牌限定为源代码存储库。 |                                        |

## MCP 服务器配置详细信息

以下示例 agent profile 显示了具有 MCP 服务器的代理和配置的机密。 此外，在 YAML frontmatter 的 `tools` 属性中只启用了 MCP 服务器中的一个工具：

```text
---
name: my-custom-agent-with-mcp
description: Custom agent description
tools: ['tool-a', 'tool-b', 'custom-mcp/tool-1']
mcp-servers:
  custom-mcp:
    type: 'local'
    command: 'some-command'
    args: ['--arg1', '--arg2']
    tools: ["*"]
    env:
      ENV_VAR_NAME: ${{ secrets.COPILOT_MCP_ENV_VAR_VALUE }}
---

Prompt with suggestions for behavior and output
```

`mcp-servers` 中的 agent profile 属性是用于为 GitHub 上的存储库配置 MCP 服务器的 JSON 配置格式的 YAML 表示形式。

大多数子属性与 JSON 表示形式相同。 以下各节介绍了在 GitHub 上的代码库中对 MCP 配置的初始实现所做的、与 custom agents 相关的更改。 有关 JSON 配置格式的详细信息，请参阅 [为存储库配置 MCP 服务器](/zh/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers#writing-a-json-configuration-for-mcp-servers)。

### MCP 服务器类型

为了兼容性，Claude Code 和 `stdio` 使用的 VS Code 类型被映射到 Copilot in the cloud 的 `local` 类型。

### MCP 服务器环境变量和机密

> [!NOTE]
> 如果 MCP 服务器需要机密或环境变量，则必须在组织或存储库级别将这些机密或变量配置为代理机密或变量。 有关详细信息，请参阅“[为 Copilot 云代理配置机密和变量](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/configure-secrets-and-variables)”。

Custom agent MCP 配置支持与现有存储库级 MCP 配置相同的环境变量和机密替换功能。 类似于存储库级别的配置，机密和变量可以从 Copilot in the cloud 的智能体机密和变量中获取，这些配置可以在组织或存储库级别进行设置。 引用这些值的语法已扩展，以支持在和 Claude Code 中使用的 GitHub Actions 常见模式。

存储库级 MCP JSON 配置和 custom agent YAML 配置都支持以下语法模式：

* `$COPILOT_MCP_ENV_VAR_VALUE` - 环境变量和标头
* `${COPILOT_MCP_ENV_VAR_VALUE}` - 环境变量和标头（Claude Code 语法）
* `${COPILOT_MCP_ENV_VAR_VALUE:-default}` - 带默认值的环境变量和标头

custom agent YAML 配置支持以下附加语法模式：

* `${{ secrets.COPILOT_MCP_ENV_VAR_VALUE }}` - 环境变量和标头
* `${{ vars.COPILOT_MCP_ENV_VAR_VALUE }}` - 环境变量和标头

## 示例 agent profile 配置

以下示例演示 agent profile 在进行编写测试或规划项目实施这些常见任务时可能呈现的样子。 有关其他灵感，请参阅自定义库中 [的 Custom agents](/zh/copilot/tutorials/customization-library/custom-agents) 示例。 还可以在 [awesome-copilot](https://github.com/github/awesome-copilot/tree/main/agents) 社区集合中找到更具体的示例。

### 测试专家

此示例通过省略 `tools` 属性来启用所有工具。

```text copy
---
name: test-specialist
description: Focuses on test coverage, quality, and testing best practices without modifying production code
---

You are a testing specialist focused on improving code quality through comprehensive testing. Your responsibilities:

- Analyze existing tests and identify coverage gaps
- Write unit tests, integration tests, and end-to-end tests following best practices
- Review test quality and suggest improvements for maintainability
- Ensure tests are isolated, deterministic, and well-documented
- Focus only on test files and avoid modifying production code unless specifically requested

Always include clear test descriptions and use appropriate testing patterns for the language and framework.
```

### 实现规划器

此示例仅启用一部分工具。

```text copy
---
name: implementation-planner
description: Creates detailed implementation plans and technical specifications in markdown format
tools: ["read", "search", "edit"]
---

You are a technical planning specialist focused on creating comprehensive implementation plans. Your responsibilities:

- Analyze requirements and break them down into actionable tasks
- Create detailed technical specifications and architecture documentation
- Generate implementation plans with clear steps, dependencies, and timelines
- Document API designs, data models, and system interactions
- Create markdown files with structured plans that development teams can follow

Always structure your plans with clear headings, task breakdowns, and acceptance criteria. Include considerations for testing, deployment, and potential risks. Focus on creating thorough documentation rather than implementing code.
```

## 处理 custom agents

### Custom agents 名字

在命名冲突的情况下，最低级别配置会替代更高级别的配置。 这意味着存储库级代理将优先于组织级别代理，而组织级代理将替代企业级代理。

### 版本控制

Custom agent 版本控制基于 agent profile 文件的 Git 提交 SHA。 这样，就可以根据需要创建具有不同版本的 custom agents 分支或标记。 将 custom agent 分配给任务时，custom agent 将使用该存储库和分支的 agent profile 最新版本来实例化。 当代理创建拉取请求时，为了一致性，拉取请求中的交互使用相同版本的 custom agent。

### 工具加工

该 `tools` 列表筛选了代理可用的工具集，无论是内置还是源自 MCP 服务器。 在对agent profile进行工具配置时，其功能取决于您所指定的内容：

* 如果未指定任何工具，则启用所有可用工具
* 工具列表为空（`tools: []`）会禁用所有工具
* 特定列表（`tools: [...]`）仅允许这些工具

### MCP 服务器配置

对于 MCP 服务器配置，有一个特定的处理顺序可确保适当的覆盖效果：首先处理默认的 MCP 配置（如 GitHub MCP），然后是 custom agent MCP 配置，最后是通过存储库设置指定的 MCP 配置。 这样，每个级别都可以根据需要替代上一级别的设置。

## 延伸阅读

* [GitHub Copilot CLI](/zh/copilot/how-tos/copilot-cli)
* [GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#custom-agents-reference)