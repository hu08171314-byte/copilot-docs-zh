# 使用 GitHub Copilot 应用 管理 Azure DevOps 工作

处理 Azure DevOps 存储库和拉取请求，而无需离开 GitHub Copilot app。

> [!NOTE]
> GitHub Copilot app中的 Azure DevOps 集成处于公开预览阶段，可能会发生更改。

Azure DevOps 集成将您的存储库连接到 GitHub Copilot app。 可以克隆存储库、启动代理会话以创建分支并更改代码、打开拉取请求、在边栏中跟踪其状态、查看更改，以及使用 Agent Merge它们。

## Prerequisites

在开始之前，需要：

* GitHub Copilot app 已安装并已登录。 请参阅“[GitHub Copilot 应用入门](/zh/copilot/get-started/quickstart-copilot-app)”。
* 有权访问要使用的Azure DevOps组织、项目和存储库的Microsoft 帐户。

云会话不适用于Azure DevOps存储库。

对于 Copilot Business 用户和 Copilot Enterprise 用户，组织或企业管理员必须保持 GitHub Copilot app 启用策略。

Azure DevOps权限适用于通过集成执行的每个操作。 连接帐户不会授予对存储库或拉取请求的其他访问权限。

## 设置Azure DevOps集成

默认情况下禁用Azure DevOps集成。 在连接帐户和添加存储库之前，在应用设置中启用它。

1. 打开应用设置。
2. 单击 **“实验性”**。
3. 启用**Azure DevOps集成**。
4. 如果尚未将Microsoft 帐户添加到应用，请单击“**帐户**”。 单击 **“添加帐户”**，然后按照提示使用用于 Azure DevOps 的 Microsoft 帐户 登录。

## 添加Azure DevOps存储库

若要让代理更改代码，请将存储库添加到应用。

1. 在边栏中的 **“会话”** 旁边，单击 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-plus" aria-label="New" role="img"><path d="M7.75 2a.75.75 0 0 1 .75.75V7h4.25a.75.75 0 0 1 0 1.5H8.5v4.25a.75.75 0 0 1-1.5 0V8.5H2.75a.75.75 0 0 1 0-1.5H7V2.75A.75.75 0 0 1 7.75 2Z"></path></svg>。
2. 单击“**添加Azure DevOps存储库**”。
3. 键入组织名称，从列表中选择存储库，然后按照提示对其进行克隆。

然后，您可以在该存储库中启动代理会话，就像对 GitHub 存储库所做的那样。

## 开始使用代理

在Azure DevOps存储库中启动代理会话，并描述要完成的编码任务。

1. 在边栏中，点击**会话**旁边的<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-plus" aria-label="New" role="img"><path d="M7.75 2a.75.75 0 0 1 .75.75V7h4.25a.75.75 0 0 1 0 1.5H8.5v4.25a.75.75 0 0 1-1.5 0V8.5H2.75a.75.75 0 0 1 0-1.5H7V2.75A.75.75 0 0 1 7.75 2Z"></path></svg>，然后在“在其中开始会话”下选择已连接的 Azure DevOps 存储库。
2. 描述希望代理进行的代码更改。 代理可以创建分支、进行代码更改、提交这些更改和打开拉取请求。
3. 查看智能体的更改，并响应任何审批请求。
4. 代理创建拉取请求后，在边栏中跟踪其状态。 单击“ **查看 PR** ”以在应用中打开它并查看其检查。

代理的工具遵循你的会话的工具权限。 根据设置，创建拉取请求或回复和解决审阅线程等操作可以在没有其他审批提示的情况下运行。 有关详细信息，请参阅“[在 GitHub Copilot 应用中使用代理会话](/zh/copilot/how-tos/github-copilot-app/agent-sessions#choosing-tool-permissions)”。

## 查看和完成拉取请求

使用应用的拉取请求视图检查拉取请求的更改、检查和评审反馈。

1. 对于在当前会话中创建的拉取请求，请单击“**查看 PR**”。
2. 查看其更改和注释。 若要要求代理处理审核评论，请在该评论上单击 **修复**。
3. 查看代理的更改及其对评审线程的回复。
4. 准备好批准拉取请求时，请单击“ **批准**”。
5. 若要合并拉取请求，请单击“ **完成**”，查看确认并确认合并。

Azure DevOps权限以及存储库配置的检查和策略决定了是否可以批准或完成拉取请求。

拉取请求视图中提供了审批、审阅者更改、批注、编辑、合并和生成操作。

还可以启用**Agent Merge** 拉取请求，让代理处理反馈、修复 CI 失败、解决冲突，并在Azure DevOps检查和策略通过时完成拉取请求。 为该拉取请求启用此功能后，代理可以在不进行单独确认的情况下完成该拉取请求。

## 企业控制和活动记录

集成不提供将它限制为所选存储库的设置。 对单个存储库和操作的访问将继续受Azure DevOps权限的约束。

该 GitHub Copilot app 不提供单独的集成审核日志。 操作会以当前登录用户的名义显示在 Azure DevOps 中。

## 与代理共享的数据

返回给代理的 Azure DevOps 内容可进入所选模型的上下文。 这可以包括专用代码、拉取请求说明和差异、评审注释以及生成日志中的摘录。

聊天或工具结果中显示的内容将保留在本地会话历史记录中。 现有的模型限制、训练设置和企业政策将继续适用。 对于 GitHub 提供的模型，数据处理遵循适用于计划的 Copilot 条款与政策。 对于来自其他提供商的模型，请查阅该提供商的条款与数据处理政策。

在应用中注销Microsoft 帐户会删除本地存储的身份验证令牌，但不会撤销Microsoft的访问权限。 若要撤销访问权限，请使用 Microsoft Entra 帐户控制项。

有关负责任地使用代理的指导，请参阅 [应用卡片：GitHub Copilot 智能体](/zh/copilot/responsible-use/agents)。