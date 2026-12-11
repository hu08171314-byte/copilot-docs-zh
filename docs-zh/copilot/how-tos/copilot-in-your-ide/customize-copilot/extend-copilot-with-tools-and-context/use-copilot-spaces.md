# 在 IDE 中使用 GitHub Copilot Spaces

使用空格让 Copilot 的响应贴合特定任务的正确上下文。

有关创建 Copilot Spaces的信息，请参阅 [创建 GitHub Copilot Spaces](/zh/copilot/how-tos/copilot-on-github/customize-copilot/copilot-spaces/create-copilot-spaces)。

## 在IDE中使用Copilot Spaces

还可以使用 Spaces MCP 服务器直接从 GitHub IDE 中访问信息和上下文。 这样，就可以在编码时利用特选的上下文，而无需在 IDE 和 Web 界面之间切换。

此功能可在支持 GitHub Copilot 扩展和 GitHub MCP 服务器的任何 IDE 中使用。

> [!NOTE] 在 IDE 中使用 Spaces 时，不支持存储库上下文和上传的文件。 你将有权访问所有其他源，包括通过“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-paste" aria-label="Add text content" role="img"><path d="M3.626 3.533a.249.249 0 0 0-.126.217v9.5c0 .138.112.25.25.25h8.5a.25.25 0 0 0 .25-.25v-9.5a.249.249 0 0 0-.126-.217.75.75 0 0 1 .752-1.298c.541.313.874.89.874 1.515v9.5A1.75 1.75 0 0 1 12.25 15h-8.5A1.75 1.75 0 0 1 2 13.25v-9.5c0-.625.333-1.202.874-1.515a.75.75 0 0 1 .752 1.298ZM5.75 1h4.5a.75.75 0 0 1 .75.75v3a.75.75 0 0 1-.75.75h-4.5A.75.75 0 0 1 5 4.75v-3A.75.75 0 0 1 5.75 1Zm.75 3h3V2.5h-3Z"></path></svg>**添加文本内容**”添加的文本内容、GitHub文件、问题、拉取请求以及空间中的说明。

从 IDE 访问空间上下文后：

* 空间的背景信息将影响Copilot的响应
* 生成代码、获取说明或处理开发任务时，可以引用空间的内容
* 随着项目的发展，工作空间保持同步。               添加到空格的 GitHub 文件和其他基于 GitHub 的源会在更改时自动更新，使 Copilot 成为项目的持续专家。

### 先决条件

Spaces若要在 IDE 中使用，需要：

* 为 IDE 设置远程 GitHub MCP 服务器。 有关详细信息，请参阅 MCP 服务器文档中的 [](/zh/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/set-up-the-github-mcp-server)GitHub 和[](https://github.com/github/github-mcp-server/blob/main/docs/remote-server.md)。
* 配置远程 GitHub MCP 服务器，确保启用 Spaces 工具集。

  工具 Spaces 集未包含在默认配置中，因此必须使用标头显式启用该工具 `X-MCP-Toolsets` 集。 以下示例配置同时启用默认工具和 Spaces：

  ```json copy
  {
    "servers": {
      "github": {
        "type": "http",
        "url": "https://api.githubcopilot.com/mcp/",
        "headers": {
          "X-MCP-Toolsets": "default,copilot_spaces"
        }
      }
    }
  }
  ```

  或者，可以使用专用 Spaces 工具集 URL： `https://api.githubcopilot.com/mcp/x/copilot_spaces`。 请注意，此配置 \_仅\_Spaces 提供工具，无需其他默认 GitHub MCP 服务器功能。

### 在 IDE 中访问空间上下文

有关在特定 IDE 中使用 GitHub MCP 服务器的详细信息，请参阅 [在 IDE 中使用 GitHub MCP 服务器](/zh/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/use-the-github-mcp-server)。

请注意， Spaces 只能在 IDE 中的代理模式下使用，因为可通过 GitHub MCP 服务器访问空格。

1. 在 IDE 中，从代理下拉菜单中打开 Copilot Chat 并选择 **“代理** ”。
   * 若要确认 Spaces 工具已启用，请在 Copilot Chat 框中单击工具图标。 在工具列表中，展开 GitHub MCP 服务器条目，并确认工具 `get_copilot_space` 和 `list_copilot_spaces` 已列出并启用。
   * 如果未看到列出的工具，请检查是否已完成上述先决条件，包括在 MCP 服务器配置中`copilot_spaces`启用GitHub工具集。
2. 在 Copilot Chat 框中，输入引用要用作上下文的空间的提示。 如果知道空间的确切名称以及拥有该空间的用户或组织的名称，则可以提供相应名称。 否则， Copilot 将自动使用 `list_copilot_spaces` 该工具查找与你提供的名称或文本匹配的空格，并从这些空格访问上下文。

   例如，可以使用以下两种提示之一：

   * `Using the Copilot space 'Checkout Flow Redesign' owned by myorganization, summarize the implementation plan.`
   * `Summarize the implementation plan from the Copilot space for the checkout flow redesign.`

   在同一聊天对话中，跟进提示将能够访问相同的空间，而无需明确引用它。

## 后续步骤

* 若要详细了解如何使用 Spaces 帮助开发工作，请参阅 [使用 GitHub Copilot Spaces 加快开发工作](/zh/copilot/tutorials/speed-up-development-work)。
* 若要了解如何与团队共享空间，请参阅 [使用 GitHub Copilot Spaces 与他人协作](/zh/copilot/how-tos/copilot-on-github/customize-copilot/copilot-spaces/collaborate-with-others)。