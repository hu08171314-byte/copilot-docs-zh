# 了解新功能和模型

随时了解 GitHub Copilot 功能和模型，并就为企业启用这些功能做出自信的决定。

GitHub Copilot 正在迅速发展，新功能和模型会定期发布。 如果你是企业管理员，请保持知情状态，帮助你对启用哪些功能、何时采用这些功能以及如何管理整个组织的风险做出自信的决定。

本文提供有关导航 Copilot 布局、了解不同类型的功能和模型以及准备即将进行的更改的指导。

## 随时了解 Copilot 的更改

可以使用 GitHub Docs 和 the GitHub Blog 跟踪新版本。

### 了解新功能Copilot

若要了解新功能 Copilot ，建议监视以下两个位置：

* **Copilot 博客更新**：有关Copilot的更多新闻和更新，请参阅[Copilot博客](https://github.blog/ai-and-ml/github-copilot/)。
* **更新日志**：有关新发布及更新功能的公告，请关注[Copilot更新日志](https://github.blog/changelog/?label=copilot)。

Copilot的功能和支持功能分为四类：

<div class="ghd-tool rowheaders">

| 类型                             | 说明                                                                                                                                 | Examples                                            | 注意事项                                  |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- | ------------------------------------- |
| 辅助                             | 响应提示并提供建议，但在进行更改之前需要人工评审。                                                                                                          | 内联建议 Copilot Chat 和 Copilot pull request summaries。 | 所有更改都需要用户批准。                          |
| 智能体式                           | 代表用户自主研究、规划和进行更改。                                                                                                                  |                                                     |                                       |
| Copilot cloud agent，第三方代理。     | 可以自主工作，但可以使用内置保护。                                                                                                                  |                                                     |                                       |
| 自定义                            | 添加上下文、说明、工具、技能和代理，以定制响应和工作原理 Copilot 。                                                                                             | 自定义说明、提示文件、 Copilot SpacesMCP 服务器、代理技能、自定义代理。       | 支持和配置因功能和图面而异。 组织和企业策略可以控制对某些自定义项的访问。 |
| 外部 AI 代理、模型和工具                 | 外部编码代理、模型和工具（包括来自其他提供商的 MCP 服务器）与 Copilot cloud agent 配合，以异步方式完成任务。                                                                |                                                     |                                       |
| Anthropic Claude，OpenAI Codex。 | 与智能体式相同。 查看提供程序的文档，并通过策略来启用。 请参阅“[第三方编码代理](/zh/copilot/concepts/agent-capabilities/about-agents/about-third-party-coding-agents)”。 |                                                     |                                       |

</div>

每个功能都有自己的启用要求和策略设置。 发布新功能时：

1. 查看功能文档以了解其功能。
2. 检查企业和组织级别的可用策略设置。 请参阅“[针对企业和组织的 GitHub Copilot 策略](/zh/copilot/concepts/enterprise/policies)”。
3. 在更广泛推出之前，请考虑选择部分用户进行试点。

### 了解新 Copilot 模型

GitHub Copilot 使用来自不同提供程序的多个 AI 模型为其功能提供支持。 不同的模型具有不同的优势：一些优先处理速度和成本效益，而另一些模型则针对准确性、推理或处理多模式输入（如图像和代码）进行了优化。

用户将有权访问不同的模型，具体取决于他们正在使用的功能以及企业的 Copilot 计划和策略。

可以在以下位置找到有关可用模型和即将推出的模型的信息：

* **支持的模型**：有关可用模型及其功能的完整列表，请参阅 [GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models)。
* **模型比较**：若要并行比较模型功能，请参阅 [AI 模型比较](/zh/copilot/reference/ai-models/model-comparison)。
* **Changelog**：在[Copilot更改日志](https://github.blog/changelog/label/copilot/)中宣布了模型更新。

#### 特殊类别

GitHub 对某些类型的模型进行分类，允许你规划模型转换并设置用户期望。

<div class="ghd-tool rowheaders">

| 模型类型   | 说明                           | 它为何重要                     |
| ------ | ---------------------------- | ------------------------- |
| 实用工具模型 | 一小部分模型，用于支持跨界面的后台 GitHub 功能。 | 企业无法禁用这些模型。 监控这些内容以确保其合规。 |
| 基本模型   | 如果未启用其他模型，则默认模型。             | 在指定后的 60 天内自动启用。          |
| LTS 模型 | 该模型自启用之日起，提供为期一年的支持服务。       | 允许企业围绕稳定模型构建工作流。          |

</div>

有关详细信息，请参阅 [实用工具模型](/zh/copilot/concepts/models/utility-models) 和 [基础和长期支持 （LTS） 模型](/zh/copilot/concepts/models/fallback-and-lts-models)。

### 默认启用

对于采用 Copilot Business 或 Copilot Enterprise 方案的企业，两项独立的策略分别控制未配置的正式版（GA）功能和模型默认是启用还是禁用。

如果启用这些策略，用户将受益于最新的功能和模型，而无需管理员干预。

有关详细信息，请参阅“[关于 Copilot 功能和模型的默认可用性](/zh/copilot/concepts/enterprise/default-availability)”。

## 考虑不同的发布阶段

Copilot 功能和模型在不同的发布阶段中逐步推进。 了解发布阶段有助于确定何时为组织启用功能。 每个阶段对稳定性和支持有不同的期望。

<div class="ghd-tool rowheaders">

| 阶段        | Availability    | 稳定性                  |
| --------- | --------------- | -------------------- |
| 私密预览      | 通过邀请组建的有限客户群。   | 可能会根据反馈显著变化。         |
| 公共预览      | 所有选择加入的符合条件的客户。 | 功能正常，但可能存在局限性或会发生变化。 |
| 正式发布 (GA) | 所有客户。           | 完全支持并推荐用于生产环境。       |

</div>

> [!TIP]
> [GitHub 数据保护协议](https://gh.io/dpa)涵盖了许多预览版功能，这意味着无需违反合规性要求即可对其进行测试。 要获取列表，请参阅 [GitHub DPA-Covered 预览版列表](https://gh.io/dpa-previews)。

预览功能由组织和企业级别的策略设置控制。
**“选择加入预览功能**”策略允许管理员专门启用或禁用网站上的预览功能GitHub。 请参阅 [管理企业中 GitHub Copilot 的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies) 和 [管理组织中GitHub Copilot的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies)。

## 查看有关负责任人工智能的信息

GitHub 致力于负责任的 AI 开发，并为每项 Copilot 功能提供透明度文档。

每个 Copilot 功能都有一篇 **专门的负责任的使用** 文章，用于描述其用途、功能和限制。 请参阅“[负责任地使用GitHub Copilot功能](/zh/copilot/responsible-use)”。