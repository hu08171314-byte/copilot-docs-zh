# 使用模型上下文协议（MCP）服务器来扩展 GitHub Copilot 聊天功能

将 MCP 服务器连接到 Copilot Chat 共享来自其他应用程序的上下文。

## 介绍

模型上下文协议 (MCP) 是一个开放标准，用于定义应用程序与大型语言模型 (LLM) 共享上下文的方式。 有关 MCP 的概述，请参阅“[模型上下文协议 （MCP）](/zh/copilot/concepts/customizations/mcp)”。

有关来自合作伙伴和社区的 MCP 服务器的特选列表，请参阅 [GitHub MCP 注册表](https://github.com/mcp)。

企业和组织可以通过 **Copilot 中的 MCP 服务器** 策略，选择为其组织或企业中的成员启用或禁用 MCP 的使用。 该策略默认处于禁用状态。 请参阅“[管理企业中 GitHub Copilot 的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies)”和“[管理组织中GitHub Copilot的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies)”。 MCP 策略 **仅适用于** 从配置策略的组织或企业拥有 Copilot Business 或 Copilot Enterprise 订阅的用户。
Copilot Free、 Copilot Pro、 Copilot Pro+或 Copilot Max**没有** 受此策略约束的 MCP 访问权限。

<div class="ghd-tool vscode">

## 先决条件

* **Copilot访问** 。 请参阅“[关于GitHub Copilot](/zh/copilot/get-started/about-github-copilot#get-access)”。
* **Visual Studio Code 版本 1.99 或更高版本**。 有关安装 Visual Studio Code的信息，请参阅 [Visual Studio Code 下载页](https://code.visualstudio.com/Download?ref_product=copilot\&ref_type=engagement\&ref_style=text)。
* 如果你是具有 Copilot Business 或 Copilot Enterprise 计划的组织或企业的成员，则必须启用“MCP servers in Copilot”策略才能将 MCP 与 Copilot 配合使用。

> [!NOTE]
> 可以在代理窗口的GitHub中，通过 \*\*\*\* 验证的 MCP 服务器（连接器）连接服务。 登录到服务并批准访问一次，然后在受支持的 Copilot 界面上使用该连接，而无需重复设置。 请参阅“[Copilot连接器](/zh/copilot/concepts/customizations/copilot-connectors)”。

## 在 Visual Studio Code 中配置 MCP 服务器

MCP 服务器可以在配置文件中 GitHub 或通过 MCP 注册表手动配置。
GitHub MCP 注册表提供了一个精选的 MCP 服务器列表，可以轻松添加到Visual Studio Code实例。

### GitHub使用 MCP 注册表

> [!NOTE]
> GitHub MCP 注册表位于公开预览，可能会更改。

只有 MCP 注册表中列出的 GitHub MCP 服务器才能通过注册表添加。 其他服务器可手动配置。 请参阅[手动配置 MCP 服务器](#configuring-mcp-servers-manually)。

1. 在Visual Studio Code中，单击边栏中的扩展图标或按 <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+（Windows/Linux）/<kbd>命令</kbd><kbd></kbd>+<kbd></kbd>+<kbd>X</kbd>（Mac）打开扩展面板。
2. 在扩展搜索栏中，键入 `@mcp` 后跟要添加的 MCP 服务器的名称。 这会打开 MCP 服务器库并显示匹配的结果。
3. 从搜索结果中选择 MCP 服务器。 在 MCP 服务器的详细信息页上，单击“ **安装**”。
4. 出现提示时，确认信任服务器以启动它。
   VS Code 发现服务器的工具，并将它们用于聊天界面中。
5. 若要验证 MCP 服务器是否已正确配置，请按 <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+ （Windows/Linux） /<kbd>Command</kbd><kbd></kbd>+<kbd></kbd>+<kbd>P</kbd> （Mac）打开命令面板。
6. 键入并选择 **MCP：列出服务器**。 应会看到 MCP 服务器列为已配置服务器。

### 手动配置 MCP 服务器

若要在其中 Visual Studio Code配置 MCP 服务器，需要设置一个配置脚本，该脚本指定要使用的 MCP 服务器的详细信息。 您可以为以下选项配置 MCP 服务器：

* **特定仓库**。 这使你能够将 MCP 服务器共享给任何在 Visual Studio Code 中打开该项目的人。 为此，请在仓库的根目录中，创建 `.vscode/mcp.json` 文件。
* **Visual Studio Code 的个人实例**。 你将是唯一有权访问已配置的 MCP 服务器的人员。 为此，请将配置添加到 Visual Studio Code 中的 `settings.json` 文件。 以这种方式配置的 MCP 服务器将在所有工作区中可用。

  > [!NOTE] We recommend you use only one location per server. Adding the same server to both locations may cause conflicts and unexpected behavior.

以下步骤演示如何在 `.vscode/mcp.json` 文件中配置 Fetch MCP 服务器。 Fetch MCP 服务器是一种简单的 MCP 服务器，提供 Web 内容提取功能。 有关 Fetch MCP 服务器的详细信息，请参阅 MCP 服务器仓库中的 [Fetch 目录](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch)。

可以使用相同的步骤在个人 Visual Studio Code 设置中配置 MCP 服务器。 有关如何配置其他 MCP 服务器的详细信息，请参阅 [MCP 服务器存储库](https://github.com/modelcontextprotocol/servers/tree/main)。

有关配置 GitHub MCP 服务器的信息，请参阅 [在 IDE 中使用 GitHub MCP 服务器](/zh/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/use-the-github-mcp-server)。

1. 将以下配置添加到 `.vscode/mcp.json` 文件。

   ```json copy
   {
   "inputs": [
     // The "inputs" section defines the inputs required for the MCP server configuration.
     {
       "type": "promptString"
     }
   ],
   "servers": {
     // The "servers" section defines the MCP servers you want to use.
     "fetch": {
       "command": "uvx",
       "args": ["mcp-server-fetch"]
     }
    }
   }
   ```

2. 保存 `.vscode/mcp.json` 文件。

3. 在 `.vscode/mcp.json` 文件中，将会在服务器列表顶部显示一个“Start”按钮。 现单击“Start”按钮以启动 MCP 服务器。 这将触发输入对话框并发现服务器工具，然后存储这些工具供以后会话使用。

   ![Visual Studio Code 中 MCP 服务器配置的屏幕截图。 “Start”按钮以深橙色框出。 ](/assets/images/help/copilot/mcp-start-server-button.png)

4. 单击标题栏中的Visual Studio Code聊天图标打开Copilot Chat。

5. 在 Copilot Chat 框中，从弹出菜单中选择 **“代理** ”。

   ![Visual Studio Code 中的 Copilot Chat 框屏幕截图。 “Agent”选项用深橙色框标出。](/assets/images/help/copilot/copilot-chat-agent-option.png)

6. 要查看可用 MCP 服务器的列表，请单击聊天框左上角的工具图标。 这将打开 MCP 服务器列表，可在其中查看实例中 Visual Studio Code 当前可用的所有 MCP 服务器和关联工具。
   * 也可选择定义工具集以及可在聊天中引用的相关工具组。 工具集可帮助你更轻松地将相关的 MCP 工具进行分组，并快速启用或停用它们。 有关如何定义和使用工具集的信息，请参阅 [VS Code 文档](https://code.visualstudio.com/docs/copilot/agents/agent-tools#_group-tools-with-tool-sets)。

有关配置Visual Studio CodeMCP 服务器的更多信息，请参阅Visual Studio Code文档中的Visual Studio Code。

## 在 Copilot Chat 中使用 MCP 服务器 Copilot Chat

配置 MCP 服务器后，可以在 Copilot Chat 中使用这些服务器来访问各种工具和服务。 在下面的示例中，我们将使用 Fetch MCP 服务器获取有关网页的详细信息。

1. 单击标题栏中的Visual Studio Code聊天图标打开Copilot Chat。

2. 在 Copilot Chat 框中，从代理下拉菜单中选择 **“代理** ”。

3. 在具有 MCP 配置的文件中，检查 MCP 服务器是否正在运行。 如果没有运行，请单击“启动”按钮以启动 MCP 服务器。

   ![Visual Studio Code 中 MCP 服务器配置的屏幕截图。 “正在运行”状态用深橙色突出显示。](/assets/images/help/copilot/vsc-mcp-server-running.png)

4. 请求 Copilot Chat 获取 URL 的详细信息。 例如：

   `Fetch https://github.com/github/docs.`

5. 如果 Copilot 要求确认是否继续，请单击“ **继续**”。

6. Copilot 将提取 URL 的详细信息，并将其显示在聊天框中。

您可以选择在 VS Code 中使用 MCP 提示和资源。

* MCP 服务器可以定义与工具交互的预配置提示。 你可以在聊天中通过斜杠命令（格式为 `/mcp.servername.promptname`）访问这些提示。
* MCP 服务器提供资源，即服务器希望公开的各种类型的数据。 例如， GitHub MCP 服务器以资源的形式提供存储库内容。 要将 MCP 服务器的资源添加到聊天上下文中，请单击聊天框中的“Add Context...”，然后单击“MCP Resources”\*\*\*\*\*\*\*\*。

有关在Visual Studio Code中使用 MCP 服务器的更多信息，请参阅Visual Studio Code文档中的[](https://aka.ms/vscode-add-mcp)。

## 使用现有的 MCP 配置

如果 Claude Desktop 中已有 MCP 配置，则可以使用该配置 Visual Studio Code 访问相同的 MCP 服务器。 为此，请将以下配置添加到 `settings.json` 文件中 Visual Studio Code：

```json copy
"chat.mcp.discovery.enabled": true
```

Visual Studio Code 将自动查找现有配置并将其用于 Visual Studio Code 实例。

</div>

<div class="ghd-tool visualstudio">

## 先决条件

* **Copilot访问** 。 请参阅“[关于GitHub Copilot](/zh/copilot/get-started/about-github-copilot#get-access)”。
* **Visual Studio 版本 17.14 或更高版本**。 有关安装 Visual Studio的详细信息，请参阅 [Visual Studio 下载页](https://visualstudio.microsoft.com/downloads/)。
* **从GitHubVisual Studio中登录**。
* 如果你是具有 Copilot Business 或 Copilot Enterprise 计划的组织或企业的成员，则必须启用“MCP servers in Copilot”策略才能将 MCP 与 Copilot 配合使用。

## 在 Visual Studio 中配置 MCP 服务器

1. 在Visual Studio菜单栏中，单击“**视图**”，然后单击**GitHub Copilot Chat**。

2. 在聊天面板底部，从模式下拉列表中选择“Agent”\*\*\*\*。

3. 在 Copilot Chat 窗口中，单击工具图标，然后单击工具选取器窗口中的加号图标。

4. 在“Configure MCP server”弹出窗口中，填写各字段，包括服务器 ID、类型以及特定 MCP 服务器配置所需的任何其他字段。

Visual Studio 支持远程服务器和本地服务器。 使用 URL 和凭据定义的远程服务器在外部托管，以便于设置和共享，而使用命令行调用定义的本地服务器在本地计算机上运行，并且可以访问本地资源。 请参阅以下示例配置，使用 GitHub MCP 服务器作为示例。

1. 单击“ **保存**”。
2. 如果你使用具有 OAuth 身份验证的远程服务器，请在 `mcp.json` 文件中，单击服务器上方 CodeLens 中的“Auth”以向服务器进行身份验证\*\*\*\*。 一个弹出窗口或新窗口随即显示，使你能够使用帐户进行身份验证。 该服务器只能访问你批准的范围以及组织策略允许的范围。
3. 在 Copilot Chat 窗口中，单击工具图标。 现在，你应该可以从你配置的 MCP 服务器中看到其他工具。

### 使用 OAuth 的远程服务器配置示例

1. 对于“服务器 ID”，请键入 `github`。

2. 对于“Type”，从下拉列表中选择“HTTP/SSE”。

3. 对于“URL”，键入 `https://api.githubcopilot.com/mcp/`。

4. 单击“Save”后，\*\*\*\* 文件中的配置应如下所示：`mcp.json`

   ```json copy
       {
         "servers": {
           "github": {
             "url": "https://api.githubcopilot.com/mcp/"
           }
         }
       }
   ```

5. 在 `mcp.json` 文件中，单击服务器上方 CodeLens 中的“Auth”以向服务器进行身份验证\*\*\*\*。 此时会弹出一个弹出窗口，允许你使用帐户 GitHub 进行身份验证。

### 本地服务器配置示例

1. 对于“服务器 ID”，请键入 `github`。
2. 对于“类型”，从下拉列表中选择“stdio”。
3. 对于“命令（带可选参数）”，键入 `docker "run", "-i", "--rm", "-e", "GITHUB_PERSONAL_ACCESS_TOKEN", "ghcr.io/github/github-mcp-server"`
4. 将环境变量“GITHUB\_PERSONAL\_ACCESS\_TOKEN”设置为你的 personal access token。
5. 单击“Save”后，\*\*\*\* 文件中的配置应如下所示：`mcp.json`

   ```json copy
       {
         "servers": {
           "github": {
             "type": "stdio",
             "command": "docker",
             "args": [
               "run", "-i", "--rm", "-e", "GITHUB_PERSONAL_ACCESS_TOKEN",
               "ghcr.io/github/github-mcp-server"
             ],
             "env": {
               "GITHUB_PERSONAL_ACCESS_TOKEN": "YOUR_GITHUB_PAT"
             }
           }
         }
       }
   ```

有关配置Visual Studio中的 MCP 服务器的更多信息，请参阅Visual Studio文档中的[](https://learn.microsoft.com/en-us/visualstudio/ide/mcp-servers?view=vs-2022)。

</div>

<div class="ghd-tool jetbrains">

## 先决条件

* **Copilot访问** 。 请参阅“[关于GitHub Copilot](/zh/copilot/get-started/about-github-copilot#get-access)”。
* 兼容JetBrains IDE\*\*\*\*。
  GitHub Copilot 与以下 IDE 兼容：

  * IntelliJ IDEA（旗舰版、社区版、教育版）
  * Android Studio
  * CLion
  * Code With Me 来宾
  * DataGrip
  * DataSpell
  * GoLand
  * JetBrains 客户端
  * MPS
  * PhpStorm
  * PyCharm（专业版、社区版、教育版）
  * Rider
  * RubyMine
  * RustRover
  * WebStorm

  请参阅 [JetBrains IDE](https://www.jetbrains.com/products/?ref_product=copilot\&ref_type=engagement\&ref_style=button) 工具查找器进行下载。
* 如果你是具有 Copilot Business 或 Copilot Enterprise 计划的组织或企业的成员，则必须启用“MCP servers in Copilot”策略才能将 MCP 与 Copilot 配合使用。

## 从 MCP 注册表配置 MCP 服务器

1. 在 JetBrains IDE 中，打开 Copilot Chat。
2. 在 Copilot Chat 窗口中，单击 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-mcp" aria-label="mcp" role="img"><path d="M5.52 1.12a3.578 3.578 0 0 1 6.078 2.98 3.578 3.578 0 0 1 2.982 6.08l-3.292 3.293a.252.252 0 0 0 0 .354l.843.843a.749.749 0 1 1-1.06 1.06l-.844-.843a1.75 1.75 0 0 1 0-2.474L13.52 9.12a2.08 2.08 0 0 0 0-2.94 2.08 2.08 0 0 0-2.94 0L7.731 9.03A.75.75 0 0 1 6.67 7.97l2.85-2.85a2.08 2.08 0 0 0 0-2.94 2.08 2.08 0 0 0-2.94 0l-4.799 4.8A.75.75 0 0 1 .72 5.92Z"></path><path d="M7.52 3.12a.749.749 0 1 1 1.06 1.06L5.731 7.03A2.079 2.079 0 0 0 8.67 9.97l2.85-2.85a.749.749 0 1 1 1.06 1.06l-2.849 2.85A3.578 3.578 0 0 1 4.67 5.97Z"></path></svg> MCP 图标。
3. 在 MCP 注册表窗口中，找到要从可用服务器列表中添加的 MCP 服务器。
4. 在要添加的每个 MCP 服务器旁边，单击“ **安装**”。
5. 添加 MCP 服务器后，单击“ **确定**”。
6. 在 Copilot Chat 窗口中，单击工具图标。 现在，应会看到已安装的 MCP 服务器的其他工具。

## 手动配置 MCP 服务器

1. 在右下角，单击“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>”\*\*\*\*。
2. 在菜单中，选择“Open Chat”，确保处于代理模式，然后单击聊天窗口底部的工具图标（称为“配置 MCP 服务器”）。
3. 单击“Add MCP Tools”\*\*\*\*。
4. 在 `mcp.json` 文件中，定义 MCP 服务器。 JetBrains IDE 同时支持远程服务器和本地服务器。 远程服务器在外部托管，以便于设置和共享，而本地服务器在本地计算机上运行，并且可以访问本地资源。

可以使用以下配置作为示例：

### 使用 PAT 的远程服务器配置示例

```json copy
{
    "servers": {
        "github": {
            "url": "https://api.githubcopilot.com/mcp/",
            "requestInit": {
                "headers": {
                    "Authorization": "Bearer YOUR_PAT_HERE"
                }
            }
        }
    }
  }
```

### 本地服务器配置示例

```json copy
{
  "servers": {
    "memory": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-memory"
      ]
    }
  }
}
```

</div>

<div class="ghd-tool xcode">

## 先决条件

* **Copilot访问** 。 请参阅“[关于GitHub Copilot](/zh/copilot/get-started/about-github-copilot#get-access)”。
* **GitHub Copilot 用于 Xcode 扩展**。 请参阅“[在环境中安装 GitHub Copilot 扩展](/zh/copilot/how-tos/copilot-in-your-ide/set-up-copilot/install-copilot-extension)”。
* 如果你是具有 Copilot Business 或 Copilot Enterprise 计划的组织或企业的成员，则必须启用“MCP servers in Copilot”策略才能将 MCP 与 Copilot 配合使用。

## 从 MCP 注册表配置 MCP 服务器

1. 在 Xcode 中，打开 Copilot Chat。
2. 在 Copilot Chat 窗口中，单击 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-gear" aria-label="The Settings gear" role="img"><path d="M8 0a8.2 8.2 0 0 1 .701.031C9.444.095 9.99.645 10.16 1.29l.288 1.107c.018.066.079.158.212.224.231.114.454.243.668.386.123.082.233.09.299.071l1.103-.303c.644-.176 1.392.021 1.82.63.27.385.506.792.704 1.218.315.675.111 1.422-.364 1.891l-.814.806c-.049.048-.098.147-.088.294.016.257.016.515 0 .772-.01.147.038.246.088.294l.814.806c.475.469.679 1.216.364 1.891a7.977 7.977 0 0 1-.704 1.217c-.428.61-1.176.807-1.82.63l-1.102-.302c-.067-.019-.177-.011-.3.071a5.909 5.909 0 0 1-.668.386c-.133.066-.194.158-.211.224l-.29 1.106c-.168.646-.715 1.196-1.458 1.26a8.006 8.006 0 0 1-1.402 0c-.743-.064-1.289-.614-1.458-1.26l-.289-1.106c-.018-.066-.079-.158-.212-.224a5.738 5.738 0 0 1-.668-.386c-.123-.082-.233-.09-.299-.071l-1.103.303c-.644.176-1.392-.021-1.82-.63a8.12 8.12 0 0 1-.704-1.218c-.315-.675-.111-1.422.363-1.891l.815-.806c.05-.048.098-.147.088-.294a6.214 6.214 0 0 1 0-.772c.01-.147-.038-.246-.088-.294l-.815-.806C.635 6.045.431 5.298.746 4.623a7.92 7.92 0 0 1 .704-1.217c.428-.61 1.176-.807 1.82-.63l1.102.302c.067.019.177.011.3-.071.214-.143.437-.272.668-.386.133-.066.194-.158.211-.224l.29-1.106C6.009.645 6.556.095 7.299.03 7.53.01 7.764 0 8 0Zm-.571 1.525c-.036.003-.108.036-.137.146l-.289 1.105c-.147.561-.549.967-.998 1.189-.173.086-.34.183-.5.29-.417.278-.97.423-1.529.27l-1.103-.303c-.109-.03-.175.016-.195.045-.22.312-.412.644-.573.99-.014.031-.021.11.059.19l.815.806c.411.406.562.957.53 1.456a4.709 4.709 0 0 0 0 .582c.032.499-.119 1.05-.53 1.456l-.815.806c-.081.08-.073.159-.059.19.162.346.353.677.573.989.02.03.085.076.195.046l1.102-.303c.56-.153 1.113-.008 1.53.27.161.107.328.204.501.29.447.222.85.629.997 1.189l.289 1.105c.029.109.101.143.137.146a6.6 6.6 0 0 0 1.142 0c.036-.003.108-.036.137-.146l.289-1.105c.147-.561.549-.967.998-1.189.173-.086.34-.183.5-.29.417-.278.97-.423 1.529-.27l1.103.303c.109.029.175-.016.195-.045.22-.313.411-.644.573-.99.014-.031.021-.11-.059-.19l-.815-.806c-.411-.406-.562-.957-.53-1.456a4.709 4.709 0 0 0 0-.582c-.032-.499.119-1.05.53-1.456l.815-.806c.081-.08.073-.159.059-.19a6.464 6.464 0 0 0-.573-.989c-.02-.03-.085-.076-.195-.046l-1.102.303c-.56.153-1.113.008-1.53-.27a4.44 4.44 0 0 0-.501-.29c-.447-.222-.85-.629-.997-1.189l-.289-1.105c-.029-.11-.101-.143-.137-.146a6.6 6.6 0 0 0-1.142 0ZM11 8a3 3 0 1 1-6 0 3 3 0 0 1 6 0ZM9.5 8a1.5 1.5 0 1 0-3.001.001A1.5 1.5 0 0 0 9.5 8Z"></path></svg> 图标以打开设置。
3. 在设置窗口中，选择 **“工具** ”选项卡。
4. 在 **MCP 注册表 URL（可选）** 旁边，单击“ **浏览 MCP 服务器**”。
5. 在 MCP 注册表窗口中，找到要从可用服务器列表中添加的 MCP 服务器。
6. 在要添加的每个 MCP 服务器旁边，单击“ **安装**”。
7. 添加 MCP 服务器后，关闭 **MCP 服务器市场** 窗口。
8. 在“设置”窗口中的 **“可用 MCP 工具**”下，单击 **>** 图标以展开可用 MCP 工具的列表。 现在，应会看到已安装的 MCP 服务器的其他工具。

## 手动配置 MCP 服务器

1. 打开适用于 Xcode 的 GitHub Copilot 扩展，并转到“Settings”。
   * 或者，可以在活动的 Xcode 工作区中，通过以下方式找到设置：单击菜单栏中的“Editor”****，选择“GitHub Copilot”****，然后单击“Open GitHub Copilot for Xcode Settings”\*\*\*\*。
2. 选择“MCP”选项卡，然后单击“Edit Config”\*\*\*\*\*\*\*\*。
3. 定义 MCP 服务器，编辑 `mcp.json`。 Xcode 同时支持远程服务器和本地服务器。 远程服务器在外部托管，以便于设置和共享，而本地服务器在本地计算机上运行，并且可以访问本地资源。

可以使用以下配置作为示例：

### 使用 PAT 的远程服务器配置示例

```json copy
{
    "servers": {
        "github": {
            "url": "https://api.githubcopilot.com/mcp/",
            "requestInit": {
                "headers": {
                    "Authorization": "Bearer YOUR_PAT_HERE"
                }
            }
        }
    }
  }
```

### 本地服务器配置示例

```json copy
{
  "servers": {
    "memory": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-memory"
      ]
    }
  }
}
```

</div>

<div class="ghd-tool eclipse">

## 先决条件

* 对 Copilot 的访问权限\*\*\*\*。 请参阅“[关于GitHub Copilot](/zh/copilot/get-started/about-github-copilot#get-access)”。
* 兼容的 Eclipse 版本\*\*\*\*。 若要使用 GitHub Copilot 扩展，必须拥有 Eclipse 版本 2024-09 或更高版本。 请参阅 [Eclipse 下载页](https://www.eclipse.org/downloads/packages/)。
* 如果你是具有 Copilot Business 或 Copilot Enterprise 计划的组织或企业的成员，则必须启用“MCP servers in Copilot”策略才能将 MCP 与 Copilot 配合使用。

## 从 MCP 注册表配置 MCP 服务器

1. 在 Eclipse 中，打开 Copilot Chat。
2. 在 Copilot Chat 窗口中，单击 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-mcp" aria-label="mcp" role="img"><path d="M5.52 1.12a3.578 3.578 0 0 1 6.078 2.98 3.578 3.578 0 0 1 2.982 6.08l-3.292 3.293a.252.252 0 0 0 0 .354l.843.843a.749.749 0 1 1-1.06 1.06l-.844-.843a1.75 1.75 0 0 1 0-2.474L13.52 9.12a2.08 2.08 0 0 0 0-2.94 2.08 2.08 0 0 0-2.94 0L7.731 9.03A.75.75 0 0 1 6.67 7.97l2.85-2.85a2.08 2.08 0 0 0 0-2.94 2.08 2.08 0 0 0-2.94 0l-4.799 4.8A.75.75 0 0 1 .72 5.92Z"></path><path d="M7.52 3.12a.749.749 0 1 1 1.06 1.06L5.731 7.03A2.079 2.079 0 0 0 8.67 9.97l2.85-2.85a.749.749 0 1 1 1.06 1.06l-2.849 2.85A3.578 3.578 0 0 1 4.67 5.97Z"></path></svg> MCP 图标。
3. 在 MCP 注册表窗口中，找到要从可用服务器列表中添加的 MCP 服务器。
4. 在要添加的每个 MCP 服务器旁边，单击“ **安装**”。
5. 添加 MCP 服务器后，单击“ **关闭**”。
6. 在 Copilot Chat 窗口中，单击工具图标。 现在，应会看到已安装的 MCP 服务器的其他工具。

## 手动配置 MCP 服务器

1. 在 Eclipse 底部的状态栏中，单击 Copilot 图标 (<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>)。
2. 在菜单中选择“Open Chat”\*\*\*\*，然后在聊天窗口中单击“Configure Tools...”图标。
   * 或者，可以选择“Edit preferences”****，然后在左窗格中展开 GitHub Copilot 并单击“MCP”****。
3. 在“Server Configurations”下，定义你的 MCP 服务器。 Eclipse 同时支持远程服务器和本地服务器。 远程服务器在外部托管，以便于设置和共享，而本地服务器在本地计算机上运行，并且可以访问本地资源。

可以使用以下配置作为示例：

### 使用 PAT 的远程服务器配置示例

```json copy
{
    "servers": {
        "github": {
            "url": "https://api.githubcopilot.com/mcp/",
            "requestInit": {
                "headers": {
                    "Authorization": "Bearer YOUR_PAT_HERE"
                }
            }
        }
    }
  }
```

### 本地服务器配置示例

```json copy
{
  "servers": {
    "memory": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-memory"
      ]
    }
  }
}
```

</div>

## 创建新的 MCP 服务器

可以创建新的 MCP 服务器以满足你的特定需求，然后将其与 Copilot Chat 集成。 例如，可以创建连接到数据库或 Web 服务的 MCP 服务器，然后使用该服务器 Copilot Chat 在该数据库或 Web 服务上执行任务。

有关创建和配置自己的 MCP 服务器的详细信息，请参阅[官方 MCP 文档](https://modelcontextprotocol.io/quickstart/server)。

## 延伸阅读

* [为 GitHub Copilot CLI 添加 MCP 服务器](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers)
* [为存储库配置 MCP 服务器](/zh/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)
* [在 IDE 中使用 GitHub MCP 服务器](/zh/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/use-the-github-mcp-server)
* [使用 MCP 增强 GitHub Copilot 智能体 模式](/zh/copilot/tutorials/enhance-agent-mode-with-mcp)