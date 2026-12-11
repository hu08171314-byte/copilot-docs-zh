# GitHub Copilot 的模型托管

了解如何为 GitHub Copilot 托管不同的 AI 模型。

GitHub Copilot 可以使用各种 AI 模型。 本文介绍如何托管和提供这些模型。

## OpenAI 模型

用于：

* GPT-5.3-Codex
* GPT-5.4 nano
* GPT-5.6 Luna
* GPT-5.6 Sol
* GPT-6 Astra
* GPT-6 Luna
* GPT-6 Sol
* GPT-6.1 Sol
* GPT-6.1 Terra
* GPT-6.2 Astra
* GPT-6.2 Sol

这些模型由 OpenAI 和 GitHub 的 Azure 基础结构托管。

OpenAI 做出 [以下数据承诺](https://openai.com/enterprise-privacy/)： *我们 \[OpenAI] 不会根据客户业务数据训练模型*。 数据处理遵循 OpenAI 的企业隐私评论。

GitHub 使用 OpenAI 维护 [零数据保留协议](https://platform.openai.com/docs/guides/your-data) 。

GitHub Copilot模型处理的所有输入请求和输出响应将继续通过GitHub Copilot的内容筛选系统。 这些筛选器包括检查公共代码匹配（在应用时）及检测和阻止有害或冒犯性内容的机制。

## Anthropic 模型

用于：

* Claude Haiku 4.5
* Claude Haiku 5.5
* Claude Sonnet 4.6
* Claude Sonnet 5
* Claude Sonnet 5.5
* Claude Opus 4.8
* Claude Opus 4.8 (fast mode) (preview)
* Claude Opus 5.5
* Claude Fable 5
* Claude Fable 5.1
* Claude Fable 5.2

> [!WARNING]
> 当使用 Claude Fable 5.1、Claude Fable 5.2 或 Claude Fable 5
> 时，Anthropic 默认会保留数据，包括提示和输出，用于运行可检测有害使用的安全分类器。
>
> 客户可以申请在有时限的豁免下，于 2026 年底之前以零数据保留（ZDR）方式使用Claude Fable 5、Claude Fable 5.1或Claude Fable 5.2，同时 Anthropic 逐步推出企业前沿保障措施（EFS）。 此后，继续使用这些模型需要 EFS，这将使符合条件的客户能够自行控制其数据，同时启用自动化安全监视。 对于已批准并配置为此类访问的企业，Claude Fable 5Claude Fable 5.1以及Claude Fable 5.2请求将在 2026 年底启用模型时使用 ZDR 终结点。
>
> 若要了解企业是否符合条件并请求访问权限，请联系 GitHub 你的帐户团队。
>
> 对访问的审批不会自动启用Claude Fable 5、Claude Fable 5.1或Claude Fable 5.2。 企业或组织管理员仍必须启用每个模型，然后用户才能访问该模型。 除 Claude Fable 5、Claude Fable 5.1 和 Claude Fable 5.2
> 外，其他 Claude 模型继续在 ZDR 下运行。
>
> 使用 ZDR 启用 Fable 模型的客户同意仅将此模型用于内部操作，包括为自己的客户开发和评估产品。 它们可能无法使模型终结点或输出在外部可用。

这些模型由 Amazon Web Services、人类SBC和谷歌云平台托管。
GitHub 具有提供商协议，以确保数据不被用于训练。 下面列出了每个提供商的其他详细信息：

* Amazon Bedrock：亚马逊作出[以下数据承诺](https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html)：*Amazon Bedrock 不会存储或记录你的提示和补全。Amazon Bedrock 不使用你的提示和完成来训练任何 AWS 模型，也不会将它们分发给第三方*。

<!-- markdownlint-disable GHD046 -->

* Anthropic PBC：GitHub 与 Anthropic 保持[零数据保留协议](https://privacy.anthropic.com/en/articles/8956058-i-have-a-zero-retention-agreement-with-anthropic-what-products-does-it-apply-to)，用于 GitHub Copilot 中普遍可用的 Anthropice 特征。
  Claude Fable 5、Claude Fable 5.1和Claude Fable 5.2默认情况下不在本协议涵盖范围内。 符合资格要求的企业可以在单独的有时限豁免下，于 2026 年底前使用 Claude Fable 5、Claude Fable 5.1 和 Claude Fable 5.2，且实行零数据保留；请联系您的客户经理了解更多信息。 Anthropic 的某些处于 beta 阶段或 公开预览 的功能（包括通过 Messages API 进行的工具搜索）也不在本协议涵盖范围内。 对于这些功能，根据[Anthropic的ZDR文档](https://platform.claude.com/docs/en/build-with-claude/zero-data-retention)，Anthropic可能会保留数据。
  GitHub 将更新此页面，因为 ZDR 覆盖范围发生更改。

<!-- markdownlint-enable GHD046 -->

* Google Cloud：[作为其服务条款的一部分，Google 承诺不就 GitHub 数据进行培训](https://cloud.google.com/vertex-ai/generative-ai/docs/data-governance)。
  GitHub 此外，不会被即时记录用于滥用监测。

为了提供更好的服务质量并减少延迟，GitHub 使用[提示缓存](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)。 可以阅读有关 [Anthropic PBC](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)、[Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html) 和 [Google Cloud](https://cloud.google.com/vertex-ai/generative-ai/docs/partner-models/claude-prompt-caching) 上的提示缓存的详细信息。

使用 Claude 时，输入提示和输出完成将继续经过 GitHub Copilot 的内容筛选器，进行公共代码匹配（如果应用），以及针对有害或冒犯性内容的筛选。

## Google 模型

用于：

* Gemini 3.8 Flash
* Gemini 4 Argon
* Gemini 4 Carbon
* Gemini 4 Hydrogen
* Gemini 4 Neon

GitHub Copilot 使用托管在 Google Cloud Platform（GCP）上的 Gemini 模型。 使用 Gemini 模型时，系统会将提示和元数据发送到 GCP，这会做出 [以下数据承诺](https://cloud.google.com/vertex-ai/generative-ai/docs/data-governance)： *Gemini 不使用提示或其响应作为数据来训练其模型。*

为了提供更好的服务质量并减少延迟，GitHub 使用 [Google 的持久缓存](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention#durable-data-caching)。 缓存的数据经过加密并保留最多 24 小时。 缓存的数据永远不会用于训练或微调模型。

使用 Gemini 模型时，输入提示和输出补全将继续通过 GitHub Copilot 的内容筛选器运行，以匹配公共代码和过滤有害或冒犯性内容（如果适用）。

## xAI 模型

用于：

* Grok 4.5
* Grok 4.6
* Grok 4.7

这些模型托管在 xAI 上。 xAI 在 GitHub Copilot 零数据保留 API 策略下运行这些模型。 这意味着 xAI 会提交该用户内容（发送到模型的输入以及模型生成的输出）：

不会出现以下情况\*\*\*\*：

* 出于任何目的（包括人工评审）记录
* 保存到磁盘或以任何形式保留，包括以元数据形式保留
* xAI 人员可访问
* 用于模型训练

只会出现以下情况\*\*\*\*：

* 临时存在于 RAM 中，时长为处理并响应每个请求所需的最短时间
* 传送响应后立即从内存中删除

在使用 xAI 时，输入提示和输出完成将继续通过 GitHub Copilot 的内容筛选器进行公共代码匹配（在应用时），以及有害或冒犯性内容的筛选器进行处理。

## Microsoft模型

用于：

* MAI Code 1.1 Flash
* MAI Code 2
* MAI Code 2 Flash

这些模型是托管在 GitHub 的 Azure 租户中的第一方 Microsoft 模型。

MAI Code 1.1 Flash 如果满足 GPU 和内存要求，也可以在本地托管在用户自己的计算机上。 请参阅 [将 LLM 模型添加到 GitHub Copilot 应用](/zh/copilot/how-tos/github-copilot-app/add-llm-models#installing-a-local-model-from-the-model-picker) 和 [将 LLM 模型添加到 GitHub Copilot CLI](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-llm-models#installing-a-local-model-from-the-model-picker)。

GitHub 不使用 Copilot Business 或 Copilot Enterprise 客户数据来训练 AI 模型。

当这些模型托管在云端时，GitHub可能会针对个人订阅者使用[](/zh/site-policy/privacy-policies/github-general-privacy-statement)交互数据（即使用Copilot Pro、Copilot Pro+、Copilot Free和Copilot Max计划的用户）来训练和改进 AI 模型，这将遵循我们的Copilot和适用的用户设置。 在 Copilot 会话期间，这可能包括提示（输入）、建议（输出）和生成的代码片段。 单个订阅者可以选择不让其数据用于 AI 模型训练。 若要管理此设置，请参阅 [以个人订阅者身份管理 GitHub Copilot 策略](/zh/copilot/how-tos/manage-your-account/manage-policies#model-training-and-improvements)。

在云端托管时，这些模型在GitHub的租户内通过 Microsoft Azure AI Foundry 提供，并受GitHub针对此部署的数据处理配置约束。 有关如何处理、保留和保护Azure AI Foundry上提供的模型的数据、隐私和安全性的详细信息，请参阅Microsoft文档中[Azure销售的 Foundry 模型的数据、隐私和安全性](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy?tabs=azure-portal)。

当这些模型托管在云中时，输入提示和输出完成将继续通过 GitHub Copilot 的公共代码匹配内容筛选器（如适用）以及针对有害或冒犯性内容的内容筛选器处理。 当 MAI Code 1.1 Flash 在本地托管时，模型可能不会使用与由 GitHub 提供的模型相同的安全筛选器，并且可能更容易受到恶意指令的影响，尤其是在自动批准操作时。

## 开放式权重模型

开放权重模型的权重可公开获取。 托管因模型而异，以下各节介绍。 客户提示和响应不会发送给原始模型开发人员。

### Moonshot AI 模型

用于：

* Kimi K3

Kimi K3 由 Moonshot AI 开发。 它是一个开放权重模型，其对齐程度可能低于其他 Copilot 模型，且地理偏见风险较高。 在启用模型之前，请查看 [Kimi K3 模型卡](https://huggingface.co/moonshotai/Kimi-K3) 并运行自己的评估。

Kimi K3 由 GitHub 在 Fireworks AI 上托管。

Kimi K3 受与托管服务提供商签订的零数据保留协议保护。 烟花 AI 不使用提示或完成来训练模型，并且不会将提示和完成发送到 Moonshot AI。

GitHub 不使用 Copilot Business 或 Copilot Enterprise 客户数据来训练 AI 模型。 对于单个订阅者Copilot Free（、Copilot Pro和Copilot Pro+Copilot Max用户），GitHub可以使用Copilot交互数据，包括提示（输入）、建议（输出）和会话期间Copilot生成的代码片段，以根据 [GitHub 一般隐私声明](/zh/site-policy/privacy-policies/github-general-privacy-statement) 和适用的用户设置训练和改进 AI 模型。 单个订阅者可以选择不让其数据用于 AI 模型训练。 若要管理此设置，请参阅 [以个人订阅者身份管理 GitHub Copilot 策略](/zh/copilot/how-tos/manage-your-account/manage-policies#model-training-and-improvements)。

使用 Kimi K3时，输入提示和输出完成将继续通过 GitHub Copilot 的内容过滤器运行。

## 内联建议

内联建议（包括虚影文本和下一个编辑建议）由托管在 Azure 上的模型为 Copilot Business 和 Copilot Enterprise 计划提供支持。
Copilot Free 和 Copilot Student 用户模型托管在烟花 AI 上。