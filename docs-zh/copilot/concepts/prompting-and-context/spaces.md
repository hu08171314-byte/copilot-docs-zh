# 关于GitHub Copilot Spaces

了解如何使用 Copilot Spaces 组织和共享上下文，从而提升 Copilot Chat in GitHub 的效果并帮助协作者。

Copilot Spaces 让你组织 Copilot 用来回答你问题的上下文。
Spaces 可以包括存储库、代码、拉取请求、问题、自由文本内容，如脚本或笔记、图像和文件上传。 可以提出 Copilot 基于该上下文的问题，或与团队共享空间，或公开共享，以支持协作和知识共享。

## 为什么使用 Copilot Spaces？

无论是在团队中单独工作还是协作， Spaces 都可以帮助你变得更 Copilot 有用。

使用 Copilot Spaces 可以：

* 从 Copilot中获取更相关的具体答案。
* 通过将完成任务所需的内容集中到一个地方，保持工作流畅。
* 通过与团队共享知识，减少重复提问。
* 通过超越聊天记录时效的自助式上下文，支持入职引导和信息复用。

随着项目的发展，工作空间保持同步。
GitHub 文件以及添加到空间中的其他基于 GitHub 的源会随其更改自动更新，使 Copilot 成为你项目中永不过时的专家。

## 谁可以使用 Spaces？

任何拥有 Copilot 许可证的人（包括 Copilot Free）都可以创建和使用 Spaces。

## 我可以与谁共享 Spaces ？

Spaces 可以属于个人帐户或组织，共享选项因空间所属者而异。

### 组织拥有的空间

组织拥有的空间可以与其他组织成员共享，你决定要授予其他成员（管理员、编辑者、查看器）的访问权限级别。

或者，可以选择向组织成员授予“无访问权限”，并使空间保持隐藏状态。

如果您的 Spaces 包含来自多个组织的数据，或混合了私人数据和组织数据，则它可能无法在 Copilot in the cloud 中正常工作。 有关恢复包含不兼容专用源的 Spaces 中聊天功能的步骤，请参阅 [创建 GitHub Copilot Spaces](/zh/copilot/how-tos/copilot-on-github/customize-copilot/copilot-spaces/create-copilot-spaces#restoring-chat-use-in-spaces-with-incompatible-private-sources)。

### 个人拥有的空间

属于个人帐户的空间可以公开共享、与特定 GitHub 用户共享，或仅限创建该空间的人员访问。

默认情况下，公开共享空间仅查看。

查看者只能查看他们有权访问的源。

创建或使用 Spaces 资格是基于用户的，取决于授予用户 Copilot 席位的组织。 目前，系统不会阻止在尚未配置 Spaces 或已禁用 Spaces 的组织下创建空间。 这意味着，如果用户的 Copilot 席位来自另一个已启用 Spaces 的组织，则他们可以在此类组织中创建空间。

## 可在何处使用 Spaces？

可以在Copilot Spaces中使用Copilot Chat in GitHub。 你还可以在 IDE 中利用 Copilot Spaces，并通过 IDE 中的 GitHub MCP 服务器访问你的空间中的上下文。

## 使用 Spaces 如何影响我的使用情况？

在空间中提交的问题会算作 Copilot Chat 请求，并会根据所使用的模型和处理的令牌数量消耗 AI credits。

* 如果你是用户 Copilot Free ，此使用情况将计入每月聊天限制。
* 对于 Copilot Business 和 Copilot Enterprise，使用情况取自企业共享 AI credits 池。 有关如何计算消耗的详细信息，请参阅 [组织和企业的基于使用情况的计费](/zh/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing)。

## 后续步骤

若要开始使用 Spaces，请参阅 [创建 GitHub Copilot Spaces](/zh/copilot/how-tos/copilot-on-github/customize-copilot/copilot-spaces/create-copilot-spaces)。