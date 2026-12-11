# GitHub Copilot 的模型和定价

查看 GitHub Copilot 中可用模型的按词元定价方式以及各种计划的超额用量的参考价格。

## 模型定价的工作原理

使用 Copilot时，交互使用令牌：输入令牌（发送到模型的内容）、输出令牌（模型生成的内容）和缓存令牌（模型重用或存储上下文）。 每个令牌都基于所使用的模型定价，总价格转换为 AI credits1 AI credit = $0.01 USD。

交互的成本取决于两个事项：模型和使用的令牌数。

如何跟踪和计费Copilot的使用情况取决于您的计划类型：

* 个人计划（Copilot Free、Copilot Pro和Copilot Pro+Copilot Max）包括GitHub AI Credits按计划而异的津贴。 有关详细信息，请参阅 [个人基于使用情况的计费](/zh/copilot/concepts/billing-and-usage/individuals/billing)。
* Copilot Business和Copilot Enterprise包含按用户GitHub AI Credits分配的津贴，这些津贴汇集在计费实体级别。 有关详细信息，请参阅 [组织和企业的基于使用情况的计费](/zh/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing)。

当使用量超出任何Copilot计划包含的津贴时，超出的使用量将以GitHub AI Credits为单位，按照以下定价表中显示的每个令牌费率进行计费（1AI credit = $0.01 USD）。

如果您通过 iOS 或 Android 上的应用内购买购买了 Copilot Max、Copilot Pro 或 Copilot Pro+，则无法通过应用商店购买额外的 GitHub AI Credits。 但是，如果您的 GitHub 帐户已保存付款方式，则超出您所包含的 AI credits 的其他付费使用量会根据预算设置向该付款方式计费。

若要避免超出计划的费用，请创建或编辑 **捆绑 AI credits 预算**，将其设置为 0 美元，并启用 **“达到预算限制时停止使用”**。 请参阅“[设置预算以控制按流量计费的产品的支出](/zh/billing/how-tos/set-up-budgets#managing-budgets-for-your-personal-account)”。

若要在一个位置管理所有 Copilot 账单，请在 App Store 或 Google Play 中取消移动订阅并重新订阅 GitHub.com。

## 定价表

所有价格均为**每百万词元**。

### OpenAI

> [!NOTE] Models with a **Long context** tier, offer extended capabilities and longer context windows. See [GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models#models-with-extended-capabilities)

GPT-5.6 Sol、GPT-5.6 Luna、、GPT-6 LunaGPT-6 Astra、GPT-6 Sol、GPT-6.1 Sol、、 GPT-6.1 Terra和GPT-6.2 AstraGPT-6.2 Sol包含缓存写入成本，以及缓存输入。 早期的 OpenAI 模型没有缓存写入成本。

<div class="table-nowrap-first-column" role="region" aria-label="OpenAI model pricing" tabindex="0">

| 型号            | 版本状态 | 类别          | 层            | 阈值（输入令牌）       |  Input |   缓存输入 |           缓存写入 |     输出 |
| ------------- | ---- | ----------- | ------------ | -------------- | -----: | -----: | -------------: | -----: |
|               |      |             |              |                |        |        |                |        |
| GPT-5.3-Codex | GA   | Powerful    | Default      | Not applicable |  $1.75 | $0.175 | Not applicable | $14.00 |
|               |      |             |              |                |        |        |                |        |
| GPT-5.4 nano  | GA   | Lightweight | Default      | Not applicable |  $0.20 |  $0.02 | Not applicable |  $1.25 |
|               |      |             |              |                |        |        |                |        |
| GPT-5.6 Luna  | GA   | Lightweight | Default      | ≤ 200K         |  $0.20 |  $0.02 |          $0.25 |  $1.20 |
|               |      |             |              |                |        |        |                |        |
| GPT-5.6 Luna  | GA   | Lightweight | Long context | > 200K         |  $0.40 |  $0.04 |          $0.50 |  $1.80 |
|               |      |             |              |                |        |        |                |        |
| GPT-5.6 Sol   | GA   | Powerful    | Default      | ≤ 272K         |  $4.00 |  $0.40 |          $5.00 | $20.00 |
|               |      |             |              |                |        |        |                |        |
| GPT-5.6 Sol   | GA   | Powerful    | Long context | > 272K         |  $8.00 |  $0.80 |         $10.00 | $30.00 |
|               |      |             |              |                |        |        |                |        |
| GPT-6 Astra   | GA   | Powerful    | Default      | ≤ 272K         | $10.00 |  $1.00 |         $12.50 | $50.00 |
|               |      |             |              |                |        |        |                |        |
| GPT-6 Astra   | GA   | Powerful    | Long context | > 272K         | $20.00 |  $2.00 |         $25.00 | $75.00 |
|               |      |             |              |                |        |        |                |        |
| GPT-6 Luna    | GA   | Lightweight | Default      | ≤ 272K         |  $0.10 |  $0.01 |         $0.125 |  $0.50 |
|               |      |             |              |                |        |        |                |        |
| GPT-6 Luna    | GA   | Lightweight | Long context | > 272K         |  $0.20 |  $0.02 |          $0.25 |  $0.75 |
|               |      |             |              |                |        |        |                |        |
| GPT-6 Sol     | GA   | Powerful    | Default      | ≤ 272K         |  $2.00 |  $0.20 |          $2.50 | $10.00 |
|               |      |             |              |                |        |        |                |        |
| GPT-6 Sol     | GA   | Powerful    | Long context | > 272K         |  $4.00 |  $0.40 |          $5.00 | $15.00 |
|               |      |             |              |                |        |        |                |        |
| GPT-6.1 Sol   | GA   | Powerful    | Default      | ≤ 272K         |  $2.00 |  $0.10 |          $2.50 | $10.00 |
|               |      |             |              |                |        |        |                |        |
| GPT-6.1 Sol   | GA   | Powerful    | Long context | > 272K         |  $4.00 |  $0.20 |          $5.00 | $15.00 |
|               |      |             |              |                |        |        |                |        |
| GPT-6.1 Terra | GA   | Versatile   | Default      | ≤ 272K         |  $1.00 |  $0.05 |          $1.25 |  $5.00 |
|               |      |             |              |                |        |        |                |        |
| GPT-6.1 Terra | GA   | Versatile   | Long context | > 272K         |  $2.00 |  $0.10 |          $2.50 |  $7.50 |
|               |      |             |              |                |        |        |                |        |
| GPT-6.2 Astra | GA   | Powerful    | Default      | ≤ 272K         |  $8.00 |  $0.40 |         $10.00 | $40.00 |
|               |      |             |              |                |        |        |                |        |
| GPT-6.2 Astra | GA   | Powerful    | Long context | > 272K         | $16.00 |  $0.80 |         $20.00 | $60.00 |
|               |      |             |              |                |        |        |                |        |
| GPT-6.2 Sol   | GA   | Powerful    | Default      | ≤ 272K         |  $2.00 |  $0.10 |          $2.50 | $10.00 |
|               |      |             |              |                |        |        |                |        |
| GPT-6.2 Sol   | GA   | Powerful    | Long context | > 272K         |  $4.00 |  $0.20 |          $5.00 | $15.00 |
|               |      |             |              |                |        |        |                |        |

</div>

### Anthropic

> [!NOTE] Models with a **Long context** tier, offer extended capabilities and longer context windows. See [GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models#models-with-extended-capabilities)

除了缓存的输入之外，Anthropic模型还包括缓存写入成本。

<div class="table-nowrap-first-column" role="region" aria-label="Anthropic model pricing" tabindex="0">

| 型号               | 版本状态  | 类别          | 层     | 阈值（输入令牌） | Input | 缓存输入 | 缓存写入 | 输出 |
| ---------------- | ----- | ----------- | ----- | -------- | ----: | ---: | ---: | -: |
|                  |       |             |       |          |       |      |      |    |
| Claude Haiku 4.5 | GA    | Versatile   |       |          |       |      |      |    |
| 默认值              |       |             |       |          |       |      |      |    |
| 不适用              | $1.00 | $0.10       | $1.25 | $5.00    |       |      |      |    |
|                  |       |             |       |          |       |      |      |    |
| Claude Haiku 5.5 | GA    | Lightweight |       |          |       |      |      |    |

Default
|

≤ 100K
\| $0.10 | $0.01 | $0.125 | $0.50 |
\|  |
\| Claude Haiku 5.5 | GA | Lightweight |

Long context
|

> 100K
> \| $0.50 | $0.05 | $0.625 | $2.50 |
> \|  |
> \| Claude Sonnet 4 | GA | Versatile |
> 默认值 |
> 不适用 | $3.00 | $0.30 | $3.75 | $15.00 |
> \|  |
> \| Claude Sonnet 4.6 | GA | Versatile |
> 默认值 |
> 不适用 | $3.00 | $0.30 | $3.75 | $15.00 |
> \|  |
> \| Claude Opus 4.8 | GA | Powerful |
> 默认值 |
> 不适用 | $5.00 | $0.50 | $6.25 | $25.00 |
> \|  |
> \| Claude Opus 5.5 | GA | Powerful |
> 默认值 |
> 不适用 | $4.00 | $0.20 | $5.00 | $20.00 |
> \|  |
> \| Claude Sonnet 5 | GA | Versatile |
> 默认值 |
> 不适用 | $2.00 | $0.20 | $2.50 | $10.00 |
> \|  |
> \| Claude Sonnet 5.5 | GA | Versatile |
> 默认值 |
> 不适用 | $2.00 | $0.10 | $2.50 | $10.00 |
> \|  |
> \| Claude Fable 5 | GA | Powerful |
> 默认值 |
> 不适用 | $10.00 | $1.00 | $12.50 | $50.00 |
> \|  |
> \| Claude Fable 5.1 | GA | Powerful |
> 默认值 |
> 不适用 | $10.00 | $0.25 | $12.50 | $50.00 |
> \|  |
> \| Claude Fable 5.2 | GA | Powerful |
> 默认值 |
> 不适用 | $8.00 | $0.20 | $10.00 | $40.00 |
> \|  |

</div>

### Google

> [!NOTE] Models with a **Long context** tier, offer extended capabilities and longer context windows. See [GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models#models-with-extended-capabilities)

<div class="table-nowrap-first-column" role="region" aria-label="Google model pricing" tabindex="0">

| 型号                                    | 版本状态 | 类别        | 层       | 阈值（输入令牌）       | Input |   缓存输入 |     输出 |
| ------------------------------------- | ---- | --------- | ------- | -------------- | ----: | -----: | -----: |
|                                       |      |           |         |                |       |        |        |
| Gemini 3.8 Flash[^gemini-flash-promo] | GA   | Versatile | Default | Not applicable | $0.75 | $0.075 |  $3.75 |
|                                       |      |           |         |                |       |        |        |
| Gemini 4 Argon                        | GA   | Powerful  | Default | Not applicable | $4.00 |  $0.20 | $20.00 |
|                                       |      |           |         |                |       |        |        |
| Gemini 4 Carbon                       | GA   | Powerful  | Default | Not applicable | $4.00 |  $0.20 | $20.00 |
|                                       |      |           |         |                |       |        |        |
| Gemini 4 Hydrogen                     | GA   | Versatile | Default | Not applicable | $1.50 | $0.075 |  $7.50 |
|                                       |      |           |         |                |       |        |        |
| Gemini 4 Neon                         | GA   | Versatile | Default | Not applicable | $3.00 |  $0.15 | $15.00 |
|                                       |      |           |         |                |       |        |        |

</div>

### 微调 （GitHub）

<div class="table-nowrap-first-column" role="region" aria-label="Fine-tuned model pricing" tabindex="0">

| 型号 | 版本状态 | 类别 | Input | 缓存输入 | 输出 |
| -- | ---- | -- | ----: | ---: | -: |
|    |      |    |       |      |    |

</div>

### Microsoft

<div class="table-nowrap-first-column" role="region" aria-label="Microsoft model pricing" tabindex="0">

| 型号                                        | 版本状态 | 类别          | Input |   缓存输入 |    输出 |
| ----------------------------------------- | ---- | ----------- | ----: | -----: | ----: |
|                                           |      |             |       |        |       |
| MAI-Code-1.1-Flash                        | GA   | Lightweight | $0.20 |  $0.02 | $1.20 |
|                                           |      |             |       |        |       |
| MAI Code 2[^mai-code-2-promo]             | GA   | Powerful    | $0.50 | $0.025 | $2.50 |
|                                           |      |             |       |        |       |
| MAI Code 2 Flash[^mai-code-2-flash-promo] | GA   | Lightweight | $0.05 | $0.005 | $0.25 |
|                                           |      |             |       |        |       |

</div>

### xAI（可解释的人工智能）

> [!NOTE] Models with a **Long context** tier, offer extended capabilities and longer context windows. See [GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models#models-with-extended-capabilities)

<div class="table-nowrap-first-column" role="region" aria-label="xAI model pricing" tabindex="0">

| 型号       | 版本状态 | 类别        | 层            | 阈值（输入令牌） | Input |  缓存输入 |     输出 |
| -------- | ---- | --------- | ------------ | -------- | ----: | ----: | -----: |
|          |      |           |              |          |       |       |        |
| Grok 4.5 | GA   | Versatile | Default      | ≤ 200K   | $2.00 | $0.50 |  $6.00 |
|          |      |           |              |          |       |       |        |
| Grok 4.5 | GA   | Versatile | Long context | > 200K   | $4.00 | $1.00 | $12.00 |
|          |      |           |              |          |       |       |        |
| Grok 4.6 | GA   | Versatile | Default      | ≤ 200K   | $2.00 | $0.50 |  $6.00 |
|          |      |           |              |          |       |       |        |
| Grok 4.6 | GA   | Versatile | Long context | > 200K   | $4.00 | $1.00 | $12.00 |
|          |      |           |              |          |       |       |        |
| Grok 4.7 | GA   | Versatile | Default      | ≤ 200K   | $2.00 | $0.50 |  $6.00 |
|          |      |           |              |          |       |       |        |
| Grok 4.7 | GA   | Versatile | Long context | > 200K   | $4.00 | $1.00 | $12.00 |
|          |      |           |              |          |       |       |        |

</div>

### Moonshot AI

<div class="table-nowrap-first-column" role="region" aria-label="Moonshot AI model pricing" tabindex="0">

| 型号      | 版本状态 | 类别       | Input |  缓存输入 |     输出 |
| ------- | ---- | -------- | ----: | ----: | -----: |
|         |      |          |       |       |        |
| Kimi K3 | GA   | Powerful | $3.00 | $0.30 | $15.00 |
|         |      |          |       |       |        |

</div>

### 图像生成模型

映像生成模型与用于会话的模型单独计费。 发送到图像生成模型的文本计为文本输入、发送到模型的图像计数为图像输入，生成的图像计数为图像输出。 图像生成模型生成图像，而不是文本，因此它们没有文本输出价格。 有关详细信息，请参阅“[关于 GitHub Copilot 中的图像生成](/zh/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/image-generation)”。

<div class="table-nowrap-first-column" role="region" aria-label="Image generation model pricing" tabindex="0">

| 型号                  | 版本状态           |  文本输入 | 缓存的文本输入 |  图像输入 | 缓存图像输入 |   图像输出 |
| ------------------- | -------------- | ----: | ------: | ----: | -----: | -----: |
|                     |                |       |         |       |        |        |
| GPT Image 2.5 Flare | Public preview | $5.00 |   $1.25 | $8.00 |  $2.00 | $30.00 |
|                     |                |       |         |       |        |        |

</div>

## 代码补全

代码完成和next edit suggestions不在AI credits中计费。 对于所有付费 Copilot 计划，它们仍然不受限制，并继续使用其现有的计数机制。

## Copilot code review 的定价方式与使用成本注意事项

对于大多数 Copilot 功能，用于每个交互的模型是可见的，因此可以参考上述定价表来估算成本。
Copilot code review 是一个例外 - 模型是自动选择的，不会透露，因此每令牌成本在评审之间可能会有所不同。

每次代码评审采用两项计费规则：词元消耗量按 AI credits 计费，支撑评审运行的智能体基础设施会消耗 GitHub Actions 分钟时长。

一次评审消耗的 AI credits 数量取决于评审工作量级别。 下表显示了每个评审的估计 AI credits 消耗量，可用于规划成本。

| 查看工作级别   | 每次审阅的典型范围            | 每条评价的平均值（约） |
| -------- | -------------------- | ----------- |
| 轻量版      | $0.05 USD to $1 USD  | $0.25 USD   |
| Balanced | $0.25 USD to $5 USD  | $1.50 USD   |
| 最大值      | $1.50 USD to $25 USD | $10 USD     |

这些数字只是估计值。 消耗通常会随着拉取请求大小和存储库自定义说明而增加。 实际成本可能超出这些范围，并且随着模型的发展而变化。 估计不包括 GitHub Actions 分钟。

如果选择“自适应”作为评审工作级别，Copilot 会在已配置的最大评审工作量范围内选择“Lite”、“平衡”或“最大值”。 估计消耗量因所选工作强度级别而异。

GitHub Actions 分钟先计入仓库，然后在适用的情况下再归属于企业或成本中心。 对于与具有付费 Copilot 许可证的组织成员关联的请求，AI credits 将按成员或组织收费，具体取决于 **选择如何为具有付费 Copilot 许可证的成员计费** 策略的配置方式。

如果与评审关联的人员没有 Copilot 席位，则使用情况将改为向企业或成本中心计费。 对于由 Copilot cloud agent 创建的拉取请求，使用量会优先归属于与该更改关联的人类共同作者。 如果无法向共同作者计费，则使用情况将直接计费给组织。 对于由其他机器人创建的拉取请求，或者当机器人发起评审请求时，相关用量也会直接计入组织账单。 这些拉取请求可进行智能体评审。

可以通过以下方式查看 GitHub Actions 当前在 Copilot code review 上的使用情况：

* **GitHub Actions 指标**：按 `copilot-pull-request-reviewer` 工作流进行筛选。 请参阅“[查看组织的 GitHub Actions 指标](/zh/organizations/collaborating-with-groups-in-organizations/viewing-github-actions-metrics-for-your-organization)”。
* **计费使用情况报告**：使用值`workflow_path`进行筛选`dynamic/agents/copilot-pull-request-reviewer`。 请参阅“[账单报告参考资料](/zh/billing/reference/billing-reports)”。

## 年度 Copilot Pro 和 Copilot Pro+ 订阅者的模型乘数

采用Copilot Pro模式的Copilot Pro+中的\*\*\*\* 和\*\*\*\* 订阅者具有不同的模型乘数。 请参阅“[按请求计费的年度套餐模型乘数（旧版）](/zh/copilot/reference/copilot-billing/request-based-billing-legacy/model-multipliers-for-annual-plans)”。

[^gemini-flash-promo]: Gemini 3.8 Flash is available at the promotional pricing of $0.75 per 1M input tokens, $0.075 per 1M cached input tokens, and $3.75 per 1M output tokens through December 31, 2026.

<!-- expires 2027-05-17 -->

[^mai-code-2-promo]: MAI Code 2 is available at the promotional pricing of $0.50 per 1M input tokens, $0.025 per 1M cached input tokens, and $2.50 per 1M output tokens until May 17, 2027. Starting May 17, 2027, pricing is $1.00 per 1M input tokens, $0.05 per 1M cached input tokens, and $5.00 per 1M output tokens.

[^mai-code-2-flash-promo]: MAI Code 2 Flash is available at the promotional pricing of $0.05 per 1M input tokens, $0.005 per 1M cached input tokens, and $0.25 per 1M output tokens until May 17, 2027. Starting May 17, 2027, pricing is $0.10 per 1M input tokens, $0.01 per 1M cached input tokens, and $0.50 per 1M output tokens.

<!-- end expires 2027-05-17 -->