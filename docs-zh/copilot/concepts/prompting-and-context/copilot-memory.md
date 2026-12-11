# 关于GitHub Copilot内存

Copilot Memory 通过记住有关存储库和个人编码首选项的事实，帮助 Copilot 随着时间的推移变得更加有效。

任何开始处理现有代码库的开发人员通常会阅读存储库的自述文件、编码约定和其他文档，以了解项目的工作原理以及如何参与。 这有助于他们从一开始就提交高质量的拉取请求。 当他们处理项目时，他们的工作质量通常会提高，因为他们更熟悉代码库并了解其细微差别。 同样，Copilot Memory 允许 Copilot 构建自己对存储库的理解，以及你喜欢的工作方式，使它能够随着时间的推移变得越来越有效。

## 记忆类型

Copilot 可以存储两种类型的内存：

* **存储库级事实**描述代码库，并由你和协作者共享。
* **用户级首选项** 描述你个人偏好的工作方式，并会在不同存储库之间随你沿用。 它们可以包括你想要如何呈现响应、需要审批的操作以及想要 Copilot 在各个项目中遵循的工作流。

|             | 存储库级事实                                                                                                                                                                                                                         | 用户级首选项                                                                                                                   |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ |
| **捕获的内容**   | 有关存储库的事实，例如编码约定、体系结构决策、生成和测试命令以及特定于项目的规则。                                                                                                                                                                                      | 明确声明的、不敏感的首选项、审批要求和跨项目应用的可重用工作流。                                                                                         |
| **谁可以看到它们** | 具有读取权限且有资格使用存储库记忆的用户 查看存储库设置中的内存需要写入访问权限、允许存储库记忆的个人范围选择，以及允许它们的存储库、组织和企业设置。                                                                                                                                                    | 你和任何能查看显示该首选项的共享代理会话的人都可以看到。 个人 **Memory** 页面需要启用用户级首选项。 在 Copilot Business 和 Copilot Enterprise 计划中，组织或企业管理员也可以查看和导出它们。 |
| **适用范围**    | 仅在同一存储库的操作中。                                                                                                                                                                                                                   | Copilot在您的所有存储库中的交互中。                                                                                                    |
| **谁可以创建它们** | 对存储库具有写入访问权限且已启用 Copilot Memory 的用户                                                                                                                                                                                            | 只有你自己，能从你自己的交互中得出答案。                                                                                                     |
| **谁可以删除它们** | 具有写入访问权限且有资格使用存储库记忆的用户，包括在个人范围选择以及适用的存储库、组织和企业设置允许的情况下。 无需启用用户级首选项。 请参阅“[管理企业、组织或存储库的 Copilot 记忆](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator#viewing-and-deleting-repository-level-facts)”。 | 启用用户级首选项时，您可以这样做。 在Copilot Business和Copilot Enterprise计划中，组织或企业管理员也可以删除它们。                                               |
| **如何引用它们**  | 引文指向支持该论断的代码。                                                                                                                                                                                                                  | 引文可能包含直接引用你所说内容的引文。                                                                                                      |

例如，“此存储库使用 Vitest 进行单元测试”是一个关于代码库的事实，它对于在其中工作的每个人都很有用，因此被存储为存储库级事实。 “在应用更改之前解释你的更改”是关于你希望 Copilot 如何表现的声明，因此它会存储为用户级首选项，并适用于你工作的任何地方。

仅当适用设置允许该类型的记忆时，才会创建记忆。

## 可使用Copilot Memory的位置

Copilot Memory 在所有付费 Copilot 计划中均可用。 是否使用它取决于您的计划设置、存储库访问权限以及您所使用的界面。

Copilot Memory 可供 Copilot 在以下场景中使用：

* GitHub Copilot app
* Copilot CLI
* Copilot Chat
* Copilot 在 Visual Studio Code 中
* Copilot code review
* Copilot cloud agent
* Agentic Autofix
* Copilot 在 GitHub Mobile
  中
* Copilot 在 Slack 中
* Copilotin Microsoft Teams

一个 Copilot 界面捕获的事实和偏好设置可供另一个 Copilot 界面使用。 例如，如果 Copilot cloud agent 发现存储库如何处理数据库连接， Copilot code review 则以后可以应用该知识来发现拉取请求中的不一致模式。 同样，如果 Copilot code review 了解到某些设置必须跨两个文件保持同步， Copilot cloud agent 则更改一个文件时将知道更新这两个文件。

> [!NOTE]
> GitHub Copilot app是否可用取决于是否已为你的帐户启用Copilot Memory。 应用中没有可用于启用此功能的设置。 如果可用，个人设置、存储库设置和适用的策略将确定可以使用哪种类型的内存。
>
> 在\*\*\*\* 中的项目的GitHub Copilot app设置是一项单独的功能。 它跨任务存储该项目的偏好设置，而不是本文中所述的共享存储库信息和用户级偏好设置。 编辑或关闭项目的记忆库不会编辑或关闭 Copilot Memory。

## 存储和所有权在内存类型之间有何差异

这两种类型的内存单独存储，其所有权和管理方式不同。

### 存储库级事实

每个仓库级信息都属于一个特定的仓库，并且可以在该仓库的设置中查看和删除。 当 Copilot 发现与当前工作相关的存储库级事实时，它会根据当前分支检查该事实的引文，以判断信息是否仍然准确。 由于这是 Copilot 作出的判断，而不是系统执行的保证，因此不应依赖存储的事实作为始终遵循的规则。 若要一致地提供说明，请改用自定义说明。 请参阅 [结合自定义说明使用 Copilot Memory](#using-custom-instructions-alongside-copilot-memory)。

存储库事实不会在组织的各个存储库之间汇总。 派生仓库不会将其已存储的记忆复制到派生仓库。 在分叉中工作时，用户级首选项仍可应用。

### 用户级首选项

用户级首选项存储在用户设置中。 当找到与其当前工作相关的首选项时 Copilot ，它使用最佳判断来确认首选项仍适用。

#### Copilot Business 和 Copilot Enterprise 计划

在 Copilot Business 和 Copilot Enterprise 计划中，用户级首选项由计费实体拥有，该实体是授予用户许可证的组织或企业。 创建首选项时，该首选项会存储在与用户当前使用情况对应的有效计费实体名下。 然后，在为代理会话创建上下文时 Copilot ，它会再次查看用户的当前活动计费实体，并仅检索该计费实体拥有的首选项。 用户可以在其 [个人设置](https://github.com/settings/copilot/memory?ref_product=copilot\&ref_type=engagement\&ref_style=text\&utm_source=memory-doc-memory-settings\&utm_medium=docs\&utm_campaign=universe-2026)中查看其存储的用户级首选项以及每个显示首选项的所有者。

拥有来自不同地区的多个许可证的用户必须在 [帐户设置](https://github.com/settings/copilot/features?ref_product=copilot\&ref_type=engagement\&ref_style=text\&utm_source=memory-doc-account-settings\&utm_medium=docs\&utm_campaign=universe-2026) 中选择默认计费实体，才能创建新的仓库级 facts 或用户级首选项。

组织和企业所有者可以批量导出或删除其成员的用户级首选项，也可按用户分别执行。 请参阅“[管理企业、组织或存储库的 Copilot 记忆](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator)”。

## 回忆是如何形成的

Copilot 会自行创建记忆，这是与你协作过程中的副产物。 随着 Copilot 的运行，它会注意到有关存储库的持久事实以及你个人偏好的详细信息，并将其存储起来以供后续使用，因为它认为这些信息值得保留。

启用用户级首选项时，可以查看 Copilot 为你存储的首选项，并删除任何你不想让 Copilot 使用的首选项。

若要查看或删除存储库设置中的存储库级记忆，需要：

* 对存储库的写入访问权限
* 使用存储库记忆的资格，具体取决于个人范围选择，以及允许它们的存储库、组织和企业设置

无需为此启用用户级首选项。

不能直接在设置 GitHub.com中创建或编辑单个内存，但可能会影响 Copilot 创建内存：

* 明确说明个人首选项或有关存储库的事实。
* 显式要求 Copilot 记住某些内容。
* 使用 Copilot CLI 批量导入准备好的记忆。 请参阅[使用Copilot CLI导入记忆库](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/create-memories#importing-memories-with-copilot-cli)。

当 Copilot 由于你说的话创建一个记忆时，你的话将被记录为该记忆的引用内容。

Copilot 选择记忆是存储库级事实还是用户级首选项。 它根据该记忆适用于谁来做出该选择，而不是根据由谁陈述。 对于在存储库中工作的任何人来说都适用的内容，就属于存储库级设置，而反映你自己工作方式的内容则属于用户级首选项。 如果你的意图不明确，Copilot 会要求你澄清范围，而不是猜测。 可以通过明确说明该记忆是供你个人使用，还是供在存储库中工作的所有人使用，来避免歧义。

可以创建的内存 Copilot 类型取决于上下文。 仅当 Copilot 在你具有写入权限的存储库中工作时，才会创建存储库级信息，并且仅当 Copilot 能够识别出你是其正在与之交互的用户时，才会创建用户级首选项。

## 为每个内存存储数据

每个记忆都包含 Copilot 需要用来确定是否、何时以及如何使用该记忆的数据。 某些数据（例如投票详细信息）仅供内部使用，因此不会显示在 GitHub 网站上，也不会包含在审计日志中。 下表显示了为每个内存存储的部分数据，并指示哪些字段显示在 GitHub.com 上的设置页面中。

| Data        | Example                                                                                           | 已显示                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ----------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 内存文本内容      | `The payments module must never call Stripe directly — route all charges through BillingGateway.` | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-check" aria-label="Yes" role="img"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0Z"></path></svg>                                                                                                       |
| 主题领域        | `architecture`                                                                                    | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-check" aria-label="Yes" role="img"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0Z"></path></svg>                                                                                                       |
| Agent       | `Copilot cloud agent`                                                                             | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-check" aria-label="Yes" role="img"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0Z"></path></svg>                                                                                                       |
| Model       | `claude-sonnet-4`                                                                                 | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-check" aria-label="Yes" role="img"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0Z"></path></svg>                                                                                                       |
| 计费实体        | `Acme Org`                                                                                        | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-check" aria-label="Yes" role="img"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0Z"></path></svg>                                                                                                       |
| 引文          | —                                                                                                 | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-x" aria-label="No" role="img"><path d="M3.72 3.72a.75.75 0 0 1 1.06 0L8 6.94l3.22-3.22a.749.749 0 0 1 1.275.326.749.749 0 0 1-.215.734L9.06 8l3.22 3.22a.749.749 0 0 1-.326 1.275.749.749 0 0 1-.734-.215L8 9.06l-3.22 3.22a.751.751 0 0 1-1.042-.018.751.751 0 0 1-.018-1.042L6.94 8 3.72 4.78a.75.75 0 0 1 0-1.06Z"></path></svg> |
| 存储的原因       | —                                                                                                 | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-x" aria-label="No" role="img"><path d="M3.72 3.72a.75.75 0 0 1 1.06 0L8 6.94l3.22-3.22a.749.749 0 0 1 1.275.326.749.749 0 0 1-.215.734L9.06 8l3.22 3.22a.749.749 0 0 1-.326 1.275.749.749 0 0 1-.734-.215L8 9.06l-3.22 3.22a.751.751 0 0 1-1.042-.018.751.751 0 0 1-.018-1.042L6.94 8 3.72 4.78a.75.75 0 0 1 0-1.06Z"></path></svg> |
| 存储库事实或用户首选项 | —                                                                                                 | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-x" aria-label="No" role="img"><path d="M3.72 3.72a.75.75 0 0 1 1.06 0L8 6.94l3.22-3.22a.749.749 0 0 1 1.275.326.749.749 0 0 1-.215.734L9.06 8l3.22 3.22a.749.749 0 0 1-.326 1.275.749.749 0 0 1-.734-.215L8 9.06l-3.22 3.22a.751.751 0 0 1-1.042-.018.751.751 0 0 1-.018-1.042L6.94 8 3.72 4.78a.75.75 0 0 1 0-1.06Z"></path></svg> |
| 投票数据        | —                                                                                                 | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-x" aria-label="No" role="img"><path d="M3.72 3.72a.75.75 0 0 1 1.06 0L8 6.94l3.22-3.22a.749.749 0 0 1 1.275.326.749.749 0 0 1-.215.734L9.06 8l3.22 3.22a.749.749 0 0 1-.326 1.275.749.749 0 0 1-.734-.215L8 9.06l-3.22 3.22a.751.751 0 0 1-1.042-.018.751.751 0 0 1-.018-1.042L6.94 8 3.72 4.78a.75.75 0 0 1 0-1.06Z"></path></svg> |
| 到期日期/时间     | —                                                                                                 | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-x" aria-label="No" role="img"><path d="M3.72 3.72a.75.75 0 0 1 1.06 0L8 6.94l3.22-3.22a.749.749 0 0 1 1.275.326.749.749 0 0 1-.215.734L9.06 8l3.22 3.22a.749.749 0 0 1-.326 1.275.749.749 0 0 1-.734-.215L8 9.06l-3.22 3.22a.751.751 0 0 1-1.042-.018.751.751 0 0 1-.018-1.042L6.94 8 3.72 4.78a.75.75 0 0 1 0-1.06Z"></path></svg> |

> [!NOTE]
>
> * 对于未显示的字段，已省略数据示例。
> * 模型和计费实体并不总是存在，因此可能不会显示。
> * 如果计费实体是组织，则建筑图标（🏢）将显示在用户界面中。 如果是企业，将显示地球图标（🌐）。

## 记忆是如何强化和消退的

Copilot 在存储记忆后，不会将其视为永久真实无误。 相反，Copilot 被指示在使用之前检查随每个记忆提供的引文。
Copilot 使用内部投票系统根据每个记忆是否仍然有效来对其有用性进行评分。 它可以对能够验证的记忆投赞成票，如果发现记忆有误或已过时，则会对记忆投反对票。 这强化了有用的记忆。

并非所有内存存储中的内存都会随提示发送到模型。 获得赞成票的记忆更有可能会被发送。 因此，点赞会使记忆在将来的工作中更有可能被应用。 被点踩超过阈值的记忆条目将不再使用，并会在一段时间未使用后被删除。

向上投票和反对票由 Copilot 自动执行。 尽管你可以通过就某条记忆在会话中的使用情况提供正面或负面的评论，来影响 Copilot 对其点赞或点踩，但这可以交给 Copilot 来管理。 某条记忆的投票数会被有意隐藏，但你可以在相关设置页面中记忆的排列顺序里看到投票的效果。 获得赞成票的记忆会在列表中上移，而获得反对票的记忆会下移。

设置页显示按有用性排名的记忆项。
Copilot 已学会不使用的记忆会从列表中隐藏，但可以一直存储到过期为止。 从列表中消失的记忆不一定意味着它已被删除。

如果 Copilot 使用了你不希望它再次使用的记忆，则应从存储库设置（对于存储库事实）或个人设置（对于用户级首选项）中明确将其删除。 请参阅“[管理个人帐户的 Copilot 内存](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself)”。

### 保留期和过期时间

为了防止过时的信息持续存在，存储的存储库事实和用户首选项如果一段时间内未得到强化，则会过期。 到期期限从创建内存时开始，并在当 Copilot 对其点赞时重置。 仅检索记忆不会重置此时间段。

默认到期期限为 90 天。 企业和组织所有者可以将存储库级事实的到期期限配置为 7 到 180 天之间的任何值（含）。 此设置不适用于用户级首选项，后者始终使用默认保留期。 更改保留期不会重新设定已存储的存储库级事实的日期：它们会在下次由 Copilot 强化时采用新的保留期。

如果组织以及组织所属的企业设置了不同的到期期限，则使用两个值的下限。

当 Copilot 对某条记忆点赞时，该记忆的到期期限将重置为默认或已配置的到期期限。 这延长了已使用的存储器的生存期。 点踩某条记忆不会更改该记忆过期前的剩余时间。

> [!NOTE]
> 可以从未合并即关闭的拉取请求中获取存储库事实。
> Copilot 被指示根据当前代码库核对这些事实，但这并不能保证它会识别出每一条过时的信息。

## Copilot 不存储的内容

系统会阻止存储某些内容，并指示 Copilot 不要存储其他内容：

* 检查内存中是否存在敏感信息，例如令牌、密钥或凭据。 检测到秘密的记忆将被拒绝，并且不会存储。
* 系统可以拒绝包含已识别的模型控制令牌的内存，作为防止提示注入的防御。
* Copilot 被指示不要存储敏感个人信息、机密信息或任何以保密方式分享的内容。
* Copilot 指示不要存储短期或特定于任务的指令，因为记忆旨在捕获随时间推移保持真实的东西。

## 默认设置

用户级首选项和仓库级信息具有各自独立的默认值。 以下默认值在可使用 Copilot Memory 的情况下适用，并且你或管理员尚未更改相关设置。 现有的选择退出仍然有效。

| Plan                                   | 用户级首选项的默认值                                                                                                                                                                                                                                                                                                                                                                                                                       |
| -------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Copilot Pro、 Copilot Pro+和 Copilot Max | 已启用。 您可以在[个人设置](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself#disabling-or-enabling-copilot-memory)中选择退出。                                                                                                                                                                                                                                                                                            |
| Copilot Business 和 Copilot Enterprise  | 禁用，直到 [组织所有者](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator#enabling-copilot-memory-for-an-organization) 或 [企业所有者](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator#enabling-copilot-memory-for-an-enterprise) 启用策略。 即使在策略允许使用之前，也可以在 [个人设置](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself#disabling-or-enabling-copilot-memory) 中选择退出。 |

**存储库级信息对于所有这些计划都有单独的默认设置。** 除非企业、组织或仓库设置限制仓库访问权限，否则允许进行仓库访问。 组织的 **存储库记忆** 设置默认为 **“所有存储库** ”，独立于其 **用户记忆** 控制。 个人范围选择可以进一步限制您发起的工作中的记忆库使用。 选择 **允许存储库记忆** 仅禁用用户级首选项，而不禁用存储库级记忆项。 请参阅 [管理 Copilot Memory 存储库](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator#managing-copilot-memory-for-repositories)。

### 每个表面的设置

某些表面具有附加的本地设置。 打开后，图面只有在上述设置也允许时才能使用 Copilot Memory，其中包括你发起工作的个人范围选择。

| Surface                                                                                                                                                                                                                                                                                  | Default                                        | 更多信息                                                                                                                                 |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| Copilot CLI、交互式会话                                                                                                                                                                                                                                                                        | 已开启本地设置项。 遵循您的 GitHub 设置。                      | [管理个人帐户的 Copilot 内存](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself#copilot-memory-in-github-copilot-cli) |
| Copilot CLI、程序化会话                                                                                                                                                                                                                                                                        | 关闭 每次运行都使用 `--enable-memory`。                  | [管理个人帐户的 Copilot 内存](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself#copilot-memory-in-github-copilot-cli) |
| Visual Studio Code                                                                                                                                                                                                                                                                       | 关闭 启用本地设置。                                     |                                                                                                                                      |
| [管理个人帐户的 Copilot 内存](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself#copilot-memory-in-visual-studio-code)                                                                                                                                                     |                                                |                                                                                                                                      |
| GitHub Copilot app                                                                                                                                                                                                                                                                       | 按照你的 GitHub 设置进行操作（如果你的帐户支持）。                  |                                                                                                                                      |
| [管理个人帐户的 Copilot 内存](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself#copilot-memory-in-the-github-copilot-app)                                                                                                                                                 |                                                |                                                                                                                                      |
| Copilot cloud agent                                                                                                                                                                                                                                                                      | 遵循您的 GitHub 设置。                                |                                                                                                                                      |
| [管理个人帐户的 Copilot 内存](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself#disabling-or-enabling-copilot-memory) 和 [管理企业、组织或存储库的 Copilot 记忆](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator#managing-copilot-memory-for-repositories) |                                                |                                                                                                                                      |
| Copilot code review                                                                                                                                                                                                                                                                      | 遵循存储库设置和适用的策略。 用户发起的评审还遵循发起评审的用户对仓库记忆库的个人范围选择。 |                                                                                                                                      |
| [管理企业、组织或存储库的 Copilot 记忆](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator#managing-copilot-memory-for-repositories)                                                                                                                                        |                                                |                                                                                                                                      |
| Agentic Autofix                                                                                                                                                                                                                                                                          | 遵循存储库设置。                                       |                                                                                                                                      |
| [管理企业、组织或存储库的 Copilot 记忆](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator#managing-copilot-memory-for-repositories)                                                                                                                                        |                                                |                                                                                                                                      |

所有这些界面都支持仓库级信息。 除 Copilot code review 和 agentic autofix 外，其他都支持用户级首选项。 在 Copilot CLI 中，用户首选项属于启动会话的用户。

在Copilot app和Copilot CLI交互式会话中，Copilot可以要求你批准保存一条记忆。
Copilot cloud agent 和 Copilot code review 不会就此请求批准。

Copilot cloud agent此处介绍的行为也适用于从 Slack 或 Microsoft Teams 启动的会话。 请参阅 [将 Copilot 云代理与 Slack 集成](/zh/copilot/how-tos/copilot-integrations/integrate-cloud-agent-with-slack) 和 [将 Copilot 云代理与 Teams 集成](/zh/copilot/how-tos/copilot-integrations/integrate-cloud-agent-with-teams)。

Copilot code review 并且 agentic autofix 从不应用存储的用户级首选项。 这与你的个人范围选择是分开的，这可以防止仓库记忆在由你发起的代码评审中被使用。 组织触发的工作不使用个人范围首选项。

在 Copilot CLI 中，只有根代理可以使用 `store_memory` 或 `vote_memory`。 子代理可以在他们有权访问 `read_memories`时读取记忆，但不能更改它们。

> [!NOTE]
> 使用 Copilot SDK 构建的应用程序可以在创建或恢复会话时启用 Copilot Memory 。 SDK 不提供用于列出、编辑或删除记忆的 API。 请参阅“[SDK 和 CLI 兼容性](/zh/copilot/how-tos/copilot-sdk/troubleshooting/compatibility)”。

## 什么决定是否使用 Copilot Memory

用户级首选项和仓库级事实数据具有单独的控件。 是否使用 Copilot Memory 取决于有关内存类型的设置以及正在使用的客户端：

1. **个人设置。** 选择 **允许使用用户记忆**、**允许使用存储库记忆**、**允许使用用户和存储库记忆**，或者 **不要使用记忆**，以控制在你发起的工作中可使用的记忆类型，包括代理会话和用户发起的代码评审。 这不会更改共享存储库设置或其他用户的选择。 组织触发的工作不使用个人范围首选项。 请参阅“[管理个人帐户的 Copilot 内存](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself)”。

   即使策略阻止内存使用，这四个选项仍可选择。 保存的首选项不会替代适用的企业、组织或存储库限制。 如果策略稍后允许所选内存类型，则它将自动生效。 在企业和组织管理的计划中，用户级首选项在管理员启用之前处于关闭状态。

2. **您的企业或组织政策。** 在托管计划中，用户级首选项的策略与存储库内存访问分开。 组织的 Copilot Memory 部分具有独立的 **用户记忆** 和 **存储库记忆** 控制。 如果您拥有来自不止一个组织的许可证，则允许使用用户记忆，前提是任一组织启用它们，除非企业策略阻止它们。 请参阅“[管理企业、组织或存储库的 Copilot 记忆](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator)”。

   如果属于多个企业，则应用最严格的企业策略。 然后，个人设置确定是否在这些策略限制内使用用户记忆。

3. **存储库访问和设置。** 组织所有者可以对全部、选定或不对任何仓库启用仓库级信息，但须受企业限制。 存储库管理员还可以关闭单个存储库的存储库级别信息。

   > [!NOTE]
   > 关闭仓库级信息不会关闭用户级首选项。 同样，禁用用户级首选项本身不会禁用仓库级信息。

4. **您的客户端设置。** 在交互式 Copilot CLI 会话中， `/memory off` 即使其他设置允许它们，也会禁用这两种类型的内存。 此首选项与 GitHub.com 上的设置无关，并会为该计算机上今后的交互式会话保存此首选项。
   `/memory on` 清除此首选项，但不能覆盖个人范围选择或适用的企业、组织或存储库限制。 非交互式运行需要单独的 `--enable-memory` 选项。
   Visual Studio Code 此外，应用程序内也有其自己的设置，无法覆盖个人范围选择或策略。 请参阅“[管理个人帐户的 Copilot 内存](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself)”。

### 何时使用 Copilot Memory 的摘要

要使用 Copilot Memory：

* 您必须拥有受支持的付费 Copilot 计划。
* 您正在使用的客户端必须支持 Copilot Memory，并且任何本地设置都必须允许它。 在 Copilot CLI 中，使用 `/memory show` 检查本地设置。
* 如果有多个 Copilot 许可证，则必须先选择默认计费实体，然后才能存储新的记忆。

对于用户级首选项，个人 Copilot Memory 设置和任何适用的企业或组织策略也必须允许启用这些首选项。

对于存储库级事实：

* 对于你启动的工作，个人范围选择必须允许存储库记忆。 组织触发的工作不使用个人范围首选项。
* 您必须有权访问存储库。
* 必须具有存储库的推送权限，才能创建新的存储库信息。
* Copilot Memory 在存储库的 Copilot 设置中 **不得** 被禁用。
* 如果存储库归组织所有，则组织的 **存储库记忆** 设置必须包含该存储库。
* 任何适用的企业级存储库内存访问限制都必须允许此类访问。

## 使用情况和计费

模型上下文中包含的记忆会计入令牌使用量，并且可能会影响某次交互所消耗的 AI credits。 成本取决于模型和使用的令牌数。 有关详细信息，请参阅“[GitHub Copilot 的模型和定价](/zh/copilot/reference/copilot-billing/models-and-pricing)”。

## 与自定义说明一起使用 Copilot Memory

Copilot Memory 和自定义指令以不同的方式解决类似的问题，它们协同工作。

Copilot Memory 由 Copilot 构建并整理。 它不需要你进行维护，它会适应代码库和习惯的变化，并丢弃不再相关的内容。
Copilot 决定要记住的内容，判断记忆是否仍适用，并且可能不会在每个会话中应用记忆。

自定义说明由你编写和维护。 它们提供供 Copilot 参考的说明，并且可在你的存储库或个人设置中看到，因此你可以准确查看和审查 Copilot 被告知的内容。

使用自定义说明来说明重要规则（如安全要求或强制性评审步骤），并让 Copilot Memory 处理累积的细节，否则这些细节会使指令文件变得冗长且难以维护。 无论是记忆还是自定义指令都不能保证 Copilot 每次都遵循规则，因此请查看其工作。 有关详细信息，请参阅“[GitHub Copilot的自定义说明](/zh/copilot/concepts/prompting/response-customization)”。

## 延伸阅读

* [手动为 GitHub Copilot 创建记忆项](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/create-memories)
* [管理个人帐户的 Copilot 内存](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself)
* [管理企业、组织或存储库的 Copilot 记忆](/zh/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator)