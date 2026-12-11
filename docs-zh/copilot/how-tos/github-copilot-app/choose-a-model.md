# 在  中选择模型

在Copilot app中选择要用于任务的大型语言模型。

## Introduction

Copilot 支持一系列 AI 模型。 不同的模型具有不同的优势。 例如，有些优先考虑低延迟，而另一些则针对复杂推理或大上下文窗口进行了优化。 可以选择认为最适合特定任务需求的模型。

有关模型及其功能的详细信息，请参阅 [GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models) 和 [AI 模型比较](/zh/copilot/reference/ai-models/model-comparison)。 可用的模型取决于 Copilot 计划和企业或组织设置。

## 标识当前选定的模型

当前所选模型的详细信息显示在提示框下方。

若要查看用于完成响应的模型，请将鼠标悬停在响应上方，直到信息图标 （<span style="vertical-align: 2px"><svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-info" aria-label="the info icon" role="img"><path d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8Zm8-6.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13ZM6.5 7.75A.75.75 0 0 1 7.25 7h1a.75.75 0 0 1 .75.75v2.75h.25a.75.75 0 0 1 0 1.5h-2a.75.75 0 0 1 0-1.5h.25v-2h-.25a.75.75 0 0 1-.75-.75ZM8 6a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z"></path></svg></span>） 显示在响应下方。 将鼠标悬停在信息图标上以查看模型详细信息。 如果在处理任务期间使用了多个模型，则信息框会显示主代理使用的模型，而不显示任何已使用的子代理所用的模型。

## 选择模型

可以选择在会话期间任意时刻要使用的模型。 如果 Copilot 当前处于空闲状态或当前轮次完成，则选择将立即生效。 除非再次更改该模型，否则该模型将继续用于会话的其余部分。 你的选择将成为将来会话的默认模型，但其他现有会话中使用的模型不会受到影响。

如果已安装本地模型，则仅当当前在本地会话中时，这些模型才可用。 请参阅“[将 LLM 模型添加到 GitHub Copilot 应用](/zh/copilot/how-tos/github-copilot-app/add-llm-models)”。

1. 单击当前模型选项，显示在提示框下方。
2. 要使用 Copilot Fusion：
   1. 将 **Copilot Fusion** 开关切换到打开位置。
   2. 选择强度级别：

      ***

Fusion Standard
\*\* – 优先选择适合日常编码的通用模型。
\* \*\*
Fusion High
\*\* – 优先考虑能力强的模型，以便执行具有挑战性的任务和进行更深层次的推理。
\* \*\*
Fusion Max
\*\* – 优先考虑最有能力的模型，以应对最苛刻的任务和复杂推理响应时间。

1. 单击对话框外部将其关闭。

选择该 **Copilot Fusion** 选项时， Copilot 分析每个任务并选择一个模型来完成它，并在需要时通过执行模式协调多个模型。 有关详细信息，请参阅“[关于 GitHub Copilot Fusion](/zh/copilot/concepts/models/copilot-fusion)”。

1. 若要选择特定模型，请执行以下操作：
   1. 将 **Copilot Fusion** 开关切换到关闭位置。

   2. 将鼠标悬停在对话框中的当前模型选择上，然后单击以从显示的列表中选择其他模型。

   3. 根据所选的模型，可能会提供努力程度和上下文窗口大小的其他选项。

      根据需求选择适当的选项。

   4. 单击对话框外部将其关闭。

## 延伸阅读

* [GitHub Copilot中的模型](/zh/copilot/concepts/models/overview)
* [将 LLM 模型添加到 GitHub Copilot 应用](/zh/copilot/how-tos/github-copilot-app/add-llm-models)