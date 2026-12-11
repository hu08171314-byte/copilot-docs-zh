# 在 GitHub Copilot 中配置对 AI 模型的访问

控制你的组织或企业可以通过 Copilot 使用哪些 AI 模型。

对 GitHub Copilot 模型的访问取决于：

* 你的 Copilot 计划。
* 使用的客户端（例如，GitHub.comVisual Studio Code或 JetBrains IDE）。
* 组织或企业是否限制访问特定模型。

有关可用 AI 模型的列表，请参阅 [GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models)。 有关 Copilot Chat 如何为不同 AI 模型提供服务的信息，请参阅 [GitHub Copilot 的模型托管](/zh/copilot/reference/ai-models/model-hosting)。

## 个人套餐设置

对于单个 Copilot 计划，可以直接在内部 Copilot 使用 AI 模型，而无需配置访问或管理策略。
Copilot Free 并且 Copilot Student 只能访问 auto model selection。

> [!NOTE]
> 可用的模型取决于你的计划。 请参阅“[GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models#supported-ai-models-per-copilot-plan)”。

## 组织和企业计划设置

作为企业或组织所有者，你可以启用或禁用对具有 Copilot Enterprise 或 Copilot Business 席位的成员的 AI 模型的访问权限。 请参阅“[管理企业中模型的可用性](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-availability-of-default-models)”或“[管理组织中模型的可用性](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-default-models)”。

映像生成使用专用映像生成模型，可在同一模型策略中管理该模型。 若要关闭成员的图像生成，请禁用此模型。 请参阅“[关于 GitHub Copilot 中的图像生成](/zh/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/image-generation)”。

## 自定义模型

使用自己的密钥（BYOK）允许你将 Copilot 与你或你的组织配置的兼容模型配合使用。

可通过两种方式配置对其他模型的访问：

* 用户可以在受支持的 Copilot 客户端中为自己配置其他模型。
* 具有必要权限的企业所有者和组织所有者可以通过 Copilot 的 GitHub API 向其企业或组织中符合条件的用户提供其他模型。

访问其他本地托管模型或云托管模型的能力取决于所使用的 Copilot 界面以及用于添加模型的配置方法。 例如，用户配置的 BYOK Copilot CLI 可以连接到兼容的云托管服务，或连接到在您的计算机或网络上运行的模型服务器。

有关详细信息，请参阅“[GitHub Copilot 使用您自己的密钥](/zh/copilot/concepts/models/bring-your-own-key)”。

Windows用户还可以直接从Copilot CLI、MAI Code 1.1 Flash或Visual Studio Code将Copilot app模型添加到其本地计算机中，前提是其计算机满足所需的系统资源。 请参阅 [将 LLM 模型添加到 GitHub Copilot 应用](/zh/copilot/how-tos/github-copilot-app/add-llm-models#installing-a-local-model-from-the-model-picker)、[将 LLM 模型添加到 GitHub Copilot CLI](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-llm-models#installing-a-local-model-from-the-model-picker)和[VS Code 中的 AI 语言模型](https://code.visualstudio.com/docs/agent-customization/language-models#_use-on-device-models)。