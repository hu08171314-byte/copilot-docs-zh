# GitHub Copilot中的模型

了解 GitHub Copilot 中 AI 模型的类型和可用性。

## 关于  中的模型

GitHub Copilot 支持一系列 AI 模型。 不同的模型具有不同的优势。 例如，有些优先考虑低延迟，而另一些则针对复杂推理或大上下文窗口进行了优化。 有关支持模型的完整列表，请参阅 [GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models)。

根据所使用的图面、计划以及组织或企业设置的任何策略 **，你通常** 可以选择处理请求的模型，或 **让你 auto model selection 选择** 一个模型。 模型选择会影响结果的速度、成本和质量，因此了解选项有助于充分利用每个功能。

此外，Copilot还具有在后台自动运行的实用工具模型，以及Copilot BusinessCopilot Enterprise用于扩展稳定性的基本和长期支持（LTS）模型。

## 模型选择

使用Copilot时，无论是在GitHub、Copilot CLI、GitHub Copilot app还是受支持的 IDE 中，你都可以选择最适合自己任务的模型。 有关哪些模型适合常见任务（例如通用编程、大规模重构或文档撰写）的指导，请参阅 [AI 模型比较](/zh/copilot/reference/ai-models/model-comparison)。

### 什么决定了你可以使用哪些模型

你看到的 Copilot 模型取决于几个因素：

* **你的计划。** 某些模型适用于所有计划，而其他模型（如高级模型）需要付费计划。 请参阅“[GitHub Copilot计划](/zh/copilot/get-started/plans)”。
* **你正在使用的 Copilot 界面或客户端。** 并非每个模型在每个 IDE、GitHub、Copilot CLI 或 GitHub Copilot app 中都可用。 请参阅“[GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models#supported-ai-models-per-client)”。
* **管理员策略。** 如果你是组织或企业的一部分，管理员可以启用或禁用特定模型，这会影响你和使用 auto model selection 的内容。 请参阅“[在 GitHub Copilot 中配置对 AI 模型的访问](/zh/copilot/how-tos/copilot-on-github/set-up-copilot/configure-access-to-ai-models)”。
* **模型可用性随时间的变化。** 提供商会定期发布新模型并下线旧模型，因此你可用的具体模型可能会发生变化。 请查看[GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models)以获取当前列表。

## Copilot Fusion

Copilot Fusion 是高级运行时模型路由器和编排器。 它为任务选择模型和执行模式，然后返回单个响应。 请参阅“[关于 GitHub Copilot Fusion](/zh/copilot/concepts/models/copilot-fusion)”。

## 自动模型选择

无需自己跟踪每个模型的优势，可以在模型选取器中选择 **“自动** ”。
Auto model selection 然后，根据任务的复杂性和实时模型可用性将请求路由到适当的支持模型。 请参阅“[关于 GitHub Copilotauto model selection](/zh/copilot/concepts/models/auto-model-selection)”。

## 自带密钥

通过自带密钥（BYOK），你（或企业）可以将自定义模型或提供商托管的模型连接到 Copilot。 可用性取决于所使用的机制和正在使用的客户端。 请参阅“[GitHub Copilot 使用您自己的密钥](/zh/copilot/concepts/models/bring-your-own-key)”。

## 后台功能的实用工具模型

某些 Copilot 功能（如生成提交消息或聊天会话标题）在后台自动工作的小型实用工具模型上运行。 实用工具模型不属于模型选取器，不能直接选择它们。 请参阅“[实用工具模型](/zh/copilot/concepts/models/utility-models)”。

## 基础和长期支持模型

Copilot Business 和 Copilot Enterprise 帐户还可使用另外两个模型名称：

* 没有为帐户启用其他模型时，将自动使用 **基本模型** 。
* **长期支持（LTS）版本**会在预先定义的延长期内获得支持，目前为自其被指定之日起一年。

请参阅“[基础和长期支持 （LTS） 模型](/zh/copilot/concepts/models/fallback-and-lts-models)”。

## 延伸阅读

* [适用于 GitHub Copilot 的 AI 模型](/zh/copilot/reference/ai-models)