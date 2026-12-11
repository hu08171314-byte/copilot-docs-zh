# 更改 GitHub Copilot 云代理的 AI 模型

在受支持的入口点中，使用 Copilot cloud agent 启动任务时，可以选择所使用的模型；对于受支持的模型，还可以选择推理级别。

> [!NOTE]
> 如需查看 Copilot cloud agent 的概述，请参阅 [GitHub.com 和 GitHub Mobile 上的GitHub Copilot](/zh/copilot/concepts/copilot-surfaces/copilot-on-github)。

## 介绍

在支持的入口点中，可以选择所使用的 Copilot cloud agent模型。

你可能会发现不同的模型性能更好，或提供更有用的响应，具体取决于你提供 Copilot的任务类型。

> [!NOTE]
> 仅在以下情况下，才支持为 Copilot cloud agent 选择模型：在 `@copilot` 上将问题分配给 GitHub.com 时，在 GitHub.com 上的拉取请求评论中提及 Copilot 时，从 agents 选项卡、agents 面板、GitHub Mobile、Raycast 启动器，或 Slack 或 Microsoft Teams 集成中启动任务时。 如果模型选取器不可用，则将自动使用“自动”。 请参阅“[启动GitHub Copilot会话](/zh/copilot/how-tos/use-copilot-agents/cloud-agent/start-copilot-sessions)”。

## 支持的模型

当前，下列选项可用：

* 自动 \* Claude Opus 5.5
* Claude Sonnet 5.5
* Claude Haiku 4.5
* Claude Haiku 5.5
* Gemini 3.8 Flash
* Gemini 4 Argon
* Gemini 4 Carbon
* Gemini 4 Hydrogen
* Gemini 4 Neon
* GPT-5.6 Luna
* GPT-5.6 Sol
* GPT-6 Astra
* GPT-6 Luna
* GPT-6 Sol
* GPT-6.1 Sol
* GPT-6.1 Terra
* GPT-6.2 Astra
* GPT-6.2 Sol
* Grok 4.5
* Grok 4.6
* Grok 4.7
* MAI Code 1.1 Flash
* MAI Code 2
* MAI Code 2 Flash

> [!NOTE]
> 如果选择“ **自动**”， auto model selection 将根据任务选择最佳模型。 请参阅“[关于 GitHub Copilotauto model selection](/zh/copilot/concepts/models/auto-model-selection)”。

## 推理级别

某些模型支持可配置的推理级别，这些级别控制模型在响应之前花费的推理时间和精力。 较高的推理级别可以提高对复杂任务的响应质量，但可能需要更长的时间并使用更多 AI credits。

如果选择支持可配置推理的模型，将显示第二个下拉菜单，以便你可以选择要用于该任务的推理级别 Copilot cloud agent 。 有关哪些模型支持可配置推理的详细信息，请参阅 [GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models#models-with-extended-capabilities)。