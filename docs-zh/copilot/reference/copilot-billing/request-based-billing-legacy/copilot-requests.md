# GitHub Copilot中的请求（旧版）

了解 Copilot 中的请求，包括高级请求、它们的工作方式以及如何有效管理您的使用情况。

> [!IMPORTANT] 本文仅适用于现有年度计划中在 2026 年 6 月 1 日之后仍使用旧版基于高级请求计费方式的 Copilot Pro 和 Copilot Pro+ 订阅者。

## 什么是请求？

请求是你要求 Copilot 你执行某些操作的任何交互，无论是生成代码、回答问题还是帮助你完成扩展。 每次在聊天窗口中发送提示或触发来自 Copilot的响应时，都会发出请求。 对于代理特征，只有您发送的提示会被视为高级请求；而操作 Copilot 为完成任务自动执行的操作，例如工具调用，则不计入。 例如，使用 `/plan` 在 Copilot CLI 中会被计作一个高级请求，您发送的任何后续提示则被视为另一个请求。

## 什么是高级请求？

某些 Copilot 功能使用更高级的处理能力，并计入高级请求。 某个功能使用的高级请求数可能有所不同，具体取决于所使用的功能和 AI 模型。

### 高级功能

以下 Copilot 功能可以使用高级请求。

> [!IMPORTANT]
> 从 2026 年 6 月 1 日开始， Copilot code review 模型乘数将为 13。 这意味着每次 Copilot 审阅拉取请求或在你的 IDE 中审阅代码时，你的每月 Copilot 高级请求配额将减少 13。

<div class="ghd-tool rowheaders">

| 功能                                                                                                                                          | 高级请求消耗量                                                      | SKU 归属       |
| ------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ | ------------ |
| [Copilot Chat](/zh/copilot/how-tos/copilot-in-your-ide/chat-with-copilot)                                                                   |                                                              |              |
| Copilot Chat 对每个用户提示使用**一次高级请求**，并乘以模型的费率。 这包括 IDE 中的 Copilot Chat 请求、编辑、代理和计划模式。                                                           |                                                              |              |
| Copilot 付费请求                                                                                                                                |                                                              |              |
| [Copilot CLI](/zh/copilot/concepts/copilot-surfaces/copilot-cli)                                                                            |                                                              |              |
| Copilot CLI 的每个提示将使用默认模型的**一个高级请求**。 对于其他模型，这乘以模型的速率。                                                                                       |                                                              |              |
| Copilot 付费请求                                                                                                                                |                                                              |              |
| [Copilot 代码评审](/zh/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review)                                                | 每次 Copilot 审查拉取请求（当被分配为审阅者时）或审查 IDE 中的代码时，都会消耗 **13 次高级请求**。 | Copilot 付费请求 |
| [Copilot cloud agent](/zh/copilot/concepts/copilot-surfaces/copilot-on-github)                                                              |                                                              |              |
| Copilot cloud agent 每个会话使用**一个高级请求**，乘以模型的费率。 当提示 Copilot 执行任务时，会开始会话。 此外，在活动会话期间发出的每条实时指导评论，每个会话使用**一个高级请求**，乘以模型的速率。                      |                                                              |              |
| Copilot cloud agent 付费请求                                                                                                                    |                                                              |              |
| [Copilot Spaces](/zh/copilot/concepts/prompting-and-context/spaces)                                                                         |                                                              |              |
| Copilot Spaces 对每个用户提示使用**一次高级请求**，并乘以模型的费率。                                                                                                |                                                              |              |
| Copilot 付费请求                                                                                                                                |                                                              |              |
| [OpenAI CodexVisual Studio Code 集成](/zh/copilot/concepts/agent-capabilities/about-agents/about-third-party-coding-agents#vs-code-extension) | 在预览版中，OpenAI Codex 的每个提示使用**一个高级请求**乘以模型乘数费率。                | Copilot 付费请求 |
| [第三方编码代理](/zh/copilot/concepts/agent-capabilities/about-agents/about-third-party-coding-agents)                                             | 在预览版中，每次向第三方编码智能体发送提示消耗的请求数量是 **1 次高级请求**乘以模型的倍率。            | Copilot 付费请求 |

</div>

> [!NOTE]
> 从 2025 年 11 月 1 日开始，针对Spark和Copilot cloud agent的高级请求将在专用 SKU 中进行跟踪。 这为每个 AI 产品提供更好的成本可见性和预算控制。

> [!TIP]
> 有关查看已使用的高级请求数以及使用情况优化方式相关建议的说明，请参阅“[监控 GitHub Copilot 的使用情况和权益（旧版）](/zh/copilot/reference/copilot-billing/request-based-billing-legacy/monitor-premium-requests)”。

## 各计划的请求限额是如何运作的？

> [!NOTE]
> 高级请求的计费从 2025 年 6 月 18 日开始，所有付费的 Copilot 计划从 GitHub.com 开始，到 2025 年 8 月 1 日从 GHE.com 开始。 仅为付费计划将请求计数器重置为零。

如果你使用的是**付费计划**，则可获得无限内联建议。 已设置速率限制以满足高需求。 请参阅“[GitHub Copilot 的使用限制](/zh/copilot/concepts/billing-and-usage/individuals/usage-limits)”。

付费计划还每月提供一定额度的高级请求，可用于高级聊天交互、使用高级模型的内联建议以及其他高级功能。

<div class="ghd-tool rowheaders">

|                           | Copilot Pro                                                                                                                                                                                                                                                                                                             | Copilot Pro+                                                                                                                                                                                                                                                                                                            |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 定价                        |                                                                                                                                                                                                                                                                                                                         |                                                                                                                                                                                                                                                                                                                         |
| $10 USD 每月<br>（对某些用户免费）   |                                                                                                                                                                                                                                                                                                                         |                                                                                                                                                                                                                                                                                                                         |
| $39 USD 每月                |                                                                                                                                                                                                                                                                                                                         |                                                                                                                                                                                                                                                                                                                         |
| 付费请求                      | 每月 300 个                                                                                                                                                                                                                                                                                                                | 每月 1500 个                                                                                                                                                                                                                                                                                                               |
| 以每次请求 0.04 美元的价格购买额外的高级请求 | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-check" aria-label="Included" role="img"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0Z"></path></svg> | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-check" aria-label="Included" role="img"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0Z"></path></svg> |

</div>

## 月底未使用的请求会怎样？

上个月未使用的请求不会结转到下个月。 高级请求计数器在每个月的第一天 00:00:00 UTC 重置。 请参阅“[监控 GitHub Copilot 的使用情况和权益（旧版）](/zh/copilot/reference/copilot-billing/request-based-billing-legacy/monitor-premium-requests)”。

## 如果高级请求用完了怎么办？

> [!NOTE]
> 以下用户无法获取额外的高级请求：
>
> * 在 iOS 或 Android 上通过 Copilot Pro 订阅或已经订阅 Copilot Pro+ 或 GitHub Mobile 的用户。

如果你用完了所有高级请求，当月剩余时间内，你仍然可以使用包含了其中一个内置模型的 Copilot。 此规定可能会有变化。 在高使用率期间，包含的模型的响应时间可能会有所不同。 对包含的模型的请求可能会受到速率限制。 请参阅“[GitHub Copilot 的使用限制](/zh/copilot/concepts/billing-and-usage/individuals/usage-limits)”。

如果您需要超出每月额度的更多高级请求，请为额外的高级请求设置预算，或升级到更高等级的套餐。 请参阅“[设置预算以控制按流量计费的产品的支出](/zh/billing/how-tos/set-up-budgets)”。

## 模型乘数

每个模型都有一个高级请求乘数，具体取决于其复杂性和资源使用情况。 根据此乘数扣除保费请求津贴。

请参阅“[按请求计费的年度套餐模型乘数（旧版）](/zh/copilot/reference/copilot-billing/request-based-billing-legacy/model-multipliers-for-annual-plans)”。