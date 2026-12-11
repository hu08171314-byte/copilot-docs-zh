# 使用 GitHub Copilot 云代理改进项目

使用 Copilot.. 查找并修复项目中的问题。

> [!NOTE]
> 关于Copilot in the cloud的介绍，请查看[GitHub.com 和 GitHub Mobile 上的GitHub Copilot](/zh/copilot/concepts/copilot-surfaces/copilot-on-github)。

## 介绍

现代开发通常始于良好的意图：一个快速的脚本、一个原型，也许是自动化一个小事情的操作。 但随着项目的发展，这些早期努力可能会变得脆弱。

本教程介绍如何使用 Copilot in the cloud 来完善已有项目，而不会影响进度。

在以下部分中，我们将：

* 确保项目包含可用于定制项目响应的自定义说明 Copilot 。
* 确保有一个环境安装程序文件 Copilot in the cloud，以便它可以通过预安装项目的依赖项更快地开始执行任务。
* 让 Copilot 查找代码可优化之处，并为该类工作创建议题。
* 通过将 Copilot 指派到一个议题，向其委派编码工作。

## 1.检查自定义说明

1. 转到您的存储库 GitHub。

2. 检查是否存在以下至少一个自定义说明文件：

   * `.github/copilot-instructions.md`
   * `.github/instructions/**/*-instructions.md`
   * `AGENTS.md`

3. 如果这些文件中的任何一个存在，请查看该文件并检查说明是否足够且最新。

   有关详细信息，请参阅 [GitHub Copilot的自定义说明](/zh/copilot/concepts/prompting-and-context/custom-instructions#writing-effective-custom-instructions) 中的“编写有效的自定义说明”部分，以及 [自定义说明](/zh/copilot/tutorials/customization-library/custom-instructions) 的示例库。

4. 如果存储库中没有自定义说明文件，请按照 Copilot in the cloud`.github/copilot-instructions.md` 中的说明创建[](/zh/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions#asking-copilot-cloud-agent-to-generate-a-copilot-instructionsmd-file)文件。

5. 查看 Copilot 创建的拉取请求。 检查 `.github/copilot-instructions.md` 文件是否提供了 Copilot 处理此项目所需的所有信息。

   该文件应包括：

   * 代码库的明确摘要以及软件的作用。
   * 项目结构概述。
   * 贡献指南。 例如，如何构建、格式化、lint 和测试代码库，以及拉取请求合并前必须满足的要求。
   * 关键技术原则。

6. 根据需要编辑文件。

7. 在拉取请求的“对话”选项卡底部单击“准备审核”\*\*\*\*，然后完成你通常的拉取请求合并流程。

## 2.检查环境设置文件

工作流 `copilot-setup-steps.yml`GitHub Actions 文件有助于 Copilot 通过预安装项目使用的依赖项来更快地开始执行任务。

创建此文件是可选的，但如果在存储库中经常使用 Copilot ，则这是一个好主意。

1. 在存储库 GitHub中，检查是否存在以下文件：

   ```text copy
   .github/workflows/copilot-setup-steps.yml
   ```

   > [!TIP]
   > 一种快速的方法是复制上述路径，转到存储库的主页，然后将路径粘贴到“转到文件”字段中。

2. 如果文件存在，请打开该文件并检查工作流中的步骤是否为项目安装正确的依赖项。 验证后，可以跳过本部分中的剩余步骤。

3. 如果还没有 `copilot-setup-steps.yml` 文件，请按照以下步骤让 Copilot 为你创建该文件。

4. 在 GitHub 网站上的存储库的任意页面顶部，单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-agent" aria-label="Open agents panel" role="img"><path d="M14.5 8.9v-.052A2.956 2.956 0 0 0 11.542 5.9a.815.815 0 0 1-.751-.501l-.145-.348A3.496 3.496 0 0 0 7.421 2.9h-.206a3.754 3.754 0 0 0-3.736 4.118l.011.121a.822.822 0 0 1-.619.879A1.81 1.81 0 0 0 1.5 9.773v.14c0 1.097.89 1.987 1.987 1.987H4.5a.75.75 0 0 1 0 1.5H3.487A3.487 3.487 0 0 1 0 9.913v-.14C0 8.449.785 7.274 1.963 6.75A5.253 5.253 0 0 1 7.215 1.4h.206a4.992 4.992 0 0 1 4.586 3.024A4.455 4.455 0 0 1 16 8.848V8.9a.75.75 0 0 1-1.5 0Z"></path><path d="m8.38 7.67 2.25 2.25a.749.749 0 0 1 0 1.061L8.38 13.23a.749.749 0 1 1-1.06-1.06l1.719-1.72L7.32 8.731A.75.75 0 0 1 8.38 7.67ZM15 13.45h-3a.75.75 0 0 1 0-1.5h3a.75.75 0 0 1 0 1.5Z"></path></svg>**。

5. 将以下提示复制并粘贴到“代理”对话框中：

   <!-- markdownlint-disable -->

   ```text copy
   Analyze this repository to understand the dependencies that need to be installed on the development environment to work on the code in this repository. Using this information, and the details about the `copilot-setup-steps.yml` file that are given in https://docs.github.com/copilot/how-tos/use-copilot-agents/cloud-agent/customize-the-agent-environment, add a `.github/workflows/copilot-setup-steps.yml` to this repository. This Actions workflow file should install, in the development environment for Copilot in the cloud, all of the dependencies necessary to work on the code in this repository. Make sure that the workflow job is named `copilot-setup-steps`, and that the workflow includes a `workflow_dispatch` trigger so that it can be run manually. Choose any other triggers to suit this repository; there's no need to run on both `push` and `pull_request`.
   ```

   <!-- markdownlint-enable -->

6. 单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-paper-airplane" aria-label="Start task" role="img"><path d="M.989 8 .064 2.68a1.342 1.342 0 0 1 1.85-1.462l13.402 5.744a1.13 1.13 0 0 1 0 2.076L1.913 14.782a1.343 1.343 0 0 1-1.85-1.463L.99 8Zm.603-5.288L2.38 7.25h4.87a.75.75 0 0 1 0 1.5H2.38l-.788 4.538L13.929 8Z"></path></svg>** 或按 <kbd>Enter</kbd>。

7. 在“最近代理会话”列表中，单击已启动的新代理会话。

   这会显示一个活动日志，Copilot 同时在处理任务。
   Copilot 完成操作后，将生成一份执行摘要。

8. 阅读摘要，然后单击“ **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-git-pull-request" aria-label="Pull request" role="img"><path d="M1.5 3.25a2.25 2.25 0 1 1 3 2.122v5.256a2.251 2.251 0 1 1-1.5 0V5.372A2.25 2.25 0 0 1 1.5 3.25Zm5.677-.177L9.573.677A.25.25 0 0 1 10 .854V2.5h1A2.5 2.5 0 0 1 13.5 5v5.628a2.251 2.251 0 1 1-1.5 0V5a1 1 0 0 0-1-1h-1v1.646a.25.25 0 0 1-.427.177L7.177 3.427a.25.25 0 0 1 0-.354ZM3.75 2.5a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Zm0 9.5a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Zm8.25.75a.75.75 0 1 0 1.5 0 .75.75 0 0 0-1.5 0Z"></path></svg> 查看拉取请求**”。

9. （可选）添加 Copilot 为审阅者。 有关详细信息，请参阅“[使用 GitHub Copilot 进行代码审查](/zh/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review?tool=webui)”。 等待 Copilot 添加评论，然后根据评论做出你认为必要的更改。

10. 自行查看拉取请求，确保新 `copilot-setup-steps.yml` 文件中的设置步骤正确。

    创建的工作流文件 Copilot 应包括触发器 `on: workflow_dispatch` ，以便手动运行工作流，并且作业必须按以下提取所示命名 `copilot-setup-steps` ：

    ```yaml
    on:
      workflow_dispatch:

    jobs:
      copilot-setup-steps:
        runs-on: ubuntu-latest
    ```

11. 对拉取请求中的 `copilot-setup-steps.yml` 文件进行任何所需的更改。

    可以在评论批注中通过使用 Copilot 来要求 `@copilot` 为你进行更改。 例如：

    `@copilot - comment the file more thoroughly`

12. 在拉取请求的“对话”选项卡底部单击“准备审核”\*\*\*\*，然后完成你通常的拉取请求合并流程。

13. 在`.github/workflows/copilot-setup-steps.yml`的存储库中打开新添加的GitHub文件。

14. 单击页面右上角附近的“查看运行”\*\*\*\*。

15. 单击“ **运行工作流** ”，然后在对话框中 **运行工作流** ，以测试新工作流。

16. 检查工作流是否正常运行并安装依赖项。 通过编辑 `.github/workflows/copilot-setup-steps.yml` 文件来修复任何故障。

## 3. 让 Copilot 查找技术债务

现在，有了 Copilot 正确的上下文和（可选）现成的环境，可以使用它来显示和确定存储库中的技术债务的优先级。

1. 单击以下提示框中的 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="Run this prompt in Copilot 对话助手" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>** 按钮将此提示发送到 Copilot Chat 上的 GitHub.com。

   ```copilot copy prompt
   What technical debt exists in this project? Give me a prioritized list of up to 5 areas we need to focus on. For each, describe the problem and its consequences.
   ```

2. 确保 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-comment" aria-label="comment" role="img"><path d="M1 2.75C1 1.784 1.784 1 2.75 1h10.5c.966 0 1.75.784 1.75 1.75v7.5A1.75 1.75 0 0 1 13.25 12H9.06l-2.573 2.573A1.458 1.458 0 0 1 4 13.543V12H2.75A1.75 1.75 0 0 1 1 10.25Zm1.75-.25a.25.25 0 0 0-.25.25v7.5c0 .138.112.25.25.25h2a.75.75 0 0 1 .75.75v2.19l2.72-2.72a.749.749 0 0 1 .53-.22h4.5a.25.25 0 0 0 .25-.25v-7.5a.25.25 0 0 0-.25-.25Z"></path></svg> 已选择“询问** ”模式。

3. 使用 **“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-globe" aria-label="globe" role="img"><path d="M8 0a8 8 0 1 1 0 16A8 8 0 0 1 8 0ZM5.78 8.75a9.64 9.64 0 0 0 1.363 4.177c.255.426.542.832.857 1.215.245-.296.551-.705.857-1.215A9.64 9.64 0 0 0 10.22 8.75Zm4.44-1.5a9.64 9.64 0 0 0-1.363-4.177c-.307-.51-.612-.919-.857-1.215a9.927 9.927 0 0 0-.857 1.215A9.64 9.64 0 0 0 5.78 7.25Zm-5.944 1.5H1.543a6.507 6.507 0 0 0 4.666 5.5c-.123-.181-.24-.365-.352-.552-.715-1.192-1.437-2.874-1.581-4.948Zm-2.733-1.5h2.733c.144-2.074.866-3.756 1.58-4.948.12-.197.237-.381.353-.552a6.507 6.507 0 0 0-4.666 5.5Zm10.181 1.5c-.144 2.074-.866 3.756-1.58 4.948-.12.197-.237.381-.353.552a6.507 6.507 0 0 0 4.666-5.5Zm2.733-1.5a6.507 6.507 0 0 0-4.666-5.5c.123.181.24.365.353.552.714 1.192 1.436 2.874 1.58 4.948Z"></path></svg>所有存储库**”下拉列表选择存储库。

4. 单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-paper-airplane" aria-label="Start task" role="img"><path d="M.989 8 .064 2.68a1.342 1.342 0 0 1 1.85-1.462l13.402 5.744a1.13 1.13 0 0 1 0 2.076L1.913 14.782a1.343 1.343 0 0 1-1.85-1.463L.99 8Zm.603-5.288L2.38 7.25h4.87a.75.75 0 0 1 0 1.5H2.38l-.788 4.538L13.929 8Z"></path></svg>** 或按 <kbd>Enter</kbd>。

5. 查看响应中 Copilot的详细信息。

6. 假设 Copilot 至少识别了一个改进区域，请将以下提示复制到同一对话中：

   ```copilot copy
   /create-issue

   Create a GitHub issue to address the first of the problem areas that you identified.

   If the problem area requires substantial work, create one main issue for the entire problem area and then sub-issues that allow the work to be split up into manageable chunks, which will be tackled in separate pull requests that can be easily reviewed. For a large body of work, do not create a single issue that attempts to address the entire problem.

   The issue, or each sub-issue if these are created, must include a description of the problem, a set of acceptance criteria, and pointers on what files need to be added/updated.
   ```

7. 根据需要编辑此提示。 例如，根据生成的响应 Copilot ，你可能想要处理另一个已确定的问题区域，而不是第一个问题区域 Copilot 。

8. 确保“询问”模式仍处于选中状态（**<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-comment" aria-label="comment icon" role="img"><path d="M1 2.75C1 1.784 1.784 1 2.75 1h10.5c.966 0 1.75.784 1.75 1.75v7.5A1.75 1.75 0 0 1 13.25 12H9.06l-2.573 2.573A1.458 1.458 0 0 1 4 13.543V12H2.75A1.75 1.75 0 0 1 1 10.25Zm1.75-.25a.25.25 0 0 0-.25.25v7.5c0 .138.112.25.25.25h2a.75.75 0 0 1 .75.75v2.19l2.72-2.72a.749.749 0 0 1 .53-.22h4.5a.25.25 0 0 0 .25-.25v-7.5a.25.25 0 0 0-.25-.25Z"></path></svg>**）。

9. 单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-paper-airplane" aria-label="Start task" role="img"><path d="M.989 8 .064 2.68a1.342 1.342 0 0 1 1.85-1.462l13.402 5.744a1.13 1.13 0 0 1 0 2.076L1.913 14.782a1.343 1.343 0 0 1-1.85-1.463L.99 8Zm.603-5.288L2.38 7.25h4.87a.75.75 0 0 1 0 1.5H2.38l-.788 4.538L13.929 8Z"></path></svg>** 或按 <kbd>Enter</kbd>。

10. 查看 Copilot 生成的草稿问题，并根据需要对其进行编辑。

11. 如果 Copilot 创建一个单个草稿问题，表明需要创建子问题，请提示 Copilot 为你执行此操作：

    ```copilot copy
    Go ahead and create sub-issues that chunk this work into manageable pieces.
    ```

12. 单击“**创建**”或“**审查和创建**”，这取决于草拟了多少问题。

Copilot 会代表你创建一个或多个新议题。 你将被显示为问题的作者。

## 4. 让 Copilot 修复议题

创建问题后，下一步是将问题委托给Copilot，然后查看生成的拉取请求。

1. 打开上一部分中Copilot为你创建的其中一个问题。

2. 请检查问题是否包含验收条件，以便 Copilot 验证任务已完成。

3. 做出任何你认为必要的更改来准确描述需要修复的问题，以及此问题工作的预期结果。

4. 单击\*\*<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-agent" aria-label="Open agents panel" role="img"><path d="M14.5 8.9v-.052A2.956 2.956 0 0 0 11.542 5.9a.815.815 0 0 1-.751-.501l-.145-.348A3.496 3.496 0 0 0 7.421 2.9h-.206a3.754 3.754 0 0 0-3.736 4.118l.011.121a.822.822 0 0 1-.619.879A1.81 1.81 0 0 0 1.5 9.773v.14c0 1.097.89 1.987 1.987 1.987H4.5a.75.75 0 0 1 0 1.5H3.487A3.487 3.487 0 0 1 0 9.913v-.14C0 8.449.785 7.274 1.963 6.75A5.253 5.253 0 0 1 7.215 1.4h.206a4.992 4.992 0 0 1 4.586 3.024A4.455 4.455 0 0 1 16 8.848V8.9a.75.75 0 0 1-1.5 0Z"></path><path d="m8.38 7.67 2.25 2.25a.749.749 0 0 1 0 1.061L8.38 13.23a.749.749 0 1 1-1.06-1.06l1.719-1.72L7.32 8.731A.75.75 0 0 1 8.38 7.67ZM15 13.45h-3a.75.75 0 0 1 0-1.5h3a.75.75 0 0 1 0 1.5Z"></path></svg>分配到Copilot\*\*。

5. 在“将 Copilot 分配给问题”中，单击“分配”\*\*\*\*。

Copilot 将开始处理该问题。 片刻后，问题中会添加指向草稿拉取请求的链接。

1. 单击草稿拉取请求的链接。

   一旦 Copilot 完成了对拉取请求的处理，它将从拉取请求标题中删除“\[WIP]”，并将你添加为审阅者。

   你可以先让 Copilot 异步处理拉取请求，在你被添加为审阅者后再回来评审该拉取请求。

2. 也可以选择在 Copilot 运行几分钟后，单击拉取请求上的**查看会话**以查看 Copilot 的工作日志。

3. （可选）在拉取请求的“对话”选项卡上，添加 Copilot 为审阅者。

4. 被添加为审阅者后，亲自查看更改并进行任何必要的修改。

   可以在评论批注中通过使用 Copilot 来要求 `@copilot` 为你进行更改。

5. 在拉取请求的“对话”选项卡底部单击“准备审核”\*\*\*\*，然后完成你通常的拉取请求合并流程。

## 5. 迭代此过程

1. 如果 Copilot 创建了多个问题，请重复第 4 节，分配给 Copilot 其他问题之一。
2. 关闭 Copilot 创建的所有问题后，重复第 3 节，选择另一个问题区域，重复第 4 部分，将问题分配给 Copilot，然后查看并合并其更改。

## 结束语

Copilot 可以帮助你提高任何项目中的代码质量，但对于在几个月或几年内有机增长的项目中减少技术债务尤其有用。 通过使用 Copilot in the cloud，在 AI 助手帮助你的情况下，你可以进行改进，而这些改进可能是在没有 AI 帮助时你很难找到时间去完成的。

Copilot 不会取代你作为开发人员，你仍需要在此过程的每个步骤中参与其中，指定要 Copilot 执行的操作，并仔细查看它更改或添加的代码，但它确实允许你在处理其他重要任务的同时实现改进。

## 后续步骤

阅读 GitHub 博客上的此案例研究：[GitHub 计费团队如何使用 cloud agent（在 GitHub Copilot 中）持续消减技术债务](https://github.blog/ai-and-ml/github-copilot/how-the-github-billing-team-uses-the-coding-agent-in-github-copilot-to-continuously-burn-down-technical-debt/)。