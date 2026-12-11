# 管理智能体会话

实时监视代理的进度，使用后续提示对其进行引导，并停止或存档会话。

使用代理 GitHub 面板监视和管理存储库中的代理会话。

## 监视代理活动

从代理面板（可从 GitHub 上的任何页面访问）或从你的 [Copilot 主页](https://github.com/copilot?ref_product=copilot\&ref_type=engagement\&ref_style=text\&utm_source=managing-agent-sessions-article-product-cta\&utm_medium=docs\&utm_campaign=universe-2026)跟踪会话。 由您启动的会话，或由其他用户提示 Copilot 处理的会话，将显示在您的会话列表中。

单击会话以打开会话日志和概述，可在其中监视代理的进度、令牌使用情况和会话长度。

## 查看会话日志

会话日志显示了 Copilot内部推理及其用于了解存储库、进行更改和验证其工作的工具。
Copilot 有自己的临时开发环境，因此可以运行自动化测试和代码检查程序，以在推送之前验证更改。

## 跟踪会话日志的提交

来自 Copilot cloud agent 的提交由 Copilot 创作，启动任务的人列为共同作者。 每个提交消息都包含会话日志的链接，以便跟踪在代码评审或审核期间发生更改的原因。 提交已签名，并在GitHub上显示为“已验证”。

## 控制代理会话

如果 Copilot 正朝着错误的方向前进，或者你意识到原始提示需要调整，则可以在不停止会话的情况下重定向它。

1. 打开[Copilot您的主页](https://github.com/copilot?ref_product=copilot\&ref_type=engagement\&ref_style=text\&utm_source=manage-track-agents-home-1\&utm_medium=docs\&utm_campaign=universe-2026)，然后选择该会话。

2. 在会话日志下面的提示框中，键入后续操作。 例如：

   ```text
   Use our existing ErrorHandler utility class instead of writing custom try-catch blocks for each endpoint.
   ```

3. 按 <kbd>Enter</kbd>。
   Copilot 在完成当前工具调用后将实现你的输入。

每个引导消息消耗 AI credits。 控制不适用于第三方编码代理。

## 从另一个客户端继续会话

在云沙盒中运行的会话不会绑定到启动它们的设备或客户端。 会话、其文件及其正在进行的工作都位于 GitHub 托管的基础架构中。 因此，可以随着一天中工作的变化在不同客户之间切换，而无需复制文件、重新安装依赖项或再次解释任务。 有关详细信息，请参阅“[关于 GitHub Copilot 的云沙盒](/zh/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes#continue-sessions-across-clients)”。

下面介绍同一会话如何随你在桌面端与手机端之间切换。

1. **从GitHub Copilot app开始。** 在办公桌前，你将在云沙盒中启动会话并描述任务。
   Copilot 开始在云端运行，因此你可以关闭笔记本电脑，会话将持续运行。

2. **从GitHub Mobile转向。** 在外出时，您可以在手机上打开会话以检查 Copilot 的进度。 如果正朝着错误的方向前进，请发送后续提示以重新引导。

3. **在 GitHub.com 上审核。** 稍后，从任何浏览器打开该会话以读取会话日志，并检查在你跟进后 Copilot 所做的更改。

4. **在Copilot CLI中完成。** 回到终端，可以恢复同一会话，其完整历史记录和工作完好无损，并一直工作，直到你准备好打开拉取请求。

在每个步骤中，你都使用同一会话。
Copilot 保留对话和到目前为止的工作，因此每个客户端都能从上一个客户端停下的地方继续。

### 在各个客户端中查找场次

* **GitHub.com**：转到 [github.com/copilot](https://github.com/copilot?ref_product=copilot\&ref_type=engagement\&ref_style=text\&utm_source=manage-track-agents-home-2\&utm_medium=docs\&utm_campaign=universe-2026)。 最近的会话列在“从上次停下的地方继续”下。 若要查看所有会话，请单击“ **全部查看**”。
* **GitHub Mobile**：点击右下角的 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>Copilot**。 你的会话列在“代理会话”下。
* **Copilot CLI**：打开 **“会话”** 选项卡，或在交互式会话中输入 `/resume` 。 云会话与本地会话一起显示。 有关详细信息，请参阅“[使用多个 GitHub Copilot CLI 会话](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/work-with-multiple-sessions)”。
* **GitHub Copilot app**：会话显示在边栏中。 单击会话以将其打开。

## 停止会话

如果任务不再需要完成，或者想要通过新的提示重新开始，请单击会话日志查看器中的 **“停止会话** ”。 停止会话将结束 GitHub Actions 运行并保留任何已推送的提交。

## 存档会话

存档已停止的会话以将其从会话列表中删除。

1. 打开已停止的会话。
2. 单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-kebab-horizontal" aria-label="More actions" role="img"><path d="M8 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3ZM1.5 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Zm13 0a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Z"></path></svg>**，然后单击“ **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-inbox" aria-label="inbox" role="img"><path d="M2.8 2.06A1.75 1.75 0 0 1 4.41 1h7.18c.7 0 1.333.417 1.61 1.06l2.74 6.395c.04.093.06.194.06.295v4.5A1.75 1.75 0 0 1 14.25 15H1.75A1.75 1.75 0 0 1 0 13.25v-4.5c0-.101.02-.202.06-.295Zm1.61.44a.25.25 0 0 0-.23.152L1.887 8H4.75a.75.75 0 0 1 .6.3L6.625 10h2.75l1.275-1.7a.75.75 0 0 1 .6-.3h2.863L11.82 2.652a.25.25 0 0 0-.23-.152Zm10.09 7h-2.875l-1.275 1.7a.75.75 0 0 1-.6.3h-3.5a.75.75 0 0 1-.6-.3L4.375 9.5H1.5v3.75c0 .138.112.25.25.25h12.5a.25.25 0 0 0 .25-.25Z"></path></svg> 存档会话**”。
3. 在对话框中，单击“ **是”，存档**。

Copilot cloud agent 会话可以存档，但不能删除。 只能删除来自 GitHub Copilot CLI、VS Code、JetBrains 或 GitHub Copilot app 的本地会话。 有关删除会话的详细信息，请参阅 [关于 GitHub Copilot 会话数据](/zh/copilot/concepts/security-governance-and-network-settings/session-data#deleting-session-data)。

## 共享会话

Copilot cloud agent 会话默认 **共享** 。 它们显示在存储库的“代理”选项卡上的“所有会话”视图中，对有权访问存储库的任何人可见。

默认情况下，本地会话（来自 GitHub Copilot CLI、 VS CodeJetBrains 或 GitHub Copilot app） **未共享** 。 你可以选择从存储库的“智能体”选项卡共享本地会话，授予存储库协作者只读访问权限。 若要共享或取消共享本地会话，请使用会话菜单中的共享控件。

收件人可以查看会话的提示、响应和文件更改，但无法引导或修改会话。 共享本地会话显示在“所有会话”视图中，但不会为其他用户的会话查询编制索引（它们不会显示在其他用户 `/chronicle` 的结果中）。

有关会话同步的详细信息，请参阅 [关于 GitHub Copilot 会话数据](/zh/copilot/concepts/security-governance-and-network-settings/session-data#session-syncing)。

## 查询过去的会话

您可以通过在 Copilot Chat、VS Code、JetBrains、GitHub Copilot app 或 GitHub.com 中用自然语言提问来搜索您的会话历史记录。
Copilot会搜索你来自Copilot CLI、Copilot cloud agent和Copilot code review的已同步会话，以提供答案。

您只能查询由您启动的会话。 默认情况下，会话数据是专用的，但可以选择共享单个会话进行仅查看访问。 请参阅本文前面的 [“共享会话](#share-a-session) ”。

### Prerequisites

您的会话必须与您的 GitHub 账户同步。 默认情况下，会话数据会自动同步。 如果已选择退出同步（通过 CLI 设置 JSON 中的设置 `"remoteExport": false` ），或者组织尚未启用“在云中存储本地会话”策略，则会话查询不可用。 有关详细信息，请参阅“[关于 GitHub Copilot 会话数据](/zh/copilot/concepts/security-governance-and-network-settings/session-data#session-syncing)”。

### 示例查询

```text
What agent tasks did I run last week?
```

```text
Find the session where I refactored authentication.
```

```text
Have I worked on anything related to the payments API?
```

```text
Show me sessions where the agent struggled or I had to correct it multiple times.
```

Copilot 可以在同步会话中搜索提示、响应、文件更改和其他上下文。

有关特定于 CLI 的会话查询和 `/chronicle` 命令，请参阅 [使用 GitHub Copilot CLI 会话数据](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/chronicle)。 有关如何存储和同步会话数据的概念性信息，请参阅 [关于 GitHub Copilot 会话数据](/zh/copilot/concepts/security-governance-and-network-settings/session-data)。

## 延伸阅读

* [使用GitHub Copilot处理任务的最佳做法](/zh/copilot/tutorials/cloud-agent/get-the-best-results)