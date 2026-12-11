# 关于 GitHub Copilot Dreaming

了解Copilot Dreaming如何更新Copilot的上下文、如何启用它以及如何查看运行结果。

> [!NOTE]
> Copilot Dreaming处于公开预览，可能会发生变化。

Copilot Dreaming 在后台工作，使 Copilot 的记忆和存储库指引保持最新。 它分析符合条件的Copilot会话和拉取请求审查反馈，以识别有用信息、更正过时的指导并删除重复记忆。 例如，当存储库的说明描述过时的测试命令时，它可以提出更新。

Copilot Memory存储存储库事实和个人偏好，即使Copilot Dreaming处于关闭状态，Copilot也可在正常交互期间学习和重用这些信息。
Copilot Dreaming 在后台维护这些记忆内容，以确保这些记忆内容保持相关且准确。 它更新上下文，而不是基础 AI 模型。 有关 Copilot Memory 的详细信息，请参阅 [关于GitHub Copilot内存](/zh/copilot/concepts/prompting-and-context/copilot-memory)。

无需保持 Copilot 对话处于打开状态，Copilot Dreaming 也可运行。

## Dreaming 可以执行什么操作

| 能力      | 它使用的信息              | Output                     |
| ------- | ------------------- | -------------------------- |
| 存储库自定义  | 符合条件的存储库会话、代码、记忆和指导 | 更新的存储库记忆以及提议的指令或技能更改       |
| 个人记忆策展  | 你符合条件的会话和个人记忆       | 已更新个人记忆内容。 个人说明或技能文件未更改    |
| 自定义代码评审 | 有关合并拉取请求和当前存储库代码的反馈 | 面向未来Copilot code review的指导 |

存储库自定义可以审查已跟踪的`.github/copilot-instructions.md`、`.github/instructions/**`、`.github/agents/**`、`AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`REVIEW.md`和`.github/skills/**`文件。 它不一定更改每个文件。
Copilot 使用哪些说明、技能和记忆，取决于 Copilot 功能。

## 变更的应用方式

* **记忆内容：** Copilot Dreaming 自动添加、更新和删除记忆内容，无需对每次更改单独批准。
* **签入说明和技能：** Copilot Dreaming 在拉取请求中提出更改。 在合并拉取请求之前，文件保持不变。
* **代码评审指南：** Copilot Dreaming 在没有拉取请求的情况下更新内部代码评审指南。 此指导补充了Copilot code review也使用的已签入指令文件。

AI 生成的指南可能不正确。 在合并之前查看建议的文件更改。 若要查看或删除记忆，请参阅[数据和控制](#data-and-controls)。 并非每次运行都会进行更改或打开拉取请求（PR）。

在 Copilot Dreaming 上配置 GitHub.com。 若要在 Copilot app 中查看各次运行输出，请参阅 [管理企业、组织或存储库的 Copilot 记忆](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator#viewing-copilot-dreaming-results-in-the-copilot-app)。

## 可用性和先决条件

Copilot Dreaming 可供符合条件的付费 Copilot 计划使用。 初始预览版需要访问 GPT-6.1 Sol，并且在 Copilot Pro 上不可用。 它不支持带数据驻留功能的GitHub Enterprise Cloud。

每个功能都需要以下设置：

\| 能力 |
Memory 设置 |
Dreaming 设置 | 会话同步 | 其他必需的设置 |
\| --- | --- | --- | --- | --- |
\| 存储库自定义 | 存储库级Memory已启用 | 通过组织策略或个人拥有的存储库设置启用 | Required | 策略允许使用 GPT-6.1 Sol |
\| 个人记忆策展 | 个人Memory已启用 | 个人Dreaming在适用情况下由托管策略允许，并已为用户启用 | Required | 策略允许使用 GPT-6.1 Sol |
\| 自定义代码评审 | 存储库级Memory已启用 | 通过组织策略或个人拥有的存储库设置启用 | 不是必需 | Copilot code review及其预览功能已启用。 策略允许使用 GPT-6.1 Sol |

代码评审自定义目前不支持自托管运行器。

所有功能都需要拥有符合条件的 Copilot 订阅，并根据适用的企业和组织策略获得相应权限。 请参阅“[管理企业、组织或存储库的 Copilot 记忆](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator#enabling-copilot-dreaming)”。

对于启用了 Dreaming 的组织拥有的存储库，GitHub 在为云会话存储、Copilot code review 或其预览功能启用策略时，或向 Memory 授予存储库访问权限时，会重新检查资格。

每个 Dreaming 设置都启用其先决条件在其范围内满足的功能。 对于存储库，这可以包括存储库自定义和代码评审自定义。 不能单独打开或关闭这些功能。

### 启用会话同步

会话同步会将本地会话保存到您的 GitHub 帐户。 对于Copilot CLI和GitHub Copilot app，它默认启用，但受组织和企业策略约束。

对于从企业或组织获取Copilot的用户，企业或组织策略设置中“Copilot CLI”下的**在云中存储本地会话**必须至少设置为**从云查看**。 如果策略已禁用或未配置，会话将保持本地状态。 有关详细信息，请参阅“[远程控制 GitHub Copilot CLI 会话](/zh/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/about-remote-control)”。

如果您之前在GitHub Copilot app中将`false`设为Copilot CLI，从而禁用了您自己的`remoteExport`和`~/.copilot/settings.json`会话的同步，请删除该设置以恢复默认行为，或将其设置为`true`。 同步仍受功能可用性和适用的企业或组织策略的约束。

## 成本和使用情况

Copilot Dreaming模型使用情况在Copilot中作为您现有AI credits使用情况的一部分计费，而不是作为Copilot Dreaming的单独项目计费。 成本取决于处理量以及已启用的用户和存储库的数量，包括非活动存储库。 有关 GitHub Copilot 的计费详细信息，请参阅 [组织和企业的基于使用情况的计费](/zh/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing) 和 [个人基于使用情况的计费](/zh/copilot/concepts/billing-and-usage/individuals/billing)。

每次 Copilot Dreaming 运行都使用 AI credits。 这包括不进行任何更改或处理非活动存储库的运行。 启用 Copilot Dreaming 之前，应查看存储库覆盖范围和计费控制。

管理员可以监控其企业或组织的 AI credits 使用情况。 总使用量包括其他功能，应用归属需要详细的使用情况报告，而不是 **AI 使用情况** 视图。 请参阅“[查看按流量计费的产品和许可证的使用情况](/zh/billing/how-tos/products/view-productlicense-use#analyzing-ai-credits-usage)”。

单个用户可以在其个人 Copilot 设置中查看自己的使用情况。 请参阅“[监控您的GitHub AI Credits使用情况](/zh/copilot/how-tos/manage-and-track-spending/monitor-ai-usage)”。

在企业中增加启用 Copilot Dreaming 的组织数量之前，请确保为相关的计费帐户配置支出控制。 仅靠警报并不能阻止使用。 每用户预算可能不包括仓库级应用使用情况，并且各个 Copilot Dreaming 应用安装的独立预算不可用。 有关详细信息，请参阅“[设置预算以控制按流量计费的产品的支出](/zh/billing/how-tos/set-up-budgets)”。

## 数据和控件

Copilot Dreaming 可以使用以前同步的会话、记忆、存储库内容和拉取请求评审反馈。 每次运行只能使用其中一些信息。 关闭会话同步不会删除已同步的会话。

拉取请求中提议的指令和技能对有权访问该存储库的人员可见。
Copilot Dreaming 不会更改谁可以访问或管理个人记忆。 请参阅“[关于GitHub Copilot内存](/zh/copilot/concepts/prompting-and-context/copilot-memory#user-level-preferences)”。

若要停止将来的运行，请在相关企业、组织、个人或存储库设置中禁用 Copilot Dreaming 。 在企业级别，选择 **全部禁用**。 关闭个人Dreaming不会停止针对组织所属存储库的运行。 已在进行中的执行可能会继续。

关闭Copilot Dreaming不会撤销其更改、删除其创建的信息、关闭其拉取请求或恢复已删除的记忆。 可以单独管理现有更改：

* 查看和删除个人设置中的个人记忆。 请参阅“[管理个人帐户的 Copilot 内存](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself#viewing-and-deleting-your-user-level-preferences)”。
* 在存储库设置中查看和删除存储库记忆。 请参阅“[管理企业、组织或存储库的 Copilot 记忆](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator#viewing-and-deleting-repository-level-facts)”。
* 查看、关闭或合并拉取请求，其中包含对说明和技能的建议更改。

运行 Copilot app 详细信息不是完整的活动历史记录，不包括撤消运行的选项。

有关详细信息，请参阅“[关于 GitHub Copilot 会话数据](/zh/copilot/concepts/security-governance-and-network-settings/session-data)”。

## 延伸阅读

* [管理个人帐户的 Copilot 内存](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself#enabling-copilot-dreaming-for-your-personal-account)
* [管理企业、组织或存储库的 Copilot 记忆](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator#enabling-copilot-dreaming)