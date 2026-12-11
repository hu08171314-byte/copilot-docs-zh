# 排除GitHub Copilot的常见故障问题

本指南介绍与 GitHub Copilot 相关的常见问题及其解决方法。

有关一般使用GitHub Copilot、产品影响、人工监督和隐私的问题，请参阅常见问题解答的综合列表[GitHub Copilot](https://github.com/features/copilot#:~:text=Frequently%20asked%C2%A0questions)。

如果 GitHub Copilot 停止工作，请检查 GitHub“ [状态”页](https://githubstatus.com) 中是否有任何影响 GitHub Copilot 或模型可用性的活动事件。

## 无法在 IDE 中使用 GitHub Copilot 扩展

我们建议你在计算机上设置 GitHub Copilot 时遵循 GitHub Copilot 的快速入门指南。 有关详细信息，请参阅“[在 IDE 中使用GitHub Copilot快速入门](/zh/copilot/get-started/quickstart-for-using-github-copilot-in-your-ide)”。

扩展 GitHub Copilot 经常更新以修复 bug 并添加新功能。 请务必使扩展保持最新状态，因为较旧的客户端无法与 GitHub Copilot 服务器通信。 在所有已安装 GitHub Copilot 扩展的计算机上更新该扩展。

如果在 GHE.com 上使用 托管用户帐户 的 Copilot 计划，则需要在登录之前更新一些设置。 请参阅 [通过 GHE.com 上的帐户使用 GitHub Copilot](/zh/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom)。

有关在受支持的 IDE 中配置 GitHub Copilot 的详细信息，请参阅 [在环境中配置 GitHub Copilot](/zh/copilot/how-tos/copilot-in-your-ide/set-up-copilot/configure-in-ide)。

## GitHub Copilot 在某些文件中不起作用

如果你使用的是拥有 GitHub Copilot 或 Copilot Business 许可证的 Copilot Enterprise，则在某些文件的编辑器中可能看不到内联建议。 当文件被排除在 GitHub Copilot 使用之外时，会发生此情况。 内容排除可以由存储库管理员或组织所有者进行配置。

当文件受内容排除设置影响时， GitHub Copilot 将不会在该文件中建议内联建议，并且该文件的内容不会用于通知其他文件中的内联建议。

如果某个文件已被配置为 GitHub Copilot 的排除内容，则状态栏中的图标上会显示一条斜线。 将鼠标悬停在该图标上可看到工具提示，告知哪些设置已应用此限制。

![VS Code 中 Copilot 图标的屏幕截图，其中包含内容排除的工具提示。](/assets/images/help/copilot/copilot-disabled-for-repo.png)

有关详细信息，请参阅“[从GitHub Copilot中排除内容](/zh/copilot/how-tos/configure-content-exclusion/exclude-content-from-copilot)”。

## GitHub Copilot 未应用内容排除项

可以在存储库 和组织 级别配置内容排除。 排除的范围由设置规则所在的级别确定：

* **存储库管理员**可以排除其管理的任何组织拥有的存储库中的内容。 这会影响在这些特定存储库中工作的任何 Copilot 用户。
* **组织所有者** 可以为通过其组织分配了 Copilot 席位的用户排除内容。

添加或更改内容排除项后，可能需要长达 30 分钟才能在已加载设置的 IDE 中生效。 可以将更改应用于自己的 IDE，强制其重新加载内容排除设置。 有关详细信息，请参阅 [从GitHub Copilot中排除内容](/zh/copilot/how-tos/configure-content-exclusion/exclude-content-from-copilot#propagate-content-exclusion-changes-to-your-ide)。

> [!NOTE]
> 内容排除不是文件系统安全边界，无法保证阻止所有形式的文件访问。 这是对 GitHub 所控制工具的防护措施，并不保证第三方 MCP 服务器或客户端会遵守。
>
> 也有可能 Copilot会使用排除文件中的语义信息，如果该信息是由 IDE 间接提供的。 此类内容的示例包括代码中使用的符号的类型信息和悬停时显示的定义，以及常规项目属性，例如生成配置相关信息。

## 错误：“GitHub Copilot 无法连接到服务器。 扩展激活失败”

此错误表示你没有 Copilot 计划，或者在连接到 GitHub API 以请求使用 GitHub Copilot 的令牌时出错。

若要从 api.github.com 请求另一个令牌，请尝试从 IDE 登录和注销 Copilot。 注销后， Copilot 将提示你重新登录。

如果无法连接到服务器，可以在我们的 [discussion 论坛](https://github.com/orgs/community/discussions/categories/copilot)中创建讨论。 可以将你的 IDE 中的日志文件包含在内以帮助我们排查问题。 有关从特定 IDE 获取日志文件的详细信息，请参阅 [查看环境中GitHub Copilot 的日志](/zh/copilot/how-tos/troubleshoot-copilot/view-logs)。

## Copilot 不建议使用多行代码

这是一个已知问题，我们的团队正在努力进行修复。 有关详细信息，请参阅有关讨论的此注释[GitHub Community](https://github.com/orgs/community/discussions/40522#discussioncomment-4701470)。

## 错误：已达到速率限制

此错误表明你已超出请求的 Copilot 速率限制。
GitHub 使用速率限制来确保每个人都能够公平地访问 Copilot  该服务，并防止滥用。

由于容量有限，大多数人在使用特定模型时会遇到速率限制。

服务级别的请求速率限制确保了所有Copilot用户的高质量服务，不应影响典型甚至深度参与Copilot的使用情况。 我们了解到有些用例受到了它的影响。
GitHub 正在对 Copilot 的速率限制算法进行迭代改进，以确保不阻碍合法的用例。

如果你受到速率限制，错误消息可能会提示你等待限制重置后再试，建议你在某个时间重试，或提示你升级套餐以获得更多使用额度。 有关限制重置时要执行的操作的详细信息，请参阅 [GitHub Copilot 的使用限制](/zh/copilot/concepts/billing-and-usage/individuals/usage-limits#what-to-do-if-you-hit-a-limit)。

如果你在 Copilot中反复遇到速率限制，请联系 [GitHub 支持](https://support.github.com)。

## 在 IDE 中找不到Copilot Chat

如果在编辑器中找不到 Copilot Chat ，请确保已选中 [在 IDE 中向 GitHub Copilot 提问问题](/zh/copilot/how-tos/copilot-in-your-ide/chat-with-copilot/chat-in-ide) 的“先决条件”部分。

> [!NOTE]
> 链接的文章有各种 IDE 的选项卡。

## 最新的 Copilot Chat 在 Visual Studio Code 中无法运行

由于 Copilot Chat 的深度 UI 集成，对 Copilot Chat 的更改与 Visual Studio Code 发布一致。 因此，Copilot Chat 的每个新版本仅与最新版本的 Visual Studio Code 兼容。 这意味着，如果使用较旧版本的 Visual Studio Code，则将无法使用最新的 Copilot Chat。

只有最新的 Copilot Chat 版本才会使用 Copilot 服务提供的最新大型语言模型，因为即使是次要模型升级也需要扩展中的提示更改和修复。 旧版本的 Copilot Chat 仍将使用 Copilot 的最新内联建议。

若要使用Copilot Chat，请确保使用的是[最新版本。Visual Studio Code](https://code.visualstudio.com/updates)

## 帐户的 托管用户帐户 身份验证问题

如果在 GHE.com 上使用 托管用户帐户 的 Copilot 计划，则需要在登录之前更新一些设置。 请参阅 [通过 GHE.com 上的帐户使用 GitHub Copilot](/zh/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom)。

## Visual Studio Code 中的身份验证问题

如果你登录了 GitHub，而 Copilot 在 Visual Studio Code 中不可用，则可能是身份验证问题所致。 尝试执行以下步骤来解决问题：

1. 在窗口左下角 Visual Studio Code ，单击 **“帐户”** 图标，将鼠标悬停在 GitHub 用户名上，然后单击“ **注销** ”按钮。
2. 若要重新加载 Visual Studio Code，请按 <kbd>F1</kbd> 打开命令面板，然后选择“ **开发人员：重载窗口**”。
3. 重新加载Visual Studio Code后，重新登录您的GitHub账户。

## Visual Studio 中的身份验证问题

如果在尝试使用Copilot ChatVisual Studio时遇到身份验证问题，可以尝试以下步骤来解决此问题。

1. 请检查你登录 GitHub 时使用的 Visual Studio ID 是否与被授予 Copilot Chat 访问权限时使用的 ID 相同。
2. 检查你的 GitHub ID/凭据是否需要在 Visual Studio 中进行刷新。 有关详细信息，请参阅 GitHub 文档中的Visual Studio。
3. 请尝试删除 ID GitHub 并将其重新添加到Visual Studio并重新启动Visual Studio。
4. 如果上述步骤不起作用，请单击“ **共享反馈** ”按钮，然后选择“ **报告问题** ”以向团队报告问题 Visual Studio 。

   ![Visual Studio 中“共享反馈”按钮的屏幕截图。](/assets/images/help/copilot/vs-share-feedback-button.png)

## GitHub.com 上的聊天响应中断

如果聊天响应意外终止，请在响应完成之前尝试重新提交问题。

在 Copilot Chat （[github.com/copilot](https://github.com/copilot?ref_product=copilot\&ref_type=engagement\&ref_style=text)），可以通过单击 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-sync" aria-label="Retry" role="img"><path d="M1.705 8.005a.75.75 0 0 1 .834.656 5.5 5.5 0 0 0 9.592 2.97l-1.204-1.204a.25.25 0 0 1 .177-.427h3.646a.25.25 0 0 1 .25.25v3.646a.25.25 0 0 1-.427.177l-1.38-1.38A7.002 7.002 0 0 1 1.05 8.84a.75.75 0 0 1 .656-.834ZM8 2.5a5.487 5.487 0 0 0-4.131 1.869l1.204 1.204A.25.25 0 0 1 4.896 6H1.25A.25.25 0 0 1 1 5.75V2.104a.25.25 0 0 1 .427-.177l1.38 1.38A7.002 7.002 0 0 1 14.95 7.16a.75.75 0 0 1-1.49.178A5.5 5.5 0 0 0 8 2.5Z"></path></svg> 聊天响应下的按钮重新提交问题。

## Copilot 返回无意义或不相关的文本

在极少数情况下，响应可能包含与提示无关的文本块。 这可能包括其他语言或编写系统中的不可理解的措辞或片段，并且它可能出现在聊天响应、建议的代码编辑或代理进行的工具调用中。

这是由基础 AI 模型生成的。 模型以概率方式生成响应，因此它们偶尔会返回主题外输出。 这并不意味着你的帐户、代码或数据已遭到入侵，也并不意味着其他用户的内容已向你暴露。

若要解决该问题：

1. 如果代理正在运行，请在重试并查看任何意外的工具调用及其效果之前将其停止。 放弃或撤消意外的文件更改。 作为一般做法，在接受或提交建议之前，请始终查看 AI 生成的建议。
2. 重新提交提示词。 重试通常返回预期结果。
3. 尝试其他模型。 请参阅“[更改 GitHub Copilot 对话助手 的 AI 模型](/zh/copilot/how-tos/use-ai-models/change-the-chat-model)”。
4. 向提示添加显式说明，告知 Copilot 保持关注所请求的任务。

如果这种情况反复发生，请联系 [GitHub 支持](https://support.github.com) 并包括你正在使用的模型、请求 ID（如果可用）、问题的屏幕截图以及每次出现的日期和时间。

## 其他阅读材料

* [GitHub 和贸易管制](/zh/site-policy/other-site-policies/github-and-trade-controls)