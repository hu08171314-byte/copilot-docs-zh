# 关于 GitHub Copilotauto model selection

自动为每个任务选择最佳模型。

## 概述

Copilot auto model selection 不仅仅是一个模型选择器，还是一个智能系统，能够提供高质量的结果、更高的可靠性，并且在模型格局快速演变的过程中让你少做一个决策。

通过在模型选取器中选择Copilot auto model selection来使用\*\*\*\*。 如果在选取器中看到 **Copilot Fusion**，而不是 **“自动”**，则表示 Copilot Fusion 在您的 Copilot 图面上可用。 请参阅“[关于 GitHub Copilot Fusion](/zh/copilot/concepts/models/copilot-fusion)”。

## Auto model selection 可用性

Auto model selection 可在以下界面中使用：

* Copilot in the cloud
* 在 Copilot Free、Copilot cloud agent 和 Copilot Chat 上的 GitHub.com
* GitHub Copilot Chat in GitHub Mobile
* Eclipse
* Xcode
* Visual Studio

## 使用 auto model selection 可享折扣

如果你使用的是付费Copilot计划，则在Copilot Chat或Copilot cloud agent中使用auto model selection时，模型成本可享受 10% 折扣。

### 带任务优化的自动模式

> [!NOTE]
> Auto model selection具有任务优化功能，已在GitHub网站的Copilot Chat正式发布。

Auto model selection 结合任务优化，融合了两个系统，可提供高质量结果和更高的可靠性。 一个系统跟踪实时系统运行状况和可用性，而另一个系统则评估任务复杂性。 将这些任务组合在一起， auto model selection 将任务路由到最佳模型。

路由会在自然的缓存边界处以及对话复杂度出现较大变化时进行，以避免产生无法带来质量提升的额外缓存相关成本。

这有助于从 Copilot 中获取更多价值，因为它将每个任务与可以最高效地解决它的模型匹配。 这意味着，为真正需要它的问题保留更高的成本推理模型，同时将直接任务路由到更快、低成本的模型，这些模型仍可提供出色的结果。

使用 auto model selection 的好处包括：

* 将每个任务与可以最有效地解决它的模型匹配。
* 基于实时系统运行状况和可用性的模型选择。
* 语言无关性：路由决策取决于你想要执行什么操作，而不是你使用什么语言提问。
* 由于智能任务路由，提高了成本效益。

### 用于 auto model selection 的层级选项

有三个层可用。 使用这些层级可调整 auto model selection 针对每个提示优先路由模型的方式。

| 层          | Priority   | 典型用法          |
| ---------- | ---------- | ------------- |
| \*\*\*\*效率 | Cost       | 非常适合快速、简单的任务。 |
| **平衡**     | 平衡成本、质量和延迟 | 非常适合日常工作。     |
| **智能**     | Quality    | 专为复杂任务打造。     |

使用分层后，auto model selection 仍会考虑每个任务的提示。 每个层中仍提供相同的模型，但分层路由会更改为每个任务选择首选模型的方式。  每个层的示例：

* **效率**：所有提示都路由到任务最经济高效且功能适当的模型。
* **平衡**：对于每个提示，通过考虑成本、质量和延迟来选择模型，以提供符合每个提示复杂性的成本效益和高效性能。
* **智能**：系统会评估提示，以确定哪个模型能提供最高质量的响应。 简单的提示仍可路由到较小的模型，而复杂的提示将路由到该任务最有能力的模型。

用量仍将按照系统自动选择的模型计费，与所属层级无关；同时，付费套餐用户仍可享受 10% 折扣。 请参阅 [自动模型选择折扣](#discount-for-using-auto-model-selection)。

## 策略和模型可用性

当你选择 **“自动”** 时，auto model selection会从受支持的模型中进行选择，具体取决于你的策略和订阅类型。 可用模型可能会随时间而变化。 请参阅“[GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models#supported-ai-models-in-auto-model-selection)”。

Auto model selection
**不包括** 以下模型：

* 计划中不可用的模型。
* 由管理员策略排除的模型。 请参阅“[在 GitHub Copilot 中配置对 AI 模型的访问](/zh/copilot/how-tos/copilot-on-github/set-up-copilot/configure-access-to-ai-models)”。
* 受政策限制的模型（仅限数据驻留或符合 FedRAMP 标准的模型）不支持 Copilot。
* 被限制 [评估模型](/zh/copilot/reference/ai-models/supported-models#evaluation-models) 的策略排除的模型。
* 你或贵企业或组织的管理员已在本地网络或本地计算机上安装的模型，并已添加到 Copilot 以便在模型选取器中进行选择。

## 在 auto model selection 中禁用评估模型

Auto model selection 可能会向使用 Copilot 个人计划的用户提供评估模型。 个人可以随时禁用使用这些模型。 请参阅“[GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models#evaluation-models)”。