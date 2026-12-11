# 使用 GitHub Copilot CLI

了解如何从命令行使用 GitHub Copilot 。

GitHub Copilot 的命令行接口（CLI）允许您直接从终端使用 Copilot 。 有关详细信息，请参阅“[GitHub Copilot 命令行界面 (CLI)](/zh/copilot/concepts/copilot-surfaces/copilot-cli)”。

## 先决条件

安装 Copilot CLI。 请参阅“[安装 GitHub Copilot CLI](/zh/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli)”。

## 使用 Copilot CLI

1. 在终端中，导航到包含要使用的代码的文件夹。

2. 输入 `copilot` 以开始 Copilot CLI。

Copilot 将要求你确认你信任此文件夹中的文件。

> [!IMPORTANT]
> 在此 GitHub Copilot CLI 会话期间， Copilot 可能会尝试在此文件夹中和下方读取、修改和执行文件。 只有当你信任此位置中的文件时，才应继续操作。 有关受信任目录的详细信息，请参阅“[GitHub Copilot 命令行界面 (CLI)](/zh/copilot/concepts/copilot-surfaces/copilot-cli#trusted-directories)”。

1. 选择以下选项之一：

**1. Yes**：

Copilot 只能在此会话中处理此位置的文件。

**2.Yes, and remember this folder for future sessions**：

对于此次会话以及未来的会话，你都信任此文件夹中的文件。 从此文件夹启动 Copilot CLI 时，不会再次询问你。 只有在确定Copilot始终可以安全地使用此位置中的文件时，才选择此选项。

**3. 否（Esc）**：

您的Copilot CLI会话结束。

1. 如果当前未登录 GitHub，系统会提示你使用 `/login` 斜杠命令。 输入此命令并按照屏幕说明完成身份验证流程。

2. 在 CLI 中输入提示。

   这可以是简单的聊天问题，也可以是执行特定任务的请求 Copilot ，例如修复 bug、向现有应用程序添加功能或创建新应用程序。

   除了输入外，你还可以说出提示词。 请参阅“[通过 Copilot CLI 使用语音输入](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/voice-input)”。

   有关提示的一些示例，请参“[GitHub Copilot 命令行界面 (CLI)](/zh/copilot/concepts/copilot-surfaces/copilot-cli)”。

3. 查看 Copilot 显示的任何权限提示。 修改或执行文件例如 `touch`、`chmod`、`node` 或 `sed`的工具可能需要审批，具体取决于现有的权限和权限模式。

   选择以下选项之一：

**1. Yes**：

允许 Copilot 使用此工具。 下次 Copilot 想要使用此工具时，它将要求你再次批准它。

**2. 允许该工具在此位置或本次会话中使用**：

措辞和范围取决于请求。 此存储库或目录中显示“不再询问”的选项会记住该位置的批准设置，包括将来的会话。 标有“对于当前运行会话的剩余时间”的选项仅适用于当前会话。

保存审批对许多工具（例如 `chmod`）非常有用，因为它避免重复审批类似的命令。 但是，请注意此选项的安全影响。 例如，保存命令 `rm` 的审批将允许 Copilot 删除当前目录或其子目录中的任何文件，而无需请求批准。

**3. 否，并告诉 Copilot 如何做不同的事情（Esc）**：

Copilot 不会运行该命令。 相反，它会终止当前操作，并等待你输入下一个提示。 你可以指示 Copilot 继续执行任务，但使用不同的方法。

例如，如果要求Copilot创建 bash 脚本，但不想使用脚本Copilot建议，则可以停止当前操作并输入新的提示，例如： `Continue the previous task but include usage instructions in the script`

拒绝工具权限请求时，你还可以向 Copilot 提供有关拒绝的内联反馈，以便它可以调整其方法，而无需完全停止。

## Tips

请用以下建议来优化您使用 Copilot CLI 的体验。

### 停止当前正在运行的操作

如果您输入了提示，随后又决定在其仍处于“思考”状态时阻止 Copilot 继续完成该任务，请在半秒内按两次 <kbd>Esc</kbd> 键。

### 使用计划模式

通过计划模式，可以在编写任何代码之前与 Copilot 实施计划进行协作。 按 <kbd>Shift</kbd>+<kbd>Tab</kbd> 可循环进出计划模式。

### 在提示中包含特定文件

要向提示添加特定文件，请使用 `@` 后跟文件的相对路径。 例如： `Explain @config/ci/ci-required-checks.yml` 或 `Fix the bug in @src/app.js` 。 这会将文件的内容添加到提示中作为 Copilot 的上下文。

开始键入文件路径时，匹配的路径会显示在提示框下方。 使用箭头键选择路径，然后按 <kbd>Tab</kbd> 在提示中补全该路径。

### 附加图像和 PDF

使用支持图像输入的模型时，可以将图像和 PDF 附加到提示。

Copilot 支持以下文件类型：

* JPEG（`.jpg`、`.jpeg`）
* PNG （`.png`）
* GIF（`.gif`）
* WEBP （`.webp`）
* PDF （`.pdf`）
* HEIC （`.heic`）
* HEIF （`.heif`）

图像和 PDF 附件在所有 Copilot 计划中都可用，默认情况下已启用，无需策略即可打开或关闭该功能。

可以在交互式会话期间以下列方式附加文件：

* 在提示中引用文件时，请使用 `@`，后面跟上文件路径。
* 将文件拖放到交互式会话中。
* 将图像复制到剪贴板，然后将其粘贴为附件。

### 处理其他路径下的文件

若要完成任务， Copilot 可能需要处理当前工作目录之外的文件。 如果在交互式会话中输入的提示需要 Copilot 修改当前位置之外的文件，它将要求你批准对文件目录的访问权限。

你也可以随时使用斜杠命令手动添加受信任目录：

```shell
/add-dir /path/to/directory
```

如果您要处理的所有文件都位于其他位置，可以通过使用Copilot CLI或`/cwd`斜杠命令来切换当前工作目录，而无需启动新的`/cd`会话。

```shell
/cwd /path/to/directory
```

### 运行 shell 命令

无需调用模型即可在输入前添加 `!` 以直接运行 shell 命令。

```shell
!git clone https://github.com/github/copilot-cli
```

### 安排提示稍后运行

你可以使用 `/every` 和 `/after` 斜杠命令，将提示安排在以后运行。
`/every` 命令将某个提示安排为重复执行，而 `/after` 命令则将单次提示安排为在指定延迟后执行一次。 例如：

```shell
/every 1h Run frontend tests and report any failures
```

有关详细信息，请参阅“[在 GitHub Copilot CLI 中安排提示](/zh/copilot/how-tos/copilot-cli/automate-copilot-cli/schedule-prompts)”。

### 恢复交互式会话

可以使用`--resume`命令行选项或`/resume`斜杠命令来选择和恢复交互式命令行界面会话，这样就可以使用保存的上下文从您离开的地方继续。 可以在 Copilot cloud agent 上启动 GitHub 会话，然后用 GitHub Copilot CLI 将该会话带入本地环境。

> [!TIP]
> 若要快速恢复最近的本地会话，首选当前存储库或目录中的本地会话，请在终端中输入以下内容：
>
> ```shell
> copilot --continue
> ```

### 使用自定义指令

可以通过将自定义说明添加到正在使用的存储库来增强 Copilot性能。 自定义指令是以自然语言编写的描述性内容，以 Markdown 文件形式存储于仓库中。 当你在该仓库中执行操作时，这些指令将自动包括在你输入的提示中。
Copilot这有助于更好地了解项目的上下文以及如何响应提示。

Copilot CLI 支持：

* `.github/copilot-instructions.md` 文件中仓库范围的指令。
* 路径特定的指令文件：`.github/instructions/**/*.instructions.md`。
* 智能体文件，例如 `AGENTS.md`。

有关详细信息，请参阅“[为 GitHub Copilot CLI 添加自定义说明](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)”。

### 使用 custom agents

custom agent 是 Copilot 的专用版本。
Custom agents 帮助 Copilot 处理独特的工作流、特定的编码约定和专家用例。

Copilot CLI 包括一组用于常见任务的默认 custom agents：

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
      <td>任务</td>
      <td>执行测试和构建等命令，在成功时提供简要总结，在失败时提供完整输出。</td>
    </tr>
    <tr>
      <td>常规用途</td>
      <td>处理复杂的多步骤任务，这些任务需要完整的工具集和高质量的推理，在单独的上下文中运行，以使主对话保持清晰焦点。</td>
    </tr>
    <tr>
      <td>代码评审</td>
      <td>审查更改时，专注于揭示真正的问题，尽量减少干扰。</td>
    </tr>
    <tr>
      <td>研究</td>
      <td>跨代码库、相关存储库和 Web 进行深入研究，生成包含引文的详细报告。</td>
    </tr>
    <tr>
      <td>橡皮鸭</td>
      <td>扮演建设性批评者的角色，为某些重要的任务提供反馈。 由 Copilot CLI 自动使用。</td>
    </tr>
  </tbody>
</table>

CLI 使用的 AI 模型可以选择将任务委托给一个使用具有特定专业知识的 custom agent 运行的附属子代理进程，前提是它认为这样做可以更有效地完成工作。 此模型同样可以选择直接在主智能体中处理工作。

某些内置 custom agents（如橡皮鸭智能体）会由 Copilot 自动代为调用，而非由你直接调用。 运行`/agent`时，你不会将它们视为单独的选项，但你可能会看到Copilot在执行任务时提到它们。

可以使用 Markdown 文件（称为custom agents）定义自己的agent profiles内容，这些文件指定代理应具备哪些专业知识、可以使用哪些工具，以及响应方式的任何特定说明。

可以在用户、存储库或组织/企业级别定义 custom agents ：

| 类型                                        | 位置                        | Scope |
| ----------------------------------------- | ------------------------- | ----- |
| 用户级别 custom agent                         | 本地 `~/.copilot/agents` 目录 | 所有项目  |
| 存储库级别 custom agent                        |                           |       |
| `.github/agents` 本地存储库和远程存储库中的目录          | 当前项目                      |       |
| 组织和企业级 custom agent                       |                           |       |
| `/agents` 组织或企业存储库中的 `.github-private` 目录 | 组织及企业帐户下的所有项目             |       |

在命名冲突的情况下，系统级代理会替代存储库级代理，存储库级代理将替代组织级代理。

Custom agents 可通过三种方式使用：

* 使用 CLI 交互式接口中的斜杠命令从可用 custom agents列表中进行选择：

  ```shell
  /agent
  ```

* 在提示中直接调用 custom agent ：

  ```shell
  Use the refactoring agent to refactor this code block
  ```

Copilot 将自动推断要使用的代理。

* 使用命令行选项指定要使用的 custom agent。 例如：

  ```shell
  copilot --agent=refactor-agent --prompt "Refactor this code block"
  ```

有关详细信息，请参阅“[为Copilot cloud agent创建自定义代理](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/create-custom-agents)”。

### 使用技能

可以创建技能，以增强 Copilot 使用说明、脚本和资源来执行专用任务的能力。

有关详细信息，请参阅“[为 GitHub Copilot CLI 添加代理技能](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-skills)”。

### 使用挂钩

可以使用钩子来扩展和自定义 Copilot CLI 的行为。 挂钩允许在 CLI 会话期间在关键点自动运行自定义 shell 命令。

有关详细信息，请参阅“[与 GitHub Copilot CLI 一起使用挂钩](/zh/copilot/how-tos/copilot-cli/customize-copilot/use-hooks)”。

### 添加 MCP 服务器

Copilot CLI附带已配置的GitHubMCP 服务器。 此 MCP 服务器允许你与资源 GitHub.com进行交互，例如，允许你合并 CLI 中的拉取请求。

若要扩展可用的 Copilot CLI功能，可以添加更多 MCP 服务器。

若要直接从终端添加远程 HTTP 服务器而不启动交互式会话，请使用：

```shell copy
copilot mcp add --transport http SERVER-NAME URL
```

例如：

```shell copy
copilot mcp add --transport http sentry https://mcp.sentry.dev/mcp
```

有关本地服务器和其他选项，请参阅 [为 GitHub Copilot CLI 添加 MCP 服务器](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers#using-the-copilot-mcp-add-subcommand)。

或者，从交互式会话添加服务器：

1. 使用以下斜杠命令：

   ```shell
   /mcp add
   ```

2. 填写你想要添加的 MCP 服务器的详细信息，使用 <kbd>Tab</kbd> 键在各个字段之间切换。

3. 按<kbd> Ctrl</kbd>+<kbd>S</kbd> 以保存详细信息。

你已配置的 MCP 服务器详细信息存储在 `mcp-config.json` 文件中，该文件默认位于 `~/.copilot` 目录下。 可通过设置 `COPILOT_HOME` 环境变量来更改此位置。 有关服务器定义的 JSON 结构的信息，请参阅“[为存储库配置 MCP 服务器](/zh/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers#writing-a-json-configuration-for-mcp-servers)”。

### 上下文管理

Copilot CLI 提供了多个斜杠命令来帮助监视和管理上下文窗口：

* `/usage`：允许查看会话统计信息，包括：
  * 当前会话中使用的GitHub AI Credits量
  * 会话持续时间
  * 已编辑代码的总行数
  * 每个模型的令牌使用情况细分

* `/context`：提供当前令牌使用情况的直观概述

* `/compact`：手动压缩对话历史记录以释放上下文空间

GitHub Copilot CLI 当聊天接近令牌限制的 80% 时，会自动开始压缩后台的历史记录。 这一阈值是动态的：当静态上下文——你的系统消息和工具定义——已经占用限制的大约 75% 或更多时，Copilot 会等到使用量更接近 90% 时才进行压缩，因为在这种情况下，压缩对话能腾出的空间较少。 如果在后台压缩完成之前，使用量达到大约 95%，CLI 会等待后台压缩完成后再继续。

### 启用 assisted permissions

Assisted permissions 在不授予全面权限的情况下减少审批提示。 大型语言模型评估符合条件的权限请求，并自动批准其判定为安全的权限请求。 现有权限和企业规则仍适用，仍需要审批的请求将提交给你。 若要在交互式会话期间打开它，请输入 `/permissions assisted`。 有关详细信息，请参阅“[允许安全命令在未经手动批准的情况下运行](/zh/copilot/concepts/customizations/allowing-safe-commands)”。

> [!NOTE]
> 若要在没有模型安全评审的情况下授予广泛的权限，请使用 `--allow-all` 或 `--yolo` 命令行选项（或在交互式会话中使用 `/permissions allow-all` 或 `/yolo` 斜杠命令）。 这些选项可以允许在未经逐项批准的情况下运行破坏性命令，因此仅在沙盒或其他隔离环境中使用这些选项。 拒绝规则和企业限制仍适用。

### 使用沙盒

可以使用沙盒机制来限制 Copilot 可访问的内容。 本地沙盒不会在沙盒中运行 CLI 本身;相反，代表你运行的命令和工具 Copilot CLI 受到限制，限制了他们对文件系统、网络和系统功能的访问。 若要启用本地沙盒，请在会话中输入 `/sandbox enable` 。

或者，可以在云沙盒中运行整个 Copilot CLI 会话。 若要在云沙盒中启动 Copilot CLI 会话，请运行 `copilot --cloud`。 有关详细信息，请参阅“[关于 GitHub Copilot 的云沙盒](/zh/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes)”。

### 切换模型思考过程可见性

按 <kbd>Ctrl</kbd>+<kbd>T</kbd> 可显示或隐藏模型在任务上工作时的想法。 这会展开/折叠交互式会话中对话中模型输出中的文本。 此设置在会话之间持续存在，使你能够观察 Copilot 如何解决复杂的问题。

### 设置配置

可以使用 `/settings` 斜杠命令查看和更改 Copilot CLI 设置。

* 在本地会话中运行 `/settings` 以打开配置仪表板。 从边栏中选择一个区域，或当侧边栏具有焦点时，按 <kbd>/</kbd> 以搜索设置、区域和本地资源。 在设置列表中，按 <kbd>Ctrl</kbd>+<kbd>R</kbd> 从当前范围中删除所选设置的已保存值。
* 运行 `/settings KEY VALUE` 以直接在 CLI 的提示框中更改设置。
  `KEY` 是设置的名称， `VALUE` 是要设置的值。
* 运行 `/settings show KEY` 以将设置的当前值显示为文本，而无需打开编辑器。

对于交互式会话之外的脚本，请使用 `copilot config`。 请参阅“[GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#using-copilot-config)”。

大多数设置更改会立即生效，无需重启 Copilot CLI。

有关详细信息，请参阅“[使用 \`/settings\` 命令更改设置](/zh/copilot/how-tos/copilot-cli/customize-copilot/change-settings)”。 有关可用设置的完整列表，请参阅 [GitHub Copilot CLI 配置目录](/zh/copilot/reference/copilot-cli-reference/cli-config-dir-reference#configuration-file-settings)。

## 了解更多

有关可与 Copilot CLI 结合使用的命令行选项和斜杠命令的完整列表，请执行以下其中一项操作：

* 在交互式会话的提示框中输入 `?`。
* 在终端中输入 `copilot help`。

有关其他信息，请在终端中使用以下 `copilot help` 子命令之一：

* **配置设置**：

  `copilot help config`

* 环境变量\*\*\*\*：

  `copilot help environment`

* **可用日志记录级别**：

  `copilot help logging`

* ```
            允许或拒绝工具使用的**权限**：
  ```

  `copilot help permissions`

## 反馈

如果你对 GitHub Copilot CLI 有任何反馈，请通过交互式会话中的 `/feedback` 斜杠命令选择相应选项告知我们。 你可以选择参与私密反馈调查、提交 bug 报告或提出新功能建议。

## 后续步骤

Copilot CLI 可以充当对话助理，回答问题并帮助你以交互方式编写代码。 除了聊天之外， Copilot CLI 还支持一系列代理模式，允许你以更大的自主性委托任务。

可以使用代理 Copilot CLI 来支持完整的任务生命周期，从委派工作到查看结果：

* **自主委托任务**：在 autopilot 模式下运行 Copilot CLI 以完成多步骤任务，而无需在每个步骤中批准。 请参阅“[将任务委派给 Copilot](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/delegate-tasks-to-cca)”。
* **调用自定义代理**：调用专为特定任务定制的专用代理，例如代码评审、文档或安全审核。 请参阅“[调用自定义代理](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/invoke-custom-agents)”。
* **引导代理**：在任务执行期间指导和优化代理行为，以保持工作正常。请参阅 [引导 GitHub Copilot CLI 中的智能体](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/steer-agents)。
* **请求代码评审**：使用Copilot CLI 获取对代码更改的 AI 驱动评审。 请参阅“[使用 GitHub Copilot CLI 请求代码评审](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/agentic-code-review)”。

## 延伸阅读

* [GitHub Copilot CLI 的最佳做法](/zh/copilot/how-tos/copilot-cli/cli-best-practices)
* [GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference)
* [GitHub Copilot CLI 配置目录](/zh/copilot/reference/copilot-cli-reference/cli-config-dir-reference)
* [Copilot CLI ACP 服务器](/zh/copilot/reference/copilot-cli-reference/acp-server)