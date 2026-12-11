# 在 IDE 中使用自定义代理

可以为特定开发任务创建具有定制专业知识的专用代理，并从 IDE 中的聊天中调用它们。

Custom agents 使你能够为特定任务定制 Copilot 的专业知识。 有关custom agents的概念性概述，请参阅[自定义代理](/zh/copilot/concepts/customizations/custom-agents)。

> [!NOTE]
> Custom agents 位于适用于 JetBrains IDE、Eclipse 和 Xcode 的 公开预览 中，并且可能会更改。

<div class="ghd-tool vscode">

## 创建 custom agent 配置文件

1. 在 GitHub Copilot Chat 中打开 Visual Studio Code。
2. 在聊天视图底部的“代理”下拉列表中，单击“ **配置自定义代理...”**，然后单击“ **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-plus" aria-label="Plus button" role="img"><path d="M7.75 2a.75.75 0 0 1 .75.75V7h4.25a.75.75 0 0 1 0 1.5H8.5v4.25a.75.75 0 0 1-1.5 0V8.5H2.75a.75.75 0 0 1 0-1.5H7V2.75A.75.75 0 0 1 7.75 2Z"></path></svg> 新建 custom agent**”。
3. 选择应创建 agent profile 的位置：
   * **工作区**：在custom agent`.github/agents`工作区的文件夹中创建配置文件，使其仅在该工作区中使用。
   * **用户配置文件**：在 custom agent 当前用户配置文件文件夹中创建配置文件，以在所有工作区中使用它。
4. 输入 . custom agent的文件名。 这是代理下拉列表中显示的默认名称。
5. 在新创建的 agent profile 文件中进行 `.agent.md` 配置，包括说明、工具和提示。 更多有关 agent profile 可包含内容的信息，请参阅 [配置 agent profile](#configuring-an-agent-profile)。
   * 可以使用编辑器中的“ **配置工具...”** 按钮打开“配置工具”对话框，可在其中查看和选择可用工具，包括 MCP 服务器的内置工具和工具。 单击 **“确定**”将所选工具添加到 。agent profile
   * 若要设置代理使用的 AI 模型，请添加属性 `model:` 并从“自动完成”下拉列表中选择首选模型。

若要更新 agent profile，请从下拉列表中选择“ **配置自定义代理**”，然后单击列表中的代理以对其进行修改。 有关custom agents的详细信息，请参阅VS Code中的Custom agents。

</div>

<!-- --------------------- -->

<!-- JetBrains -->

<!-- --------------------- -->

<div class="ghd-tool jetbrains">

## 创建 custom agent 配置文件

1. 在你的 JetBrains IDE 中打开 GitHub Copilot Chat 窗口。
2. 在聊天视图底部的代理下拉列表中，单击“ **配置代理...”**，然后在设置窗口中的“聊天代理”下，单击“ **工作区**”。
3. 输入 . custom agent的文件名。 这是代理下拉列表中显示的默认名称。
4. 在 agent profile 目录中新建的 `.agent.md` 文件中配置 `.github/agents`，包括说明、工具和提示。 更多有关 agent profile 可包含内容的信息，请参阅 [配置 agent profile](#configuring-an-agent-profile)。
   * 可以使用编辑器中的 **“配置工具...”** 按钮打开工具对话框，可在其中查看和选择可用工具，包括 MCP 服务器的内置工具和工具。 单击 **“应用”** 将所选工具添加到 。agent profile
   * 若要设置代理使用的 AI 模型，请添加属性 `model:` 并从“自动完成”下拉列表中选择首选模型。

在更新 agent profile 时，请从代理下拉列表中选择“**配置自定义代理**”，然后单击要修改的代理旁的 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-pencil" aria-label="The pencil icon" role="img"><path d="M11.013 1.427a1.75 1.75 0 0 1 2.474 0l1.086 1.086a1.75 1.75 0 0 1 0 2.474l-8.61 8.61c-.21.21-.47.364-.756.445l-3.251.93a.75.75 0 0 1-.927-.928l.929-3.25c.081-.286.235-.547.445-.758l8.61-8.61Zm.176 4.823L9.75 4.81l-6.286 6.287a.253.253 0 0 0-.064.108l-.558 1.953 1.953-.558a.253.253 0 0 0 .108-.064Zm1.238-3.763a.25.25 0 0 0-.354 0L10.811 3.75l1.439 1.44 1.263-1.263a.25.25 0 0 0 0-.354Z"></path></svg>。

</div>

<!-- --------------------- -->

<!-- Eclipse -->

<!-- --------------------- -->

<div class="ghd-tool eclipse">

## 创建 custom agent 配置文件

1. 请在 Eclipse 中打开GitHub Copilot Chat窗口。
2. 在聊天视图底部的“代理”下拉列表中，单击“ **配置代理...”**，然后单击“ **添加...”**。
3. 输入 . custom agent的文件名。 这是代理下拉列表中显示的默认名称。
4. 在 agent profile 目录中新建的 `.agent.md` 文件中配置 `.github/agents`，包括说明、工具和提示。 更多有关 agent profile 可包含内容的信息，请参阅 [配置 agent profile](#configuring-an-agent-profile)。
   * 可以使用编辑器中的“ **配置工具...”** 按钮打开“配置工具”对话框，可在其中查看和选择可用工具，包括 MCP 服务器的内置工具和工具。 单击 **“应用”** 将所选工具添加到 。agent profile
   * 若要设置代理使用的 AI 模型，请添加属性 `model:` 并从“自动完成”下拉列表中选择首选模型。

若要更新 agent profile，请从“代理”下拉列表中选择“ **配置代理...”** ，然后选择要修改的代理，然后单击“ **编辑**”。

</div>

<!-- --------------------- -->

<!-- XCode -->

<!-- --------------------- -->

<div class="ghd-tool xcode">

## 创建 custom agent 配置文件

1. 在 Xcode 中打开 GitHub Copilot Chat 窗口。
2. 在聊天视图底部的“代理”下拉列表中，单击“ **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-plus" aria-label="Plus button" role="img"><path d="M7.75 2a.75.75 0 0 1 .75.75V7h4.25a.75.75 0 0 1 0 1.5H8.5v4.25a.75.75 0 0 1-1.5 0V8.5H2.75a.75.75 0 0 1 0-1.5H7V2.75A.75.75 0 0 1 7.75 2Z"></path></svg> 创建代理**”。
3. 输入 . custom agent的文件名。 这是代理下拉列表中显示的默认名称。
4. 在 agent profile 目录中新建的 `.agent.md` 文件中配置 `.github/agents`，包括说明、工具和提示。 更多有关 agent profile 可包含内容的信息，请参阅 [配置 agent profile](#configuring-an-agent-profile)。
   * 可以使用文件编辑器中的 **“自定义代理** ”按钮打开一个对话框，可以在其中选择要使用的代理的 AI 模型、选择可用工具（包括内置和 MCP 服务器工具），以及配置 `handoffs` 属性以便在两者之间 custom agents转换。 单击“**应用**”将所选选项添加到agent profile。

要更新 agent profile，请从代理下拉列表中点击要修改的代理旁边的铅笔图标。

</div>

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

### 在IDE中使用custom agents

还可以直接在受支持的 IDE 中使用自定义 agent profiles 。 可以在“聊天”窗口中使用代理下拉列表进行 custom agents 切换，以便访问不同任务的专用配置，例如规划、代码编辑或研究。

某些属性在 GitHub.com 和 IDE 环境中的表现可能有所不同。 有关支持的属性的详细信息，请参阅 [自定义代理配置](/zh/copilot/reference/custom-agents-configuration#yaml-frontmatter-properties)。

有关custom agentsVS Code的更多信息，请参阅Custom agents文档中VS Code的一部分[](https://code.visualstudio.com/docs/copilot/customization/custom-agents)。

## 后续步骤

* 请参阅custom agent，了解创建您的第一个[](/zh/copilot/tutorials/customization-library/custom-agents/your-first-custom-agent)的动手教程。
* 有关详细的配置信息，请参阅 [自定义代理配置](/zh/copilot/reference/custom-agents-configuration)。
* 有关使用云代理（包括你 custom agents）启动 Copilot 会话的信息，请参阅 [启动GitHub Copilot会话](/zh/copilot/how-tos/use-copilot-agents/cloud-agent/start-copilot-sessions)。