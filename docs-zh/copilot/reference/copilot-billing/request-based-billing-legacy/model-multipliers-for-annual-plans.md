# 按请求计费的年度套餐模型乘数（旧版）

基于请求计费模式下，继续采用 Copilot Pro 和 Copilot Pro+ 年度计划的订阅者对应的模型乘数。

> [!IMPORTANT] 2026 年 6 月 1 日， GitHub 移动到基于使用情况的计费。 本文中的模型乘数仅适用于使用现有Copilot Pro、并在 2026 年 6 月 1 日之后仍继续采用旧版Copilot Pro+模式的 \*\*\*\* 和 \*\*\*\* 订阅用户。
>
> 若要详细了解这些计费变更，包括作为现有 Copilot Pro 和 Copilot Pro+ 年度套餐订阅者您有哪些可选方案，请参阅 [Copilot 计费（旧版）有哪些变化](/zh/copilot/reference/copilot-billing/request-based-billing-legacy/what-changed-with-billing)。

根据基于旧版高级请求的计费模型，每个模型都有一个高级请求乘数，具体取决于其复杂性和资源使用情况。 根据此乘数扣除保费请求津贴。

模型乘数是特定于旧版高级请求计费系统的概念，**不适用于**GitHub基于使用情况的新计费模型。

计划中包含的 Copilot 模型可能会更改。

模型乘数和成本可能会发生变化。

> [!NOTE] 旧版年度 Copilot 计划上的用户将不会获得对新模型和功能的访问权限。

## 模型乘数

下表显示了每个受支持的模型的模型乘数。

> [!NOTE]
> 这些模型的乘数可能会更改。
>
> * Claude Sonnet 4.6
>
> 如果您在Copilot CLI、Copilot Chat、GitHub Copilot app或Copilot cloud agent中使用auto model selection，则有资格获得 10% 折扣。 例如，如果模型乘数为 1 倍，则会改为按 0.9 倍计费。

| 型号                 |   乘数 |
| ------------------ | ---: |
|                    |      |
| Claude Haiku 4.5   | 0.33 |
|                    |      |
| Claude Opus 4.8    |   27 |
|                    |      |
| Claude Sonnet 4.6  |    9 |
|                    |      |
| GPT-5.3-Codex      |    6 |
|                    |      |
| MAI-Code-1.1-Flash | 0.25 |
|                    |      |
| MAI Code 2         |    1 |
|                    |      |
| MAI Code 2 Flash   | 0.33 |
|                    |      |

### 模型倍数 Copilot code review

Copilot code review 模型乘数为 13。 这意味着每次 Copilot 审阅拉取请求或在你的 IDE 中审阅代码时，你的每月 Copilot 高级请求配额将减少 13。

## 延伸阅读

* 若要了解有关高级请求的详细信息，请参阅 [GitHub Copilot中的请求（旧版）](/zh/copilot/reference/copilot-billing/request-based-billing-legacy/copilot-requests)。
* 若要详细了解基于使用情况的新计费模型的工作原理，请参阅 [个人基于使用情况的计费](/zh/copilot/concepts/billing-and-usage/individuals/billing)。