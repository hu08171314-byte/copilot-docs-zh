# 在 IDE 中添加 GitHub Copilot 的存储库自定义说明

创建存储库自定义说明文件，以提供有关 Copilot 如何了解项目以及如何生成、测试和验证其更改的其他上下文。

<!-- START VS CODE TAB -->

<div class="ghd-tool vscode">

本版本的文章适用于在VS Code中使用存储库自定义说明和提示文件。 单击上面的选项卡，获取有关在其他环境中使用自定义说明的说明。

## 介绍

存储库自定义说明允许你为 Copilot 提供特定于存储库的指导和偏好设置。 有关详细信息，请参阅“[GitHub Copilot的自定义说明](/zh/copilot/concepts/prompting-and-context/custom-instructions)”。

## 仓库自定义指令的先决条件

* 必须有自定义指令文件（请参阅以下指令）。

* 必须启用自定义说明。 此功能默认处于启用状态。 请参阅本文后面的[启用或禁用存储库自定义说明](#enabling-or-disabling-repository-custom-instructions)。

## 创建自定义指令

<div class="ghd-tool vscode">

VS Code 支持三种类型的存储库自定义说明。 有关哪些 GitHub Copilot 功能支持这些类型的说明的详细信息，请参阅 [GitHub Copilot的自定义说明](/zh/copilot/concepts/prompting-and-context/custom-instructions#repository-custom-instructions-across-clients-and-surfaces)。

* **全仓库内的自定义指令**，适用于在仓库上下文中发出的所有请求。

  这些在存储库的 `copilot-instructions.md` 目录中的 `.github` 文件中指定。 请参阅[创建全仓库内的自定义指令](#creating-repository-wide-custom-instructions)。

* **特定于路径的自定义指令**，适用于在匹配指定路径的文件上下文中发出的请求。

  这些值在存储库中`NAME.instructions.md`目录内或其下的一个或多个`.github/instructions`文件中指定。 请参阅[创建路径特定的自定义指令](#creating-path-specific-custom-instructions)。

  如果指定的路径与正在处理的文件 Copilot 匹配，并且还存在存储库范围的自定义指令文件，则使用这两个文件中的说明。

* **智能体指令**供 AI 智能体使用。

  你可以创建一个或多个 `AGENTS.md` 文件，存储在仓库内的任意位置。 当 Copilot 工作时，目录树中最近的 `AGENTS.md` 文件将优先。 有关详细信息，请参阅 [agentsmd/agents.md 存储库](https://github.com/agentsmd/agents.md)。

  > [!NOTE]
  > `AGENTS.md`工作区根目录外部的文件支持目前默认处于关闭状态。 有关启用此功能的详细信息，请参阅文档中的[在 VS Code 中使用自定义说明](https://code.visualstudio.com/docs/copilot/customization/custom-instructions#_use-an-agentsmd-file)VS Code。

## 创建全仓库内的自定义指令

1. 在存储库的根目录中，创建名为 `.github/copilot-instructions.md` 的文件。

   如果尚无 `.github` 目录，则创建该目录。

2. 以 Markdown 格式在该文件中添加自然语言说明。

   系统会忽略说明信息间的空格，因此可将信息编写为一个段落，每个段落位于一行上，或用空白行分隔，以保持其可读性。

## 创建路径特定的自定义指令

1. 如果尚无 `.github/instructions` 目录，则创建该目录。

2. （可选）创建用于组织指令文件的子目录 `.github/instructions` 。

3. 创建一个或多个 `NAME.instructions.md` 文件，其中 `NAME` 指示指令的用途。 文件名必须以 `.instructions.md` 结尾。

4. 在文件开头，创建包含 `applyTo` 关键字的前辅文块。 使用 glob 语法指定指令应用于的文件或目录。

   例如：

   ```markdown
   ---
   applyTo: "app/models/**/*.rb"
   ---
   ```

   可以通过用逗号分隔多个模式来指定这些模式。 例如，若要将指令应用于仓库中的所有 TypeScript 文件，可以使用以下前辅文块：

   ```markdown
   ---
   applyTo: "**/*.ts,**/*.tsx"
   ---
   ```

   Glob 示例：

   * `*` - 会匹配当前目录中的所有文件。
   * `**` 或 `**/*` - 均会匹配所有目录中的所有文件。
   * `*.py` - 将匹配当前目录中的所有 `.py` 文件。
   * `**/*.py` - 将以递归方式匹配所有目录中的所有 `.py` 文件。
   * `src/*.py` - 将匹配 `.py` 目录中所有 `src` 文件。 例如，`src/foo.py`和`src/bar.py`但\_不\_`src/foo/bar.py`。
   * `src/**/*.py` - 将以递归方式匹配目录中的所有 `.py` 文件 `src` 。 例如 、 `src/foo.py``src/foo/bar.py`和 `src/foo/bar/baz.py`。
   * ```
               `**/subdir/**/*.py` - 将递归匹配任意深度下任意 `subdir` 目录中的所有 `.py` 文件。 例如，`subdir/foo.py`、`subdir/nested/bar.py`、`parent/subdir/baz.py` 和 `deep/parent/subdir/nested/qux.py`，但不匹配_不_`foo.py`包含 `subdir` 目录的路径。
     ```

5. 或者，为了防止文件被 Copilot cloud agent 或 Copilot code review 使用，将 `excludeAgent` 关键字添加到 frontmatter 区块中。 使用 `"code-review"` 或 `"cloud-agent"`。

   例如，以下文件将仅由 Copilot cloud agent 读取。

   ```markdown
   ---
   applyTo: "**"
   excludeAgent: "code-review"
   ---
   ```

   如果在 front matterblock 中不包括关键字 `excludeAgent`，则 Copilot code review 和 Copilot cloud agent 都将使用您的说明。

6. 使用 Markdown 格式以自然语言添加自定义指令。 系统会忽略说明信息间的空格，因此可将信息编写为一个段落，每个段落位于一行上，或用空白行分隔，以保持其可读性。

</div>

<div class="border rounded-2 p-3">

你是否已成功将自定义指令文件添加到你的仓库中？

<a href="https://docs.github.io/success-test/yes.html" target="_blank" class="btn btn-outline mt-3 mr-3 no-underline">
<span>是</span></a><a href="https://docs.github.io/success-test/no.html" target="_blank" class="btn btn-outline mt-3 mr-3 no-underline"><span>否</span></a>

</div>

## 正在使用的自定义说明

文件（s）中的说明可在保存文件后立即使用 Copilot 。 指令会自动添加到您提交给Copilot的请求中。

自定义说明在“聊天”视图或内联聊天中不可见，但可以通过查看“聊天”视图中的回复引用列表来验证 Copilot 是否正在使用这些说明。 如果将自定义说明添加到发送到模型的提示中，引用信息中会列出文件 `.github/copilot-instructions.md`。 可以单击引用信息来打开该文件。

![展开的“References”列表的屏幕截图，其中用深橙色边框突出显示了“copilot-instructions.md”文件。](/assets/images/help/copilot/custom-instructions-vscode.png)

## 启用或禁用存储库自定义说明

可以选择是否要让 Copilot 使用基于仓库的自定义指令。

### 为 Copilot Chat 启用或禁用自定义指令

默认情况下，Copilot Chat 已启用自定义指令，但你可以随时禁用或重新启用它们。 这适用于你自己的 Copilot Chat 使用，不会影响其他用户。

1. 使用键盘快捷方式 <kbd>Command</kbd>+<kbd>,</kbd> (Mac)/<kbd>Ctrl</kbd>+<kbd>,</kbd> (Linux/Windows) 打开“设置编辑器”。
2. 在搜索框中键入 `instruction file`。
3. 选中或清除“代码生成: 使用说明文件”\*\*\*\* 下的复选框。

### 启用或禁用 Copilot code review 的自定义指令

默认情况下，Copilot code review 已启用自定义说明，但你可以在 GitHub.com 上的仓库设置中将其禁用或重新启用。 这适用于 Copilot 在此仓库中执行所有代码审查时对自定义指令的使用。

1. 在 GitHub 上，导航到存储库的主页面。
2. 在仓库名称下，单击 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-gear" aria-label="gear" role="img"><path d="M8 0a8.2 8.2 0 0 1 .701.031C9.444.095 9.99.645 10.16 1.29l.288 1.107c.018.066.079.158.212.224.231.114.454.243.668.386.123.082.233.09.299.071l1.103-.303c.644-.176 1.392.021 1.82.63.27.385.506.792.704 1.218.315.675.111 1.422-.364 1.891l-.814.806c-.049.048-.098.147-.088.294.016.257.016.515 0 .772-.01.147.038.246.088.294l.814.806c.475.469.679 1.216.364 1.891a7.977 7.977 0 0 1-.704 1.217c-.428.61-1.176.807-1.82.63l-1.102-.302c-.067-.019-.177-.011-.3.071a5.909 5.909 0 0 1-.668.386c-.133.066-.194.158-.211.224l-.29 1.106c-.168.646-.715 1.196-1.458 1.26a8.006 8.006 0 0 1-1.402 0c-.743-.064-1.289-.614-1.458-1.26l-.289-1.106c-.018-.066-.079-.158-.212-.224a5.738 5.738 0 0 1-.668-.386c-.123-.082-.233-.09-.299-.071l-1.103.303c-.644.176-1.392-.021-1.82-.63a8.12 8.12 0 0 1-.704-1.218c-.315-.675-.111-1.422.363-1.891l.815-.806c.05-.048.098-.147.088-.294a6.214 6.214 0 0 1 0-.772c.01-.147-.038-.246-.088-.294l-.815-.806C.635 6.045.431 5.298.746 4.623a7.92 7.92 0 0 1 .704-1.217c.428-.61 1.176-.807 1.82-.63l1.102.302c.067.019.177.011.3-.071.214-.143.437-.272.668-.386.133-.066.194-.158.211-.224l.29-1.106C6.009.645 6.556.095 7.299.03 7.53.01 7.764 0 8 0Zm-.571 1.525c-.036.003-.108.036-.137.146l-.289 1.105c-.147.561-.549.967-.998 1.189-.173.086-.34.183-.5.29-.417.278-.97.423-1.529.27l-1.103-.303c-.109-.03-.175.016-.195.045-.22.312-.412.644-.573.99-.014.031-.021.11.059.19l.815.806c.411.406.562.957.53 1.456a4.709 4.709 0 0 0 0 .582c.032.499-.119 1.05-.53 1.456l-.815.806c-.081.08-.073.159-.059.19.162.346.353.677.573.989.02.03.085.076.195.046l1.102-.303c.56-.153 1.113-.008 1.53.27.161.107.328.204.501.29.447.222.85.629.997 1.189l.289 1.105c.029.109.101.143.137.146a6.6 6.6 0 0 0 1.142 0c.036-.003.108-.036.137-.146l.289-1.105c.147-.561.549-.967.998-1.189.173-.086.34-.183.5-.29.417-.278.97-.423 1.529-.27l1.103.303c.109.029.175-.016.195-.045.22-.313.411-.644.573-.99.014-.031.021-.11-.059-.19l-.815-.806c-.411-.406-.562-.957-.53-1.456a4.709 4.709 0 0 0 0-.582c-.032-.499.119-1.05.53-1.456l.815-.806c.081-.08.073-.159.059-.19a6.464 6.464 0 0 0-.573-.989c-.02-.03-.085-.076-.195-.046l-1.102.303c-.56.153-1.113.008-1.53-.27a4.44 4.44 0 0 0-.501-.29c-.447-.222-.85-.629-.997-1.189l-.289-1.105c-.029-.11-.101-.143-.137-.146a6.6 6.6 0 0 0-1.142 0ZM11 8a3 3 0 1 1-6 0 3 3 0 0 1 6 0ZM9.5 8a1.5 1.5 0 1 0-3.001.001A1.5 1.5 0 0 0 9.5 8Z"></path></svg>“Settings”\*\*\*\*。 如果看不到“设置”选项卡，请选择“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-kebab-horizontal" aria-label="更多" role="img"><path d="M8 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3ZM1.5 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Zm13 0a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Z"></path></svg>”下拉菜单，然后单击“设置”。

   ![存储库标头的屏幕截图，其中显示了选项卡。 “设置”选项卡以深橙色边框突出显示。](/assets/images/help/repository/repo-actions-settings.png)
3. 在边栏中的“代码、规划和自动化”下， 单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>Copilot**，然后单击 **代码评审**。
4. 打开或关闭“Use custom instructions when reviewing pull requests”选项。

## 启用并使用提示文件

> [!NOTE]
> \*
> Copilot 提示文件位于 公开预览 并且可能会更改。
> 提示文件仅适用于 VS Code、Visual Studio 和 JetBrains IDE。 请参阅 [GitHub Copilot 的提示文件](/zh/copilot/concepts/prompting-and-context/prompt-files)。
>
> * 有关社区贡献的特定语言和场景的提示文件示例，请参阅 GitHub Copilot 网站。

通过提示文件，你可以使用额外的上下文生成和共享可重用的提示说明。 提示文件是一个存储在工作区中的 Markdown 文件，它与现有的 Copilot Chat 中的写作提示格式保持一致（例如，`Rewrite #file:x.ts`）。 你在工作区中可以有多个提示文件，每个提示文件都定义一个用于不同目的的提示。

### 启用提示文件

若要启用提示文件，请配置工作区设置。

1. 按 <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (Windows/Linux) / <kbd>Command</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (Mac) 打开命令面板。
2. 键入“Open Workspace Settings (JSON)”，然后选择显示的选项。
3. 在 `settings.json` 文件中，添加 `"chat.promptFiles": true` 以启用 `.github/prompts` 文件夹作为提示文件的位置。 如果此文件夹尚不存在，系统将创建它。

### 创建提示文件

1. 按 <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (Windows/Linux) / <kbd>Command</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (Mac) 打开命令面板。
2. 键入“prompt”并选择 **“聊天：新建提示文件”**。
3. 输入提示文件的名称，不包括 `.prompt.md` 文件扩展名。 该名称可以包含字母数字字符和空格，且应描述文件将包含的提示信息的目的。
4. 使用 Markdown 格式编写提示说明。

   可以使用 Markdown 链接（例如 `[index](../../web/index.ts)`）或使用 `#file:../../web/index.ts` 语法来引用工作区中的其他文件。 路径是相对于提示文件的。 通过引用其他文件，可以提供其他上下文，例如 API 规范或产品文档。

### 使用提示文件

1. 在视图底部 Copilot Chat ，单击 **“附加上下文** ”图标（<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-paperclip" aria-label="paperclip" role="img"><path d="M12.212 3.02a1.753 1.753 0 0 0-2.478.003l-5.83 5.83a3.007 3.007 0 0 0-.88 2.127c0 .795.315 1.551.88 2.116.567.567 1.333.89 2.126.89.79 0 1.548-.321 2.116-.89l5.48-5.48a.75.75 0 0 1 1.061 1.06l-5.48 5.48a4.492 4.492 0 0 1-3.177 1.33c-1.2 0-2.345-.487-3.187-1.33a4.483 4.483 0 0 1-1.32-3.177c0-1.195.475-2.341 1.32-3.186l5.83-5.83a3.25 3.25 0 0 1 5.553 2.297c0 .863-.343 1.691-.953 2.301L7.439 12.39c-.375.377-.884.59-1.416.593a1.998 1.998 0 0 1-1.412-.593 1.992 1.992 0 0 1 0-2.828l5.48-5.48a.751.751 0 0 1 1.042.018.751.751 0 0 1 .018 1.042l-5.48 5.48a.492.492 0 0 0 0 .707.499.499 0 0 0 .352.154.51.51 0 0 0 .356-.154l5.833-5.827a1.755 1.755 0 0 0 0-2.481Z"></path></svg>）。

2. 在下拉菜单中，单击“Prompt...”并选择要使用的提示文件\*\*\*\*。

3. （可选）附加其他文件（包括提示文件）以提供更多上下文。

4. （可选）在聊天提示框中键入其他信息。

   是否需要执行此操作取决于所使用的提示的内容。

5. 提交聊天提示。

有关提示文件的详细信息，请参阅[在Visual Studio Code](https://code.visualstudio.com/docs/copilot/customization/prompt-files)中的Visual Studio Code。

## 延伸阅读

* [支持不同类型的自定义说明](/zh/copilot/reference/custom-instructions-support)
* [定制化库](/zh/copilot/tutorials/customization-library) — 精选的示例集合
* [使用自定义指令来激发Copilot代码评审的强大功能](/zh/copilot/tutorials/customize-code-review)

</div>

<!-- end of VS Code tab -->

<!-- START VISUAL STUDIO TAB -->

<div class="ghd-tool visualstudio">

本版本的文章适用于在Visual Studio中使用存储库自定义说明和提示文件。 单击上面的选项卡，获取有关在其他环境中使用自定义说明的说明。

## 介绍

存储库自定义说明允许你为 Copilot 提供特定于存储库的指导和偏好设置。 有关详细信息，请参阅“[GitHub Copilot的自定义说明](/zh/copilot/concepts/prompting-and-context/custom-instructions)”。

## 仓库自定义指令的先决条件

* 必须有自定义指令文件（请参阅以下指令）。

* 必须在设置中启用“Enable custom instructions...”选项。\*\*\*\* 此项已默认启用。 请参阅本文后面的[启用或禁用存储库自定义说明](#enabling-or-disabling-repository-custom-instructions-1)。

## 创建自定义指令

Visual Studio 支持两种类型的自定义指令。 有关哪些 GitHub Copilot 功能支持这些类型的说明的详细信息，请参阅 [GitHub Copilot的自定义说明](/zh/copilot/concepts/prompting-and-context/custom-instructions)。

* **全仓库内的自定义指令**，适用于在仓库上下文中发出的所有请求。

  这些在存储库的 `copilot-instructions.md` 目录中的 `.github` 文件中指定。 请参阅[创建全仓库内的自定义指令](#creating-repository-wide-custom-instructions-1)。

* **特定于路径的自定义指令**，适用于在匹配指定路径的文件上下文中发出的请求。

  这些值在存储库中`NAME.instructions.md`目录内或其下的一个或多个`.github/instructions`文件中指定。 请参阅[创建路径特定的自定义指令](#creating-path-specific-custom-instructions-1)。

  如果指定的路径与正在处理的文件 Copilot 匹配，并且还存在存储库范围的自定义指令文件，则使用这两个文件中的说明。

## 创建全仓库内的自定义指令

1. 在存储库的根目录中，创建名为 `.github/copilot-instructions.md` 的文件。

   如果尚无 `.github` 目录，则创建该目录。

2. 以 Markdown 格式在该文件中添加自然语言说明。

   系统会忽略说明信息间的空格，因此可将信息编写为一个段落，每个段落位于一行上，或用空白行分隔，以保持其可读性。

## 创建路径特定的自定义指令

1. 如果尚无 `.github/instructions` 目录，则创建该目录。

2. （可选）创建用于组织指令文件的子目录 `.github/instructions` 。

3. 创建一个或多个 `NAME.instructions.md` 文件，其中 `NAME` 指示指令的用途。 文件名必须以 `.instructions.md` 结尾。

4. 在文件开头，创建包含 `applyTo` 关键字的前辅文块。 使用 glob 语法指定指令应用于的文件或目录。

   例如：

   ```markdown
   ---
   applyTo: "app/models/**/*.rb"
   ---
   ```

   可以通过用逗号分隔多个模式来指定这些模式。 例如，若要将指令应用于仓库中的所有 TypeScript 文件，可以使用以下前辅文块：

   ```markdown
   ---
   applyTo: "**/*.ts,**/*.tsx"
   ---
   ```

   Glob 示例：

   * `*` - 会匹配当前目录中的所有文件。
   * `**` 或 `**/*` - 均会匹配所有目录中的所有文件。
   * `*.py` - 将匹配当前目录中的所有 `.py` 文件。
   * `**/*.py` - 将以递归方式匹配所有目录中的所有 `.py` 文件。
   * `src/*.py` - 将匹配 `.py` 目录中所有 `src` 文件。 例如，`src/foo.py`和`src/bar.py`但\_不\_`src/foo/bar.py`。
   * `src/**/*.py` - 将以递归方式匹配目录中的所有 `.py` 文件 `src` 。 例如 、 `src/foo.py``src/foo/bar.py`和 `src/foo/bar/baz.py`。
   * ```
               `**/subdir/**/*.py` - 将递归匹配任意深度下任意 `subdir` 目录中的所有 `.py` 文件。 例如，`subdir/foo.py`、`subdir/nested/bar.py`、`parent/subdir/baz.py` 和 `deep/parent/subdir/nested/qux.py`，但不匹配_不_`foo.py`包含 `subdir` 目录的路径。
     ```

5. 或者，为了防止文件被 Copilot cloud agent 或 Copilot code review 使用，将 `excludeAgent` 关键字添加到 frontmatter 区块中。 使用 `"code-review"` 或 `"cloud-agent"`。

   例如，以下文件将仅由 Copilot cloud agent 读取。

   ```markdown
   ---
   applyTo: "**"
   excludeAgent: "code-review"
   ---
   ```

   如果在 front matterblock 中不包括关键字 `excludeAgent`，则 Copilot code review 和 Copilot cloud agent 都将使用您的说明。

6. 使用 Markdown 格式以自然语言添加自定义指令。 系统会忽略说明信息间的空格，因此可将信息编写为一个段落，每个段落位于一行上，或用空白行分隔，以保持其可读性。

<div class="border rounded-2 p-3">

你是否已成功将自定义指令文件添加到你的仓库中？

<a href="https://docs.github.io/success-test/yes.html" target="_blank" class="btn btn-outline mt-3 mr-3 no-underline">
<span>是</span></a><a href="https://docs.github.io/success-test/no.html" target="_blank" class="btn btn-outline mt-3 mr-3 no-underline"><span>否</span></a>

</div>

## 正在使用的自定义说明

文件（s）中的说明可在保存文件后立即使用 Copilot 。 指令会自动添加到您提交给Copilot的请求中。

自定义说明在“聊天”视图或内联聊天中不可见，但可以通过查看“聊天”视图中的回复引用列表来验证 Copilot 是否正在使用这些说明。 如果将自定义说明添加到发送到模型的提示中，引用信息中会列出文件 `.github/copilot-instructions.md`。 可以单击引用信息来打开该文件。

![“References”弹出窗口的屏幕截图，其中用深橙色边框突出显示了“copilot-instructions.md”文件。](/assets/images/help/copilot/custom-instruction-ref-visual-studio.png)

## 启用或禁用存储库自定义说明

可以选择是否要让 Copilot 使用基于仓库的自定义指令。

### 为 Copilot Chat 启用或禁用自定义指令

默认情况下，Copilot Chat 已启用自定义指令，但你可以随时禁用或重新启用它们。 这适用于你自己的 Copilot Chat 使用，不会影响其他用户。

1. 在 Visual Studio 菜单栏中的 **“工具**”下，单击“ **选项**”。

   ![Visual Studio 菜单栏的屏幕截图。 “工具”菜单已展开，“选项”项以橙色边框突出显示。](/assets/images/help/copilot/vs-toolbar-options.png)

2. 在“选项”对话框中，键入 `custom instructions` 搜索框，然后单击 **Copilot**。

3. 选中或清除复选框“启用自定义说明从 .github/copilot-instructions.md 文件加载并添加到请求中”\*\*\*\*。

   ![Visual Studio 的“Options”对话框的屏幕截图，显示已选中“Enable custom instructions”选项复选框。](/assets/images/help/copilot/vs-custom-instructions-option.png)

### 启用或禁用 Copilot code review 的自定义指令

默认情况下，Copilot code review 已启用自定义说明，但你可以在 GitHub.com 上的仓库设置中将其禁用或重新启用。 这适用于 Copilot 在此仓库中执行所有代码审查时对自定义指令的使用。

1. 在 GitHub 上，导航到存储库的主页面。
2. 在仓库名称下，单击 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-gear" aria-label="gear" role="img"><path d="M8 0a8.2 8.2 0 0 1 .701.031C9.444.095 9.99.645 10.16 1.29l.288 1.107c.018.066.079.158.212.224.231.114.454.243.668.386.123.082.233.09.299.071l1.103-.303c.644-.176 1.392.021 1.82.63.27.385.506.792.704 1.218.315.675.111 1.422-.364 1.891l-.814.806c-.049.048-.098.147-.088.294.016.257.016.515 0 .772-.01.147.038.246.088.294l.814.806c.475.469.679 1.216.364 1.891a7.977 7.977 0 0 1-.704 1.217c-.428.61-1.176.807-1.82.63l-1.102-.302c-.067-.019-.177-.011-.3.071a5.909 5.909 0 0 1-.668.386c-.133.066-.194.158-.211.224l-.29 1.106c-.168.646-.715 1.196-1.458 1.26a8.006 8.006 0 0 1-1.402 0c-.743-.064-1.289-.614-1.458-1.26l-.289-1.106c-.018-.066-.079-.158-.212-.224a5.738 5.738 0 0 1-.668-.386c-.123-.082-.233-.09-.299-.071l-1.103.303c-.644.176-1.392-.021-1.82-.63a8.12 8.12 0 0 1-.704-1.218c-.315-.675-.111-1.422.363-1.891l.815-.806c.05-.048.098-.147.088-.294a6.214 6.214 0 0 1 0-.772c.01-.147-.038-.246-.088-.294l-.815-.806C.635 6.045.431 5.298.746 4.623a7.92 7.92 0 0 1 .704-1.217c.428-.61 1.176-.807 1.82-.63l1.102.302c.067.019.177.011.3-.071.214-.143.437-.272.668-.386.133-.066.194-.158.211-.224l.29-1.106C6.009.645 6.556.095 7.299.03 7.53.01 7.764 0 8 0Zm-.571 1.525c-.036.003-.108.036-.137.146l-.289 1.105c-.147.561-.549.967-.998 1.189-.173.086-.34.183-.5.29-.417.278-.97.423-1.529.27l-1.103-.303c-.109-.03-.175.016-.195.045-.22.312-.412.644-.573.99-.014.031-.021.11.059.19l.815.806c.411.406.562.957.53 1.456a4.709 4.709 0 0 0 0 .582c.032.499-.119 1.05-.53 1.456l-.815.806c-.081.08-.073.159-.059.19.162.346.353.677.573.989.02.03.085.076.195.046l1.102-.303c.56-.153 1.113-.008 1.53.27.161.107.328.204.501.29.447.222.85.629.997 1.189l.289 1.105c.029.109.101.143.137.146a6.6 6.6 0 0 0 1.142 0c.036-.003.108-.036.137-.146l.289-1.105c.147-.561.549-.967.998-1.189.173-.086.34-.183.5-.29.417-.278.97-.423 1.529-.27l1.103.303c.109.029.175-.016.195-.045.22-.313.411-.644.573-.99.014-.031.021-.11-.059-.19l-.815-.806c-.411-.406-.562-.957-.53-1.456a4.709 4.709 0 0 0 0-.582c-.032-.499.119-1.05.53-1.456l.815-.806c.081-.08.073-.159.059-.19a6.464 6.464 0 0 0-.573-.989c-.02-.03-.085-.076-.195-.046l-1.102.303c-.56.153-1.113.008-1.53-.27a4.44 4.44 0 0 0-.501-.29c-.447-.222-.85-.629-.997-1.189l-.289-1.105c-.029-.11-.101-.143-.137-.146a6.6 6.6 0 0 0-1.142 0ZM11 8a3 3 0 1 1-6 0 3 3 0 0 1 6 0ZM9.5 8a1.5 1.5 0 1 0-3.001.001A1.5 1.5 0 0 0 9.5 8Z"></path></svg>“Settings”\*\*\*\*。 如果看不到“设置”选项卡，请选择“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-kebab-horizontal" aria-label="更多" role="img"><path d="M8 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3ZM1.5 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Zm13 0a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Z"></path></svg>”下拉菜单，然后单击“设置”。

   ![存储库标头的屏幕截图，其中显示了选项卡。 “设置”选项卡以深橙色边框突出显示。](/assets/images/help/repository/repo-actions-settings.png)
3. 在边栏中的“代码、规划和自动化”下， 单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>Copilot**，然后单击 **代码评审**。
4. 打开或关闭“Use custom instructions when reviewing pull requests”选项。

## 使用提示文件

> [!NOTE]
> \*
> Copilot 提示文件位于 公开预览 并且可能会更改。
> 提示文件仅适用于 VS Code、Visual Studio 和 JetBrains IDE。 请参阅 [GitHub Copilot 的提示文件](/zh/copilot/concepts/prompting-and-context/prompt-files)。
>
> * 有关社区贡献的特定语言和场景的提示文件示例，请参阅 GitHub Copilot 网站。

通过提示文件，你可以使用额外的上下文生成和共享可重用的提示说明。 提示文件是一个存储在工作区中的 Markdown 文件，它与现有的 Copilot Chat 中的写作提示格式保持一致（例如，`Rewrite #file:x.ts`）。 你在工作区中可以有多个提示文件，每个提示文件都定义一个用于不同目的的提示。

### 创建提示文件

1. 在存储库的根目录中添加一个提示文件，其中包括 `.prompt.md` 名称扩展名的文件位于 `.github/prompts` 文件夹内。 该名称可以包含字母数字字符和空格，且应描述文件将包含的提示信息的目的。
2. 使用 Markdown 格式编写提示说明。

   可以使用 Markdown 链接（例如 `[index](../../web/index.ts)`）或使用 `#file:'../../web/index.ts'` 语法来引用工作区中的其他文件。 路径是相对于提示文件的。 通过引用其他文件，可以提供其他上下文，例如 API 规范或产品文档。

有关提示文件的详细信息，请参阅[在Visual Studio](https://learn.microsoft.com/en-us/visualstudio/ide/copilot-chat-context?view=vs-2022#use-prompt-files)中的Visual Studio。

## 延伸阅读

* [支持不同类型的自定义说明](/zh/copilot/reference/custom-instructions-support)
* [定制化库](/zh/copilot/tutorials/customization-library) — 精选的示例集合
* [使用自定义指令来激发Copilot代码评审的强大功能](/zh/copilot/tutorials/customize-code-review)

</div>

<!-- end of Visual Studio tab -->

<!-- START JETBRAINS TAB -->

<div class="ghd-tool jetbrains">

本文的此版本适用于在 JetBrains IDE 中使用仓库自定义指令。 单击上面的选项卡，获取有关在其他环境中使用自定义说明的说明。

## 介绍

存储库自定义说明允许你为 Copilot 提供特定于存储库的指导和偏好设置。 有关详细信息，请参阅“[GitHub Copilot的自定义说明](/zh/copilot/concepts/prompting-and-context/custom-instructions)”。

## 仓库自定义指令的先决条件

* 必须有自定义指令文件（请参阅以下指令）。

* 必须在 JetBrains IDE 中安装最新版本的 Copilot 扩展。

## 创建自定义指令

JetBrains IDE 支持存储在仓库中的单个 `.github/copilot-instructions.md` 自定义指令文件，和本地存储的 `global-copilot-instructions.md` 文件。

可以使用 `.github/copilot-instructions.md` 设置页在存储库 Copilot 中创建文件，也可以手动创建该文件。

系统会忽略说明信息间的空格，因此可将信息编写为一个段落，每个段落位于一行上，或用空白行分隔，以保持其可读性。

### 访问设置页面

1. 在 JetBrains IDE 中，单击“文件”\*\*\*\* 菜单 (Windows) 或菜单栏中的应用程序名称 (macOS)，然后单击“设置”\*\*\*\*。

2. 在左侧栏中，单击 **工具**，单击 **GitHub Copilot**，然后单击 **“自定义**”。

3. 在“说明”Copilot 下，单击 **“工作区** ”或“ **全局** ”，选择自定义说明是应用于当前工作区还是所有工作区。

### 手动创建工作区自定义指令文件

1. 在存储库的根目录中，创建名为 `.github/copilot-instructions.md` 的文件。

   如果尚无 `.github` 目录，则创建该目录。

2. 以 Markdown 格式在该文件中添加自然语言说明。

保存后，这些说明将应用于打开且已启用的 Copilot JetBrains IDE 中的当前工作区。

### 手动创建全局自定义指令文件

要在 JetBrains IDE 中的所有工作区中应用相同的指令，可以在本地计算机上创建全局自定义指令文件。

1. 打开文件资源管理器或终端。

2. 导航到操作系统的相应位置：

   * **macOS**：`/Users/YOUR-USERNAME/.config/github-copilot/intellij/`
   * **Windows**：`C:\Users\YOUR-USERNAME\AppData\Local\github-copilot\intellij\`

3. 在此目录中创建名为 `global-copilot-instructions.md` 的文件。

4. 使用 Markdown 格式以自然语言添加自定义指令。

保存后，这些说明将全局应用于已启用的 Copilot JetBrains IDE 中的所有工作区。

<div class="border rounded-2 p-3">

你是否已成功将自定义指令文件添加到你的仓库中？

<a href="https://docs.github.io/success-test/yes.html" target="_blank" class="btn btn-outline mt-3 mr-3 no-underline">
<span>是</span></a><a href="https://docs.github.io/success-test/no.html" target="_blank" class="btn btn-outline mt-3 mr-3 no-underline"><span>否</span></a>

</div>

## 正在使用的自定义说明

文件（s）中的说明可在保存文件后立即使用 Copilot 。 指令会自动添加到您提交给Copilot的请求中。

自定义说明在“聊天”视图或内联聊天中不可见，但可以通过查看“聊天”视图中的回复引用列表来验证 Copilot 是否正在使用这些说明。 如果将自定义说明添加到发送到模型的提示中，引用信息中会列出文件 `.github/copilot-instructions.md`。 可以单击引用信息来打开该文件。

## 使用提示文件

> [!NOTE]
> \*
> Copilot 提示文件位于 公开预览 并且可能会更改。
> 提示文件仅适用于 VS Code、Visual Studio 和 JetBrains IDE。 请参阅 [GitHub Copilot 的提示文件](/zh/copilot/concepts/prompting-and-context/prompt-files)。
>
> * 有关社区贡献的特定语言和场景的提示文件示例，请参阅 GitHub Copilot 网站。

通过提示文件，你可以使用额外的上下文生成和共享可重用的提示说明。 提示文件是一个存储在工作区中的 Markdown 文件，它与现有的 Copilot Chat 中的写作提示格式保持一致（例如，`Rewrite #file:x.ts`）。 你在工作区中可以有多个提示文件，每个提示文件都定义一个用于不同目的的提示。

编写提示说明时，可以使用 Markdown 链接（例如） `[index](../../web/index.ts)`或使用 `#file:../../web/index.ts` 语法来引用工作区中的其他文件。 路径是相对于提示文件的。 通过引用其他文件，可以提供其他上下文，例如 API 规范或产品文档。

保存提示文件后，其说明将应用于打开且已启用的 Copilot JetBrains IDE 中的当前工作区。

### 使用命令行创建提示文件

1. 如果工作区中尚不存在目录 `.github/prompts` ，请创建该目录。 此目录将是提示文件的位置。
2. 在 `.github/prompts` 目录中创建提示文件。 提示文件名可以包含字母数字字符和空格，应描述文件将包含的提示信息的目的。 文件名必须以 `.prompt.md` 文件扩展名结尾，例如 `TESTPROMPT.prompt.md`。
3. 使用 Markdown 格式编写提示说明，并保存文件。

### 使用“设置”页创建提示文件

1. 在 JetBrains IDE 中，单击“文件”\*\*\*\* 菜单 (Windows) 或菜单栏中的应用程序名称 (macOS)，然后单击“设置”\*\*\*\*。
2. 在 **“工具”** 下 **GitHub Copilot**，单击“ **编辑设置**”。
3. 在“设置类别”下，单击 **“自定义**”。
4. 在“提示文件”下，单击“ **工作区**”，在工作区中创建提示文件。
5. 输入提示文件的名称，不包括 `.prompt.md` 文件扩展名。 提示文件名可以包含字母数字字符和空格，应描述文件将包含的提示信息的目的。
6. 单击“ **确定”** 保存提示文件名。
7. 使用 Markdown 格式编写提示说明，并保存文件。

### 使用提示文件

1. 在聊天输入框中，键入 `/` 后跟提示文件的名称。 例如，`/TESTPROMPT`。

2. （可选）附加其他文件以提供更多上下文。

3. （可选）在聊天提示框中键入其他信息。

   是否需要执行此操作取决于所使用的提示的内容。

4. 提交聊天提示。

## 延伸阅读

* [支持不同类型的自定义说明](/zh/copilot/reference/custom-instructions-support)
* [定制化库](/zh/copilot/tutorials/customization-library) — 精选的示例集合
* [使用自定义指令来激发Copilot代码评审的强大功能](/zh/copilot/tutorials/customize-code-review)

</div>

<!-- end of JetBrains tab -->

<!-- START XCODE TAB -->

<div class="ghd-tool xcode">

本文的此版本适用于在 Xcode 中使用仓库自定义指令。 单击上面的选项卡，获取有关在其他环境中使用自定义说明的说明。

## 介绍

存储库自定义说明允许你为 Copilot 提供特定于存储库的指导和偏好设置。 有关详细信息，请参阅“[GitHub Copilot的自定义说明](/zh/copilot/concepts/prompting-and-context/custom-instructions)”。

## 仓库自定义指令的先决条件

* 必须有自定义指令文件（请参阅以下指令）。

* 必须在 Xcode 中安装最新版本的 Copilot 扩展。

## 创建自定义指令

Xcode 支持存储在存储库中的单个 `.github/copilot-instructions.md` 自定义说明文件。

可以通过设置页在存储库 Copilot 中创建自定义说明文件。

系统会忽略说明信息间的空格，因此可将信息编写为一个段落，每个段落位于一行上，或用空白行分隔，以保持其可读性。

1. 打开 GitHub Copilot Xcode 应用程序。
2. 在应用程序窗口顶部的“Settings”下，单击“Advanced”\*\*\*\*\*\*\*\*。
3. 在“Custom Instructions”的右侧，单击“Current Workspace”或“Global”，选择自定义指令是应用于当前工作区还是适用于所有工作区\*\*\*\*\*\*\*\*。

<div class="border rounded-2 p-3">

你是否已成功将自定义指令文件添加到你的仓库中？

<a href="https://docs.github.io/success-test/yes.html" target="_blank" class="btn btn-outline mt-3 mr-3 no-underline">
<span>是</span></a><a href="https://docs.github.io/success-test/no.html" target="_blank" class="btn btn-outline mt-3 mr-3 no-underline"><span>否</span></a>

</div>

## 正在使用的自定义说明

文件（s）中的说明可在保存文件后立即使用 Copilot 。 指令会自动添加到您提交给Copilot的请求中。

自定义说明在“聊天”视图或内联聊天中不可见，但可以通过查看“聊天”视图中的回复引用列表来验证 Copilot 是否正在使用这些说明。 如果将自定义说明添加到发送到模型的提示中，引用信息中会列出文件 `.github/copilot-instructions.md`。 可以单击引用信息来打开该文件。

## 延伸阅读

* [支持不同类型的自定义说明](/zh/copilot/reference/custom-instructions-support)
* [自定义说明](/zh/copilot/tutorials/customization-library/custom-instructions) — 精选的示例集合
* [使用自定义指令来激发Copilot代码评审的强大功能](/zh/copilot/tutorials/customize-code-review)

</div>

<!-- end of Xcode tab -->

<!-- START ECLIPSE TAB -->

<div class="ghd-tool eclipse">

> [!NOTE] 此功能目前处于状态 公开预览 ，可能会更改。

本文的此版本适用于在 Eclipse 中使用存储库自定义说明。 单击上面的选项卡，获取有关在其他环境中使用自定义说明的说明。

## 介绍

存储库自定义说明允许你为 Copilot 提供特定于存储库的指导和偏好设置。 有关详细信息，请参阅“[GitHub Copilot的自定义说明](/zh/copilot/concepts/prompting-and-context/custom-instructions)”。

## 仓库自定义指令的先决条件

* 必须有自定义指令文件（请参阅以下指令）。

* 必须在 Eclipse 中安装最新版本的 Copilot 扩展。

## 创建自定义指令

Eclipse 支持两种类型的存储库自定义说明：工作区和项目自定义说明。

若要创建工作区自定义说明文件，可以使用 Copilot 设置页。 若要创建项目自定义说明文件，可以在项目目录中手动创建该文件。

系统会忽略说明信息间的空格，因此可将信息编写为一个段落，每个段落位于一行上，或用空白行分隔，以保持其可读性。

### 创建工作区自定义说明文件

1. 若要打开 Copilot Chat 面板，请单击 Copilot Eclipse 底部状态栏中的图标（<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>）。
2. 从菜单中选择“Edit preferences”。
3. 在左窗格中，展开 GitHub Copilot 并单击“ **自定义说明**”。
4. 选择**启用工作区说明**。
5. 在“工作区”部分中，在“设置自定义说明以指导 Copilot此工作区中的代码建议”下，以 Markdown 格式向文件添加自然语言说明。

### 创建项目自定义说明文件

1. 在项目根目录中，创建一个名为 `.github/copilot-instructions.md` 的文件。
2. 使用 Markdown 格式以自然语言添加自定义指令。

保存后，这些说明将应用于 Eclipse 中打开且已启用的 Copilot 当前项目。

<div class="border rounded-2 p-3">

你是否已成功将自定义指令文件添加到你的仓库中？

<a href="https://docs.github.io/success-test/yes.html" target="_blank" class="btn btn-outline mt-3 mr-3 no-underline">
<span>是</span></a><a href="https://docs.github.io/success-test/no.html" target="_blank" class="btn btn-outline mt-3 mr-3 no-underline"><span>否</span></a>

</div>

## 正在使用的自定义说明

文件（s）中的说明可在保存文件后立即使用 Copilot 。 指令会自动添加到您提交给Copilot的请求中。

## 延伸阅读

* [支持不同类型的自定义说明](/zh/copilot/reference/custom-instructions-support)
* [自定义说明](/zh/copilot/tutorials/customization-library/custom-instructions) — 精选的示例集合

</div>