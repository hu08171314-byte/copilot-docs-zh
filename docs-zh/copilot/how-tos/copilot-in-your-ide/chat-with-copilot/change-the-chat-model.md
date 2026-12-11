# 更改 GitHub Copilot 对话助手 的 AI 模型

了解如何为 Copilot Chat 在不同模型之间切换。

从一系列模型中进行选择，每个模型都有其自己的特定优势。 你可能有一个自己喜欢使用的模型，或者你可能更喜欢使用特定模型来询问特定主题。

若要查看每个客户端的可用模型，请参阅 [GitHub Copilot中支持的 AI 模型](/zh/copilot/reference/ai-models/supported-models#supported-ai-models-per-client)。

> [!NOTE] 您可用的模型取决于您的 Copilot 方案以及您在何处使用 Copilot，例如在 GitHub.com 或 IDE 中。 不同的模型根据其令牌定价以不同的费率使用 AI credits 。 有关详细信息，请参阅 [GitHub Copilot 的模型和定价](/zh/copilot/reference/copilot-billing/models-and-pricing)。

Copilot 允许你在聊天期间更改模型，并让备用模型用于生成对提示的响应。

如果你是通过Copilot ChatCopilot Business或，则你的组织必须允许成员切换到其他模型。 请参阅 [管理组织中GitHub Copilot的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies)。

更改所使用的 Copilot Chat 模型不会影响用于 Copilot 内联建议的模型。 请参阅“[更改适用于 GitHub Copilot 内联建议的 AI 模型](/zh/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/change-the-completion-model)”。

<div class="ghd-tool vscode">

## 更改 AI 模型

这些说明适用于 Visual Studio Code. 有关不同客户端的说明，请单击此页面顶部的相应选项卡。

> [!NOTE]
>
> * 如果使用 Copilot Extensions，它们可能会替代所选的模型。
> * 模型的实验性预发布版本可能无法与所有筛选器正确交互，包括用于阻止匹配公共代码建议的设置（请参阅“[以个人订阅者身份管理 GitHub Copilot 策略](/zh/copilot/how-tos/manage-your-account/manage-policies#enabling-or-disabling-suggestions-matching-public-code)”）。

1. 单击标题栏中的Visual Studio Code聊天图标打开Copilot Chat。
2. 在聊天视图底部，选择 **“CURRENT-MODEL**<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-chevron-down" aria-label="chevron-down" role="img"><path d="M12.78 5.22a.749.749 0 0 1 0 1.06l-4.25 4.25a.749.749 0 0 1-1.06 0L3.22 6.28a.749.749 0 1 1 1.06-1.06L8 8.939l3.72-3.719a.749.749 0 0 1 1.06 0Z"></path></svg>”下拉菜单，然后单击所选的 AI 模型。

> [!NOTE]
> 如果选择**Copilot Fusion**，然后选择努力程度，Copilot Fusion 将基于任务选择最佳模型和执行模式。 请参阅“[关于 GitHub Copilot Fusion](/zh/copilot/concepts/models/copilot-fusion)”。

## 添加更多模型

你可以扩展可用于为 Copilot Chat 提供支持的模型选项。 可添加来自以下来源的模型：

* **模型提供商**，例如 Anthropic、Gemini、OpenAI 等。
* **适用于 Visual Studio Code 的 AI 工具包。**

> [!NOTE]
> VS Code 中使用 AI 工具包的说明位于 公开预览 中，并可能随时变更。

### 先决条件

* 根据所选的提供程序或模型，您可能需要提供来自该提供程序的 API 密钥或模型 ID，或者提供 GitHub personal access token 个人访问令牌（PAT）。
* 若要从 AI 工具包 Visual Studio Code中添加模型，必须 <a href="vscode:extension/ms-windows-ai-studio.windows-ai-studio?ref_product=copilot&ref_type=engagement&ref_style=text">安装 AI 工具包扩展</a>。
* 如果您使用的是 Copilot Business 或 Copilot Enterprise 计划，并且想在受支持的 IDE 中使用第三方模型，则必须启用 **在选定 IDE 中自带语言模型密钥** 政策。 有关详细信息，请参阅“[管理组织中GitHub Copilot的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies)”或“[管理企业中 GitHub Copilot 的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies)”。

### 添加模型

1. 在Copilot聊天视图中，单击 **“CURRENT-MODEL**<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-chevron-down" aria-label="chevron-down" role="img"><path d="M12.78 5.22a.749.749 0 0 1 0 1.06l-4.25 4.25a.749.749 0 0 1-1.06 0L3.22 6.28a.749.749 0 1 1 1.06-1.06L8 8.939l3.72-3.719a.749.749 0 0 1 1.06 0Z"></path></svg>”下拉菜单。

2. 单击“Manage Models”\*\*\*\*。

   ![“Manage Models”选项（用深橙色轮廓突出显示）的屏幕截图。](/assets/images/help/copilot/vsc-manage-models-option.png)

   提供商列表将显示。

   如果你已安装 AI 工具包，系统还会列出通过 AI 工具包添加的其他提供商。

   ![“Manage Language Models”列表的屏幕截图。](/assets/images/help/copilot/vsc-manage-models-list.png)

3. 选择你想添加模型的提供商。

4. 根据所选的提供程序，系统可能会提示输入 GitHub PAT、提供程序的 API 密钥或特定模型的模型 ID。

   输入所需信息，然后按“Enter”<kbd></kbd>。

   系统显示可用模型的列表。

5. 选择要添加的模型，然后单击“OK”\*\*\*\*。

你选择的模型现在出现在聊天视图的模型选取器中。

如果通过 AI 工具包添加了来自提供商的模型，则系统会在你首次使用时，提示你下载该模型。 还可能会提示你在供应商处进行身份验证。

</div>

<div class="ghd-tool visualstudio">

## 更改 AI 模型

这些说明适用于 Visual Studio. 有关不同客户端的说明，请单击此页面顶部的相应选项卡。

若要使用多模型 Copilot Chat，必须使用 Visual Studio 2022 版本 17.12 或更高版本。
[
Visual Studio请参阅下载页](https://visualstudio.microsoft.com/downloads/)。

> [!NOTE]
>
> * 如果使用 Copilot Extensions，它们可能会替代所选的模型。
> * 模型的实验性预发布版本可能无法与所有筛选器正确交互，包括用于阻止匹配公共代码建议的设置（请参阅“[以个人订阅者身份管理 GitHub Copilot 策略](/zh/copilot/how-tos/manage-your-account/manage-policies#enabling-or-disabling-suggestions-matching-public-code)”）。

1. 在Visual Studio菜单栏中，单击“**视图**”，然后单击**GitHub Copilot Chat**。
2. 在聊天视图的右下角，选择 **“CURRENT-MODEL**<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-triangle-down" aria-label="triangle-down" role="img"><path d="m4.427 7.427 3.396 3.396a.25.25 0 0 0 .354 0l3.396-3.396A.25.25 0 0 0 11.396 7H4.604a.25.25 0 0 0-.177.427Z"></path></svg>”下拉菜单，然后单击所选的 AI 模型。

> [!NOTE]
> 如果选择“ **自动**”， auto model selection 将根据任务选择最佳模型。 请参阅“[关于 GitHub Copilotauto model selection](/zh/copilot/concepts/models/auto-model-selection)”。

</div>

<div class="ghd-tool jetbrains">

## 更改 AI 模型

这些说明适用于 JetBrains IDE。 有关不同客户端的说明，请单击此页面顶部的相应选项卡。

> [!NOTE]
>
> * 如果使用 Copilot Extensions，它们可能会替代所选的模型。
> * 模型的实验性预发布版本可能无法与所有筛选器正确交互，包括用于阻止匹配公共代码建议的设置（请参阅“[以个人订阅者身份管理 GitHub Copilot 策略](/zh/copilot/how-tos/manage-your-account/manage-policies#enabling-or-disabling-suggestions-matching-public-code)”）。

对于支持可配置推理投入程度的推理模型，您可以控制模型对每个请求投入多少推理。

1. 单击状态栏中的 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>** 图标。
2. 在弹出菜单中，单击“ **打开 GitHub Copilot Chat**”。
3. 在聊天视图的右下角，从**CURRENT-MODEL** <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-chevron-down" aria-label="chevron-down" role="img"><path d="M12.78 5.22a.749.749 0 0 1 0 1.06l-4.25 4.25a.749.749 0 0 1-1.06 0L3.22 6.28a.749.749 0 1 1 1.06-1.06L8 8.939l3.72-3.719a.749.749 0 0 1 1.06 0Z"></path></svg> 下拉菜单中选择你偏好的 AI 模型。
4. （可选）将鼠标悬停在支持可配置思维工作的推理模型上。
   1. 在 **“思维努力** ”子菜单中，选择一个工作级别。 非推理模型不显示 **思考强度** 子菜单。

> [!NOTE]
> 如果选择**Copilot Fusion**，然后选择努力程度，Copilot Fusion 将基于任务选择最佳模型和执行模式。 请参阅“[关于 GitHub Copilot Fusion](/zh/copilot/concepts/models/copilot-fusion)”。

> [!TIP]
> 在 Jetbrains Air 中用作 Copilot 代理时，模型选择也可用。 有关详细信息，请参阅“[IDE 中的GitHub Copilot](/zh/copilot/concepts/copilot-surfaces/copilot-in-ides)”。

</div>

<div class="ghd-tool eclipse">

## 更改 AI 模型

这些说明适用于 Eclipse IDE。 有关不同客户端的说明，请单击此页面顶部的相应选项卡。

> [!NOTE]
>
> * 如果使用 Copilot Extensions，它们可能会替代所选的模型。
> * 模型的实验性预发布版本可能无法与所有筛选器正确交互，包括用于阻止匹配公共代码建议的设置（请参阅“[以个人订阅者身份管理 GitHub Copilot 策略](/zh/copilot/how-tos/manage-your-account/manage-policies#enabling-or-disabling-suggestions-matching-public-code)”）。

1. 单击状态栏中的 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>** 图标。
2. 在弹出菜单中，单击“Open Chat”\*\*\*\*。
3. 在聊天面板的右下角，单击当前选定的 AI 模型，然后从弹出菜单中选择一个备用模型。

> [!NOTE]
> 如果选择“ **自动**”， auto model selection 将根据任务选择最佳模型。 请参阅“[关于 GitHub Copilotauto model selection](/zh/copilot/concepts/models/auto-model-selection)”。

</div>

<div class="ghd-tool xcode">

## 更改 AI 模型

这些说明适用于 Xcode。 有关不同客户端的说明，请单击此页面顶部的相应选项卡。

若要使用多模型 Copilot Chat，必须安装 GitHub Copilot Xcode 扩展。 请参阅“[在环境中安装 GitHub Copilot 扩展](/zh/copilot/how-tos/copilot-in-your-ide/set-up-copilot/install-copilot-extension)”。

> [!NOTE]
>
> * 如果使用 Copilot Extensions，它们可能会替代所选的模型。
> * 模型的实验性预发布版本可能无法与所有筛选器正确交互，包括用于阻止匹配公共代码建议的设置（请参阅“[以个人订阅者身份管理 GitHub Copilot 策略](/zh/copilot/how-tos/manage-your-account/manage-policies#enabling-or-disabling-suggestions-matching-public-code)”）。

1. 若要打开聊天视图，请在菜单栏中单击**编辑器**，然后单击\*\*<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>Copilot\*\*，然后单击**打开聊天**。
   Copilot Chat 在新窗口中打开。
2. 在聊天视图的右下角，选择 **“CURRENT-MODEL**<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-triangle-down" aria-label="triangle-down" role="img"><path d="m4.427 7.427 3.396 3.396a.25.25 0 0 0 .354 0l3.396-3.396A.25.25 0 0 0 11.396 7H4.604a.25.25 0 0 0-.177.427Z"></path></svg>”下拉菜单，然后单击所选的 AI 模型。

> [!NOTE]
> 如果选择“ **自动**”， auto model selection 将根据任务选择最佳模型。 请参阅“[关于 GitHub Copilotauto model selection](/zh/copilot/concepts/models/auto-model-selection)”。

</div>

## 延伸阅读

* [更改适用于 GitHub Copilot 内联建议的 AI 模型](/zh/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/change-the-completion-model)
* [AI 模型比较](/zh/copilot/reference/ai-models/model-comparison)

<div class="ghd-tool vscode">

* 文档中 [VS Code 中的](https://code.visualstudio.com/docs/copilot/language-models#_bring-your-own-language-model-key)Visual Studio Code AI 语言模型。

</div>