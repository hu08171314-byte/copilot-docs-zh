# 在IDE中使用subagents

将一个自包含的子任务委托给单独的代理，由其在自己的上下文中运行，并将结果反馈到你的主聊天会话中。

## 介绍

可以使用 subagents 将任务委托给聊天会话中具有其自己的上下文窗口的独立代理。 subagent 独立运行，无需等待用户反馈，并且将最终结果返回给主聊天会话。

Subagents 最适合以下情况：

* 你想要委托复杂的多步骤任务，如研究或分析，而不会中断主会话。
* 你需要处理大量的信息或多个文档，这些文档会混乱主上下文窗口。
* 你希望在不将上下文混合在一起的情况下独立探索不同的方法或透视。

Subagents 使用与主会话相同的工具和 AI 模型，但它们无法创建其他 subagents。

Subagents 可在 Visual Studio Code、JetBrains 各 IDE、Xcode 和 Eclipse 中使用。 它们目前在 Visual Studio 中不可用。 启用和调用它们的步骤因编辑器而异，因此请单击上面的选项卡以获取 IDE 的说明。

有关从中委托的代理会话 subagents ，请参阅 [在 IDE 中使用代理模式](/zh/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode)。

<!-- --------------------- -->

<!-- VS Code -->

<!-- --------------------- -->

<div class="ghd-tool vscode">

## 启用 subagents

1. 在 Copilot Chat 窗口中，单击工具图标。
2. `runSubagent` 启用该工具。

如果使用自定义提示文件或custom agents，请确保在`runSubagent`的 frontmatter 属性中指定`tools`工具。 请参阅[](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/create-custom-agents#configuring-an-agent-profile)中的[AUTOTITLE](https://code.visualstudio.com/docs/copilot/customization/prompt-files)，以及Visual Studio Code。

## 调用 subagents

Subagents 可以以不同的方式进行调用：

* **自动委派**。 Copilot 将分析您的请求说明、配置的 custom agents 的说明字段，以及当前上下文和可用工具，以便自动选择一个 subagent。 例如，此提示会自动将任务委托给 **重构专家** custom agent：

  ```text
  Suggest ways to refactor this legacy code.
  ```

* **直接调用**。 可以在提示中直接调用 subagent：

  ```text
  Use the testing subagent to write unit tests for the authentication module.
  ```

* **调用 #runSubagent 工具。**

  ```text
  Evaluate the #file:databaseSchema using #runSubagent and generate an optimized data-migration plan.
  ```

subagent完成任务后，其结果会显示在主聊天会话中，并准备好跟进问题或后续步骤。

## 延伸阅读

* [在 IDE 中使用代理模式](/zh/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode)
* [Copilot自定义备忘单](/zh/copilot/reference/customization-cheat-sheet)

</div>

<!-- --------------------- -->

<!-- JetBrains -->

<!-- --------------------- -->

<div class="ghd-tool jetbrains">

若要使用 subagents，**必须在环境中配置 custom agents**。 请参阅“[在 IDE 中使用自定义代理](/zh/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-custom-agents)”。

## 启用 subagents

1. 在菜单栏中单击 **“工具**”，然后单击“**GitHub Copilot\*\*\*\*编辑设置**”。
2. 在弹出菜单中，单击“ **聊天**”，然后单击“ **启用 Subagent** ”复选框。

## 调用 subagents

Subagents 可以以不同的方式进行调用：

* **自动委派**。 Copilot 将分析您的请求说明、配置的 custom agents 的说明字段，以及当前上下文和可用工具，以便自动选择一个 subagent。 例如，此提示会自动将任务委托给 **重构专家** custom agent：

  ```text
  Suggest ways to refactor this legacy code.
  ```

* **直接调用**。 可以在提示中直接调用 subagent：

  ```text
  Use the testing subagent to write unit tests for the authentication module.
  ```

subagent完成任务后，其结果会显示在主聊天会话中，并准备好跟进问题或后续步骤。

## 延伸阅读

* [在 IDE 中使用代理模式](/zh/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode)
* [Copilot自定义备忘单](/zh/copilot/reference/customization-cheat-sheet)

</div>

<!-- --------------------- -->

<!-- Xcode -->

<!-- --------------------- -->

<div class="ghd-tool xcode">

若要使用 subagents，**必须在环境中配置 custom agents**。 请参阅“[在 IDE 中使用自定义代理](/zh/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-custom-agents)”。

## 启用 subagents

1. 在菜单栏中单击**Editor**，然后单击**GitHub Copilot** 然后**打开 GitHub Copilot for Xcode 设置**。
2. 在聊天面板中单击“ **高级** ”，然后在 **“聊天设置”** 下单击“ **启用 Subagents** ”开关。

## 调用 subagents

Subagents 可以以不同的方式进行调用：

* **自动委派**。 Copilot 将分析您的请求说明、配置的 custom agents 的说明字段，以及当前上下文和可用工具，以便自动选择一个 subagent。 例如，此提示会自动将任务委托给 **重构专家** custom agent：

  ```text
  Suggest ways to refactor this legacy code.
  ```

* **直接调用**。 可以在提示中直接调用 subagent：

  ```text
  Use the testing subagent to write unit tests for the authentication module.
  ```

subagent完成任务后，其结果会显示在主聊天会话中，并准备好跟进问题或后续步骤。

## 延伸阅读

* [在 IDE 中使用代理模式](/zh/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode)
* [Copilot自定义备忘单](/zh/copilot/reference/customization-cheat-sheet)

</div>

<!-- --------------------- -->

<!-- Eclipse -->

<!-- --------------------- -->

<div class="ghd-tool eclipse">

若要使用 subagents，**必须在环境中配置 custom agents**。 请参阅“[在 IDE 中使用自定义代理](/zh/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-custom-agents)”。

## 启用 subagents

1. 单击状态栏中的 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>** 图标。
2. 在弹出菜单中，单击“ **编辑首选项**”。
3. 在 **“聊天**”下，单击“ **启用子代理** ”复选框。

## 调用 subagents

Subagents 可以以不同的方式进行调用：

* **自动委派**。 Copilot 将分析您的请求说明、配置的 custom agents 的说明字段，以及当前上下文和可用工具，以便自动选择一个 subagent。 例如，此提示会自动将任务委托给 **重构专家** custom agent：

  ```text
  Suggest ways to refactor this legacy code.
  ```

* **直接调用**。 可以在提示中直接调用 subagent：

  ```text
  Use the testing subagent to write unit tests for the authentication module.
  ```

subagent完成任务后，其结果会显示在主聊天会话中，并准备好跟进问题或后续步骤。

## 延伸阅读

* [在 IDE 中使用代理模式](/zh/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode)
* [Copilot自定义备忘单](/zh/copilot/reference/customization-cheat-sheet)

</div>