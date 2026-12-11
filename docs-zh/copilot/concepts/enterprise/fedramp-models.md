# 适用于 GitHub Copilot 的 FedRAMP 兼容模型

将用户限制为具有 FedRAMP Moderate 认证的模型。

如果您的企业在美国使用带有数据驻留权的 GitHub Enterprise Cloud，您可以启用一项策略以确保Copilot计划的用户只能使用拥有**FedRAMP Moderate**认证的模型。

## 可用模型

用户将能够在其界面的模型选择器 Copilot 中查看所在区域的可用模型。

> [!NOTE]
> 模型可用性随时间变化。 发布于GitHub.com的新模型可能需要额外的时间，直到提供商部署区域基础设施并获得必要的认证后才能提供。

启用 FedRAMP 策略将用户限制为以下模型：

<!-- Note: US data resident and FedRAMP compliant models are currently the same, but this may not always be the case. However, we should be able to add new models after this reusable reference in the relevant article -->

* GPT-4o mini
* GPT-4o
* GPT-4.1
* GPT-5.2
* GPT-5.3-Codex
* 克劳德·海库 4.5
* 克劳德海库 5.5
* 克劳德·桑内特 5
* Claude Sonnet 5.5
* Claude Opus 5.5
* Gemini 4 Argon

## 客户端版本要求

若要与模型强制一起使用 Copilot ，开发人员必须使用兼容的客户端版本。 通常，2025 年或更高版本中发布的任何 Copilot 扩展或 CLI 版本都包含必要的策略强制功能。

如果用户尝试使用Copilot与较旧且不兼容的客户端，他们会被提示更新其扩展或CLI以继续。

## 支持 Copilot 的功能

所有普遍可用的 Copilot 功能都与此强制措施兼容。 功能的可用性在策略控制下 Copilot 可见，请参阅 [管理企业中 GitHub Copilot 的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies)。

正式发布时，符合标准的模型替代方案支持达到正式发布阶段的预览功能。

## 定价更改

Copilot 在启用此强制执行的情况下处理的请求，会使 AI credits 消耗增加 10%。 这反映了模型提供商为区域和合规性认证的终结点收取的额外基础结构成本。

例如，如果某次交互通常会消耗 100 AI credits，那么在启用此强制措施后，同样的交互将消耗 110 AI credits。 此定价适用于所有提供商的所有符合要求的模型请求。

请参阅“[组织和企业的基于使用情况的计费](/zh/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing)”。

## 策略控件

要启用此策略，请使用企业 Copilot 策略“功能”部分中的**将 Copilot 限制为 FedRAMP 模型**策略。 此策略默认处于禁用状态，启用此策略会影响请求的 Copilot 定价。

有关查找策略页的说明，请参阅 [管理企业中 GitHub Copilot 的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies)。