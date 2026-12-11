# 调用自定义代理

使用Copilot CLI中的自定义代理、技能和MCP服务器来增强其功能。

## 使用 custom agents

custom agent 是 Copilot 的专用版本。
Custom agents 帮助 Copilot 处理独特的工作流、特定的编码约定和专家用例。

Copilot CLI 包括常见任务的内置代理，例如：

<table>
  <thead>
    <tr>
      <th style="width:20%">Agent</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>探索</td>
      <td>执行快速代码库分析，让你无需添加到主上下文即可提出有关代码的问题。</td>
    </tr>
    <tr>
      <td>常规用途</td>
      <td>处理复杂的多步骤任务，这些任务需要完整的工具集和高质量的推理，在单独的上下文中运行，以使主对话保持清晰焦点。</td>
    </tr>
    <tr>
      <td>代码评审</td>
      <td>审查更改时，专注于揭示真正的问题，尽量减少干扰。</td>
    </tr>
  </tbody>
</table>

CLI 使用的 AI 模型可以选择将任务委托给使用具有特定专业知识的代理的子公司子代理流程，如果它判断这将导致工作更高效地完成。 此模型同样可以选择直接在主智能体中处理工作。

可以使用 Markdown 文件（称为custom agents）定义自己的agent profiles内容，这些文件指定代理应具备哪些专业知识、可以使用哪些工具，以及响应方式的任何特定说明。

可以在用户、存储库、组织或企业级定义 custom agents ：

| 类型                                                                                                                                                                                   | 位置                        | Scope |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------- | ----- |
| 用户级别 custom agent                                                                                                                                                                    | 本地 `~/.copilot/agents` 目录 | 所有项目  |
| 存储库级别 custom agent                                                                                                                                                                   |                           |       |
| `.github/agents` 本地存储库和远程存储库中的目录                                                                                                                                                     | 当前项目                      |       |
| 组织级别 custom agent                                                                                                                                                                    |                           |       |
| `/agents` 组织 `.github` 或 `.github-private` 存储库中的目录                                                                                                                                   | 组织内的所有项目                  |       |
| 企业级 custom agent                                                                                                                                                                     |                           |       |
| `/agents` 企业设置中指定的组织内的 `.github-private` 存储库中的目录。 有关详细信息，请参阅“[准备在企业中使用自定义代理](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-agents/prepare-for-custom-agents)”。 | 企业帐户下的所有项目                |       |

在命名冲突（其中代理共享同一 ID）的情况下，用户级代理会替代存储库级代理，存储库级代理会替代组织级代理，而组织级代理将替代企业级代理。

Custom agents 可通过三种方式使用：

* 使用 CLI 交互式接口中的斜杠命令从可用 custom agents列表中进行选择：

  ```shell
  /agent
  ```

* 在提示中直接调用custom agent：

  ```shell
  Use the refactoring agent to refactor this code block
  ```

Copilot 通常会推断和使用所需的代理。

* 使用命令行选项指定要使用的 custom agent。 例如：

  ```shell
  copilot --agent=refactor-agent --prompt "Refactor this code block"
  ```

有关详细信息，请参阅“[为Copilot cloud agent创建自定义代理](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/create-custom-agents)”。

## 使用技能

可以创建技能，以增强 Copilot 使用说明、脚本和资源来执行专用任务的能力。

有关详细信息，请参阅“[为 GitHub Copilot CLI 添加代理技能](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-skills)”。

## 添加 MCP 服务器

Copilot CLI附带已配置的GitHubMCP 服务器。 默认情况下，此服务器提供对资源 GitHub.com（例如存储库中的文件内容）的只读访问权限。

若要扩展可用 Copilot CLI功能，可以添加更多 MCP 服务器：

1. 使用以下斜杠命令：

   ```shell
   /mcp add
   ```

2. 填写你想要添加的 MCP 服务器的详细信息，使用 <kbd>Tab</kbd> 键在各个字段之间切换。

3. 按<kbd> Ctrl</kbd>+<kbd>S</kbd> 以保存详细信息。

你已配置的 MCP 服务器详细信息存储在 `mcp-config.json` 文件中，该文件默认位于 `~/.copilot` 目录下。 可通过设置 `COPILOT_HOME` 环境变量来更改此位置。 有关服务器定义的 JSON 结构的信息，请参阅“[为存储库配置 MCP 服务器](/zh/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers#writing-a-json-configuration-for-mcp-servers)”。

有关添加和管理 MCP 服务器 Copilot CLI的详细信息，请参阅 [为 GitHub Copilot CLI 添加 MCP 服务器](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers)。

## 后续步骤

若要了解如何在任务执行期间指导和优化代理行为，以跟踪工作，请参阅 [引导 GitHub Copilot CLI 中的智能体](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/steer-agents)。