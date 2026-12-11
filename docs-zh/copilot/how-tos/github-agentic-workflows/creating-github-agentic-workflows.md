# 创建GitHub代理工作流

构建根据存储库需求定制的自定义 AI 支持的自动化。

## 关于创建 GitHub Agentic Workflows

可以使用编码代理（建议）或手动创建 GitHub Agentic Workflows 。 工作流是位于 `.github/workflows/` 中的一个 Markdown 文件，其中包含用于配置的 YAML 前置元数据以及面向 AI 代理的自然语言指令。

若要创建代理式工作流，请先在 Markdown 中定义该工作流，将其编译为 `.lock.yml` 文件，提交这两个文件，然后通过 GitHub Actions 触发器或 GitHub CLI 运行它。

本文重点介绍核心任务：创建、更新和重用工作流。 有关完整的技术详细信息和其他模式，请使用 [GitHub Agentic Workflows 文档网站](https://github.github.com/gh-aw/?utm_source=creating-agentic-workflows-article-gh-aw-repo\&utm_medium=docs\&utm_campaign=universe-2026)。

## Prerequisites

在开始之前，请确保具备：

* AI 帐户：GitHub Copilot、Anthropic Claude、OpenAI Codex 或 Google Gemini

* GitHub具有写入访问权限的存储库

* GitHub Actions 已为存储库启用

* GitHub CLI（`gh`）已安装 v2.0.0 或更高版本，并已通过身份验证

  若要检查版本，请运行 `gh --version`。 若要进行身份验证，请运行：

  ```shell
  gh auth login --scopes repo,workflow
  ```

* 为 GitHub Agentic Workflows 安装的 GitHub CLI 扩展：

  ```shell
  gh extension install github/gh-aw
  ```

  如果使用 GitHub CLI 版本 2.90.0 或更高版本，则运行任何 `gh aw` 命令将提示你自动安装扩展（如果尚未安装）。

## Authentication

可以通过两种方式使用所选的 AI 引擎（编码代理）设置身份验证：

* [使用内置 `GITHUB_TOKEN`](#using-the-built-in-github_token) 用于组织计费（建议）。 此选项专用于 GitHub Copilot 引擎，只能由具有 GitHub Copilot 计划的组织拥有的存储库使用。
* 对个人仓库和第三方 AI 引擎使用[personal access token或 API 密钥](#using-a-personal-access-token-or-api-key)。

### 使用内置的 `GITHUB_TOKEN`

> [!TIP]
> 如果你在组织拥有的仓库中使用 GitHub Copilot，强烈建议采用本节中的内置 `GITHUB_TOKEN` 方法。

如果您在组织拥有的存储库中使用 GitHub Copilot，则可以使用 GitHub Actions 的内置 `GITHUB_TOKEN`，而不是 personal access token。 这会将该工作流的使用量直接计费到您的组织，并避免管理用于 Copilot 请求的 personal access token 机密。 要进行设置：

1. 如果尚未启用，您的组织管理员应在 Copilot 设置中启用“允许使用向组织计费的 Copilot CLI”策略。
2. 对于要向组织计费的工作流，请在工作流的 frontmatter 中添加 `copilot-requests: write``permissions`。

#### 启用组织计费

必须在 GitHub Copilot 策略设置中启用“允许使用向组织计费的 Copilot CLI”。 如果已启用“Copilot CLI”策略，则默认启用计费策略。

1. 在 GitHub 的右上角，单击个人资料图片，然后单击“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-organization" aria-label="organization" role="img"><path d="M1.75 16A1.75 1.75 0 0 1 0 14.25V1.75C0 .784.784 0 1.75 0h8.5C11.216 0 12 .784 12 1.75v12.5c0 .085-.006.168-.018.25h2.268a.25.25 0 0 0 .25-.25V8.285a.25.25 0 0 0-.111-.208l-1.055-.703a.749.749 0 1 1 .832-1.248l1.055.703c.487.325.779.871.779 1.456v5.965A1.75 1.75 0 0 1 14.25 16h-3.5a.766.766 0 0 1-.197-.026c-.099.017-.2.026-.303.026h-3a.75.75 0 0 1-.75-.75V14h-1v1.25a.75.75 0 0 1-.75.75Zm-.25-1.75c0 .138.112.25.25.25H4v-1.25a.75.75 0 0 1 .75-.75h2.5a.75.75 0 0 1 .75.75v1.25h2.25a.25.25 0 0 0 .25-.25V1.75a.25.25 0 0 0-.25-.25h-8.5a.25.25 0 0 0-.25.25ZM3.75 6h.5a.75.75 0 0 1 0 1.5h-.5a.75.75 0 0 1 0-1.5ZM3 3.75A.75.75 0 0 1 3.75 3h.5a.75.75 0 0 1 0 1.5h-.5A.75.75 0 0 1 3 3.75Zm4 3A.75.75 0 0 1 7.75 6h.5a.75.75 0 0 1 0 1.5h-.5A.75.75 0 0 1 7 6.75ZM7.75 3h.5a.75.75 0 0 1 0 1.5h-.5a.75.75 0 0 1 0-1.5ZM3 9.75A.75.75 0 0 1 3.75 9h.5a.75.75 0 0 1 0 1.5h-.5A.75.75 0 0 1 3 9.75ZM7.75 9h.5a.75.75 0 0 1 0 1.5h-.5a.75.75 0 0 1 0-1.5Z"></path></svg> Your organizations”\*\*\*\*。

2. 通过单击组织来选择组织。

3. 在组织名称下，单击 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-gear" aria-label="gear" role="img"><path d="M8 0a8.2 8.2 0 0 1 .701.031C9.444.095 9.99.645 10.16 1.29l.288 1.107c.018.066.079.158.212.224.231.114.454.243.668.386.123.082.233.09.299.071l1.103-.303c.644-.176 1.392.021 1.82.63.27.385.506.792.704 1.218.315.675.111 1.422-.364 1.891l-.814.806c-.049.048-.098.147-.088.294.016.257.016.515 0 .772-.01.147.038.246.088.294l.814.806c.475.469.679 1.216.364 1.891a7.977 7.977 0 0 1-.704 1.217c-.428.61-1.176.807-1.82.63l-1.102-.302c-.067-.019-.177-.011-.3.071a5.909 5.909 0 0 1-.668.386c-.133.066-.194.158-.211.224l-.29 1.106c-.168.646-.715 1.196-1.458 1.26a8.006 8.006 0 0 1-1.402 0c-.743-.064-1.289-.614-1.458-1.26l-.289-1.106c-.018-.066-.079-.158-.212-.224a5.738 5.738 0 0 1-.668-.386c-.123-.082-.233-.09-.299-.071l-1.103.303c-.644.176-1.392-.021-1.82-.63a8.12 8.12 0 0 1-.704-1.218c-.315-.675-.111-1.422.363-1.891l.815-.806c.05-.048.098-.147.088-.294a6.214 6.214 0 0 1 0-.772c.01-.147-.038-.246-.088-.294l-.815-.806C.635 6.045.431 5.298.746 4.623a7.92 7.92 0 0 1 .704-1.217c.428-.61 1.176-.807 1.82-.63l1.102.302c.067.019.177.011.3-.071.214-.143.437-.272.668-.386.133-.066.194-.158.211-.224l.29-1.106C6.009.645 6.556.095 7.299.03 7.53.01 7.764 0 8 0Zm-.571 1.525c-.036.003-.108.036-.137.146l-.289 1.105c-.147.561-.549.967-.998 1.189-.173.086-.34.183-.5.29-.417.278-.97.423-1.529.27l-1.103-.303c-.109-.03-.175.016-.195.045-.22.312-.412.644-.573.99-.014.031-.021.11.059.19l.815.806c.411.406.562.957.53 1.456a4.709 4.709 0 0 0 0 .582c.032.499-.119 1.05-.53 1.456l-.815.806c-.081.08-.073.159-.059.19.162.346.353.677.573.989.02.03.085.076.195.046l1.102-.303c.56-.153 1.113-.008 1.53.27.161.107.328.204.501.29.447.222.85.629.997 1.189l.289 1.105c.029.109.101.143.137.146a6.6 6.6 0 0 0 1.142 0c.036-.003.108-.036.137-.146l.289-1.105c.147-.561.549-.967.998-1.189.173-.086.34-.183.5-.29.417-.278.97-.423 1.529-.27l1.103.303c.109.029.175-.016.195-.045.22-.313.411-.644.573-.99.014-.031.021-.11-.059-.19l-.815-.806c-.411-.406-.562-.957-.53-1.456a4.709 4.709 0 0 0 0-.582c-.032-.499.119-1.05.53-1.456l.815-.806c.081-.08.073-.159.059-.19a6.464 6.464 0 0 0-.573-.989c-.02-.03-.085-.076-.195-.046l-1.102.303c-.56.153-1.113.008-1.53-.27a4.44 4.44 0 0 0-.501-.29c-.447-.222-.85-.629-.997-1.189l-.289-1.105c-.029-.11-.101-.143-.137-.146a6.6 6.6 0 0 0-1.142 0ZM11 8a3 3 0 1 1-6 0 3 3 0 0 1 6 0ZM9.5 8a1.5 1.5 0 1 0-3.001.001A1.5 1.5 0 0 0 9.5 8Z"></path></svg>“Settings”\*\*\*\*。 如果看不到“设置”选项卡，请选择“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-kebab-horizontal" aria-label="更多" role="img"><path d="M8 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3ZM1.5 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Zm13 0a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Z"></path></svg>”下拉菜单，然后单击“设置”\*\*\*\*\*\*\*\*。

   ![组织配置文件中选项卡的屏幕截图。 “设置”选项卡以深橙色标出。](/assets/images/help/discussions/org-settings-global-nav-update.png)

4. 在边栏中，单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>Copilot**，然后单击“ **策略**”。

5. 启用“Copilot CLI”，然后启用“允许使用向组织计费的 Copilot CLI”。

#### 向组织计费工作流

创建工作流时，必须在工作流 frontmatter 中的 `copilot-requests: write` 下包含 `permissions`。 设置此权限后，Copilot 请求将使用 GitHub Actions' 令牌，对于这些请求，`COPILOT_GITHUB_TOKEN` 将被忽略。 如果 GitHub Actions 令牌没有来自组织的 GitHub Copilot 访问权限，则工作流在发送 Copilot 请求时会失败，因此应改为配置 `COPILOT_GITHUB_TOKEN`。

```yaml
permissions:
  contents: read
  copilot-requests: write
```

### 使用 personal access token 或 API 密钥

对于个人存储库或第三方 AI 引擎，你需要创建一个用于存储 personal access token 或 API 密钥的存储库机密。 对于 GitHub Copilot，密钥是 `COPILOT_GITHUB_TOKEN`，它存储细粒度的 personal access token。

如果使用 `gh aw add-wizard`，安装流会提示你创建该机密。 如果你要从 GitHub 网页界面创建智能体工作流，或手动创建，则首先需要自行将该密钥添加到仓库的 GitHub Actions secrets 中，可以在 GitHub UI 中进行，或通过 CLI 中的 `gh aw secrets set` 完成。 有关说明，请参阅 [身份验证参考](https://github.github.com/gh-aw/reference/auth/?utm_source=creating-agentic-workflows-article-gh-aw-auth-reference\&utm_medium=docs\&utm_campaign=universe-2026)。

## 创建工作流

建议创建 agentic workflows 方法是使用 CLI 编码代理或 VS Code。 这为你提供了一个指导路径，用于创作、编译和提交工作流。

### 使用 CLI 编码代理或 VS Code

1. 使用 GitHub CLIGitHub Agentic Workflows 扩展（`gh aw`）初始化用于智能体创作的存储库（建议在存储库中首次设置时使用）：

   ```shell
   gh aw init
   ```

   这会添加与代理工作流创作相关的技能、说明和自定义代理，以便编码代理可以更有效地创建和编辑工作流。

2. 在你的代码库环境中启动代码代理（例如，Copilot CLI 或 VS Code 代理模式）。

3. 输入一个提及 `agentic-workflows` 技能并描述你想要的工作流程的提示词：

   ```copilot copy
   /agentic-workflows Create a new workflow that creates a daily report on
   recent activity in the repository, delivered as
   an issue.
   ```

4. 智能体将创建工作流，并使用 GitHub CLI 编译该工作流。

5. 查看工作流，然后要求代理提交并推送文件。

6. 从 GitHub Actions 选项卡触发工作流，或使用 GitHub CLI 运行：

   ```shell
   gh aw run YOUR-WORKFLOW-NAME
   ```

### 其他创建方法

还可以创建代理工作流：

* 在 GitHub Web 界面中。 请参阅[在 GitHub Web 界面中创建工作流](https://github.github.com/gh-aw/setup/creating-workflows/?utm_source=creating-agentic-workflows-article-gh-aw-setup-web-interface\&utm_medium=docs\&utm_campaign=universe-2026#github-web-interface)。
* 手动。 请参阅 [手动编辑创建工作流](https://github.github.com/gh-aw/setup/creating-workflows/?utm_source=creating-agentic-workflows-article-gh-aw-setup-creating\&utm_medium=docs\&utm_campaign=universe-2026#manual-editing)。

## 工作流结构参考

每个工作流 Markdown 文件都有两个部分：

| Section              | Purpose                     |
| -------------------- | --------------------------- |
| **YAML frontmatter** | 定义触发器（`on`）、权限、安全输出和 AI 引擎。 |
| **Markdown 正文**      | 运行工作流时，AI 代理会遵循自然语言说明。      |

关键前置信息字段：

| 领域             | Description                                                            |
| -------------- | ---------------------------------------------------------------------- |
| `on`           | 事件触发器（其语法与 GitHub Actions 触发器相同）。                                      |
| `permissions`  | 已向代理授予仓库权限。 默认值为 `read-all`.                                           |
| `safe-outputs` | 允许代理执行的写入操作（例如， `create-issue`， `add-comment`， `create-pull-request`）。 |
| `engine`       | 要使用的 AI 引擎（`copilot`是默认值;`claude``codex`，也`gemini`受支持）。                |

有关 frontmatter 的完整参考，请参阅 [GitHub Agentic Workflowsfrontmatter 文档](https://github.github.com/gh-aw/reference/frontmatter/?utm_source=creating-agentic-workflows-article-gh-aw-reference\&utm_medium=docs\&utm_campaign=universe-2026)。

## 示例代理工作流

以下示例是某个存储库的简化每周议题活动报告。

```markdown
---
on: weekly on monday

permissions:
  issues: read
  copilot-requests: write

network: defaults

tools:
  github:
    toolsets: [issues]

safe-outputs:
  create-issue:

---

# Weekly issue activity report

Review issue activity from the last 7 days in this repository.

Create a GitHub issue that includes:

- Total issues opened and closed this week.
- The top recurring themes from issue titles and descriptions.
- A short list of notable issues that still need attention.
- Two or three actionable recommendations for maintainers.

Keep the report concise and action-oriented.
```

## 更新工作流

若要更新现有工作流，请执行以下操作：

1. 在 `.github/workflows/` 中编辑工作流 Markdown 文件。

2. 重新编译以刷新锁定文件：

   ```shell
   gh aw compile
   ```

3. 提交并推送已更新的两个文件。

4. 打开拉取请求并验证 GitHub Actions 检查项。

有关详细的编辑指南，请参阅 [“编辑工作流](https://github.github.com/gh-aw/guides/editing-workflows/?utm_source=creating-agentic-workflows-article-gh-aw-editing-workflows\&utm_medium=docs\&utm_campaign=universe-2026)”。

## 重用工作流

还可以从可以访问的外部存储库导入工作流。 例如，您可以从 `githubnext/agentics` 添加一个工作流：

```shell
gh aw add-wizard githubnext/agentics/daily-repo-status
```

对于非交互式设置，可以使用 `gh aw add` 和选择性地固定版本。

导入工作流时，GitHub CLI 会在 frontmatter 中存储一个 `source:` 值，以便你稍后可以使用 `gh aw update` 从上游更新。

仅从你信任的源导入工作流，并在将工作流添加到存储库之前查看工作流的作用。 标记 `private: true` 的工作流无法导入到其他存储库中。

更新导入的工作流时， GitHub CLI 尝试保留本地更改。 如果存在合并冲突，请解决这些问题，然后再次运行 `gh aw compile` 。

有关详细信息，请参阅 [“重用工作流](https://github.github.com/gh-aw/guides/reusing-workflows/?utm_source=creating-agentic-workflows-article-gh-aw-reusing-workflows\&utm_medium=docs\&utm_campaign=universe-2026)”。

## 后续步骤

* 有关工作流示例、高级模式、指南和故障排除信息，请参阅 [GitHub Agentic Workflows 文档网站](https://github.github.com/gh-aw/)。