# 第一个提示文件

使用这个适用于任何编程语言的简单代码解释示例，创建你的第一个 Copilot 提示文件。

> [!NOTE]
> \*
> Copilot 提示文件位于 公开预览 并且可能会更改。
> 提示文件仅适用于 VS Code、Visual Studio 和 JetBrains IDE。 请参阅 [GitHub Copilot 的提示文件](/zh/copilot/concepts/prompting-and-context/prompt-files)。
>
> * 有关社区贡献的特定语言和场景的提示文件示例，请参阅 GitHub Copilot 网站。

## 关于自定义

可以使用两类文件来自定义 GitHub Copilot 的响应：

* **自定义说明**为 GitHub Copilot 在你的所有交互中的行为方式提供持续指导。 有关入门示例，请参阅[首条自定义说明](/zh/copilot/tutorials/customization-library/custom-instructions/your-first-custom-instructions)。
* **提示文件（公共预览版）** 定义你可在需要时调用的特定任务的可重用提示。 提示文件仅适用于 VS Code、Visual Studio 和 JetBrains IDE。

## 第一个提示文件

从这个简单的提示文件开始，它帮助你编写清晰、规范的代码解释。

### 代码解释提示

```text copy
---
agent: 'agent'
description: 'Generate a clear code explanation with examples'
---

Explain the following code in a clear, beginner-friendly way:

Code to explain: ${input:code:Paste your code here}
Target audience: ${input:audience:Who is this explanation for? (e.g., beginners, intermediate developers, etc.)}

Please provide:

* A brief overview of what the code does
* A step-by-step breakdown of the main parts
* Explanation of any key concepts or terminology
* A simple example showing how it works
* Common use cases or when you might use this approach

Use clear, simple language and avoid unnecessary jargon.
```

## 测试一下

1. 将上面的提示文件另存为 `explain-code.prompt.md`，并将其保存在 `.github/prompts` 文件夹中。

2. 在 Visual Studio Code 中，显示 Copilot Chat 视图，然后输入 `/explain-code`。

   Copilot 将切换为代理模式（如果尚未选择此模式），并提示你输入一些代码和一个受众类型。

3. 输入：

   ```text copy
   The code is `function fibonacci(n) { return n <= 1 ? n : fibonacci(n-1) + fibonacci(n-2); }`. The audience is beginners.
   ```

## 其他阅读材料

* Visual Studio Code 文档中的[](https://code.visualstudio.com/docs/copilot/customization/prompt-files) - 有关如何创建和使用提示文件的信息
* [GitHub Copilot 的提示文件](/zh/copilot/concepts/prompting-and-context/prompt-files) - GitHub Copilot
  中提示文件的概述
* [出色的 GitHub Copilot 自定义内容](https://github.com/github/awesome-copilot/blob/main/docs/README.prompts.md) - 社区提供的自定义提示文件的仓库以及特定语言和场景的其他自定义内容