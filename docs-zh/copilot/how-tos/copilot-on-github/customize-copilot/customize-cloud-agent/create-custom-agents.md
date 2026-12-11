# 为Copilot cloud agent创建自定义代理

可以为特定开发任务创建具有定制专业知识的专用代理。

Custom agents 使你能够为特定任务定制 Copilot 的专业知识。 有关custom agents的概念性概述，请参阅[自定义代理](/zh/copilot/concepts/customizations/custom-agents)。

> [!NOTE]
> Custom agents 位于适用于 JetBrains IDE、Eclipse 和 Xcode 的 公开预览 中，并且可能会更改。

## 在custom agent存储库中创建个人资料GitHub

1. 转到[https://github.com/copilot/agents](https://github.com/copilot/agents?ref_product=copilot\&ref_type=engagement\&ref_style=text)的“代理”选项卡。

2. 使用提示框中的下拉菜单，选择要创建custom agent配置文件的存储库。

   > [!NOTE]
   > 组织所有者可以在组织的 custom agents 或 `.github` 仓库中创建组织级别的 `.github-private`，以便在其组织内的所有仓库中使用。 企业所有者可以在企业设置中指定的组织的存储库中创建custom agents企业级`.github-private`，该存储库可在企业中的所有组织中使用。 有关详细信息，请参阅 [准备在组织中使用自定义代理](/zh/copilot/how-tos/administer-copilot/manage-for-organization/prepare-for-custom-agents) 和 [准备在企业中使用自定义代理](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-agents/prepare-for-custom-agents)。

3. （可选）选择要在其中创建的 agent profile 分支。 默认分支是主分支。

4. 单击 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="Select a custom agent" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>，然后单击“ **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-plus" aria-label="Plus button" role="img"><path d="M7.75 2a.75.75 0 0 1 .75.75V7h4.25a.75.75 0 0 1 0 1.5H8.5v4.25a.75.75 0 0 1-1.5 0V8.5H2.75a.75.75 0 0 1 0-1.5H7V2.75A.75.75 0 0 1 7.75 2Z"></path></svg> 创建代理**”。 这将在目标存储库的`my-agent.agent.md`目录中打开名为`.github/agents`的模板代理配置文件。

5. 如果要创建组织或企业级 custom agent，请删除 `.github/` 文件路径的一部分，将模板移动到根 `agents` 目录。

6. 编辑文件名（之前 `.agent.md`的文本），选择用于标识代理用途的唯一描述性名称。 请注意，文件名只能包含以下字符：`.`、、`-`、`_``a-z`、`A-Z``0-9`。

7. agent profile配置名称、说明、工具和提示。 更多有关 agent profile 可包含内容的信息，请参阅 [配置 agent profile](#configuring-an-agent-profile)。

8. 将文件提交到存储库，并将其合并到默认分支中。 返回到“代理”选项卡，并根据需要刷新页面。 单击提示框中的custom agent时，您的<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>将显示在下拉列表中。

## 配置 agent profile

agent profile是一个带有 YAML frontmatter 的 Markdown 文件，custom agent用于指定名称、说明、可用工具和 MCP 服务器配置。 配置涉及 agent profile 定义代理的标识、功能、工具访问和行为说明。

有关 YAML 属性、工具、MCP 服务器设置、工具别名以及如何 custom agents 处理的详细配置信息，请参阅 [自定义代理配置](/zh/copilot/reference/custom-agents-configuration)。

若要配置agent profile：

1. 可选择为你的 `name` 编写一个 custom agent。 如果未设置，则名称将默认为文件名（不含 `.md` 或 `.agent.md` 后缀）。
2. 编写简短 `description` 的（必需）描述代理的作用以及其特定功能或领域专业知识。
3. 在属性中 `tools` ，定义代理可以使用哪些工具。 这是一个工具名称或别名的列表，包括在存储库设置或agent profile中配置的MCP服务器工具（例如，`tools: ["read", "edit", "search", "some-mcp-server/tool-1"]`）。 如果省略此属性，代理将有权访问所有可用的工具。 请参阅 [自定义代理配置](/zh/copilot/reference/custom-agents-configuration#tools) 中的“工具”。
4. （可选）在属性中 `mcp-servers` ，可以配置仅可用于此代理的 MCP 服务器以扩展其功能。 请参阅 [自定义代理配置](/zh/copilot/reference/custom-agents-configuration#mcp-server-configuration-details) 中的“MCP 服务器配置详细信息”。
5. 如果要创建和使用 agent profile In VS Code、JetBrains IDE、Eclipse 或 Xcode，还可以使用该 `model` 属性来控制代理应使用的 AI 模型。
6. （可选）将 `target` 属性设置为 `vscode` 或 `github-copilot`，以便仅在特定环境中使用该代理。 如果省略属性，则代理将在两个环境中都可用。
7. 编写代理的指令。 在 YAML frontmatter 下方的 Markdown 内容中定义代理的行为、专业知识和说明。 提示最多可以包含 30,000 个字符。

## 示例 agent profiles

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

## 使用 custom agents

创建一个 custom agent 后，可以在 Copilot cloud agent 可用的位置使用它。

* 当在 Copilot cloud agent 上提示 GitHub.com 任务时，使用智能体面板或智能体选项卡中的下拉菜单选择你的 custom agent，而不是默认的 cloud agent。
* 在为问题分配 Copilot cloud agent 时，您可以从下拉菜单中选择您的 custom agent 以使用您的专用配置处理该问题。
* 使用 GitHub Copilot CLI 时，可以通过使用 custom agent 斜杠命令或在提示中引用智能体或通过命令行参数来选择使用特定的 `/agent`。 有关详细信息，请参阅“[使用 GitHub Copilot CLI](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/overview#use-custom-agents)”。

当Copilot打开拉取请求时，它将在拉取请求描述中注明使用了哪一个custom agent来完成该工作。

有关使用 Copilot cloud agent 的详细信息，请参阅“[启动GitHub Copilot会话](/zh/copilot/how-tos/use-copilot-agents/cloud-agent/start-copilot-sessions)”。

## 后续步骤

* 请参阅custom agent，了解创建您的第一个[](/zh/copilot/tutorials/customization-library/custom-agents/your-first-custom-agent)的动手教程。
* 有关详细的配置信息，请参阅 [自定义代理配置](/zh/copilot/reference/custom-agents-configuration)。
* 有关使用云代理（包括你 custom agents）启动 Copilot 会话的信息，请参阅 [启动GitHub Copilot会话](/zh/copilot/how-tos/use-copilot-agents/cloud-agent/start-copilot-sessions)。