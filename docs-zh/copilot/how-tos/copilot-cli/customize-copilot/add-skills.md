# 为 GitHub Copilot CLI 添加代理技能

修改 Copilot 在执行特定任务时的行为和能力。

智能体技能是指令、脚本和资源的文件夹，在相关时 Copilot 可加载，以提升其在专业任务中的性能。 有关详细信息，请参阅“[代理技能](/zh/copilot/concepts/agents/about-agent-skills)”。

> [!WARNING]
> 在 Copilot CLI 中，将某个工具从 `allowed-tools` 中移除并不能保证会出现权限提示。 现有权限设置或审批仍可以允许工具，而无需提示。

## 创建和添加技能

若要创建代理技能，您需要编写一个`SKILL.md`文件，并且可选择编写其他资源，例如补充 Markdown 文件或脚本，这些资源是在`SKILL.md`说明中引用的。

1. 如果尚未这样做，请在以下位置之一 `skills` 中创建目录。 你可以在其中找到你的技能，以及将来可能想要创建的任何其他技能。

   对于**特定于单个存储库的项目技能**，请在存储库中创建`.github/skills`、`.claude/skills`或`.agents/skills`目录。

   对于跨项目共享的**个人技能**，请在本地主目录中创建 `~/.copilot/skills` 或 `~/.agents/skills`。

2. 在 `skills` 目录中，为新技能创建子目录。 每个技能都应有自己的目录（例如 `.github/skills/webapp-testing`）。

   技能子目录名称应为小写，对空格使用连字符。

3. 在技能子目录中，创建包含 `SKILL.md` 技能说明的文件。

   > [!IMPORTANT]
   > 技能文件必须命名 `SKILL.md`。

`SKILL.md` 文件是带有 YAML frontmatter 的 Markdown 文件。 在最简单的形式中，它们包括：

* YAML 前页
  * **名称** （必需）：技能的唯一标识符。 这必须是小写的，对空格使用连字符。 通常，这与技能目录的名称匹配。
  * **说明** （必需）：描述技能的作用，以及何时 Copilot 应使用它。
  * **许可证** （可选）：适用于此技能的许可证的说明。
* 针对 Copilot 的 Markdown 正文，其中包含需要遵循的说明、示例和指南。

1. （可选）将脚本、示例或其他资源添加到技能的目录中。

   有关详细信息，请参阅“[启用技能以运行脚本](#enabling-a-skill-to-run-a-script)”。

### 示例 `SKILL.md` 文件

对于 **项目技能**，此文件将位于 `.github/skills/github-actions-failure-debugging` 存储库的目录中。

对于 **个人技能**，此文件将位于目录中 `~/.copilot/skills/github-actions-failure-debugging` 。

```markdown copy
---
name: github-actions-failure-debugging
description: Guide for debugging failing GitHub Actions workflows. Use this when asked to debug failing GitHub Actions workflows.
---

To debug failing GitHub Actions workflows in a pull request, follow this process, using tools provided from the GitHub MCP Server:

1. Use the `list_workflow_runs` tool to look up recent workflow runs for the pull request and their status
2. Use the `summarize_job_log_failures` tool to get an AI summary of the logs for failed jobs, to understand what went wrong without filling your context windows with thousands of lines of logs
3. If you still need more information, use the `get_job_logs` or `get_workflow_run_logs` tool to get the full, detailed failure logs
4. Try to reproduce the failure yourself in your own environment.
5. Fix the failing build. If you were able to reproduce the failure yourself, make sure it is fixed before committing your changes.
```

### 使技能能够运行脚本

调用技能时， Copilot 会自动发现技能目录中的所有文件，并使其与技能的说明一起可用。 这意味着你可以在技能目录中包括脚本或其他资源，并在说明中 `SKILL.md` 引用它们。

创建运行脚本的技能：

1. **将脚本添加到技能的目录中。** 例如，将 SVG 图像转换为 PNG 的技能可能具有以下结构。

   ```text
   .github/skills/image-convert/
   ├── SKILL.md
   └── convert-svg-to-png.sh
   ```

2. **（可选）预先批准技能所需的工具。** 在前言`SKILL.md`中，可以使用`allowed-tools`字段列出会用到的工具Copilot，而无需每次都要求确认。 如果某个工具未在 `allowed-tools` 字段中列出，Copilot 则会在使用该工具之前提示你授予权限，但在 Copilot CLI 中则除外，在这种情况下，现有权限设置或批准可允许使用该工具而无需提示。

   ```markdown
   ---
   name: image-convert
   description: Converts SVG images to PNG format. Use when asked to convert SVG files.
   allowed-tools: shell
   ---
   ```

   > [!WARNING]
   > 仅在你已查看此技能和所有引用的脚本，并完全信任它们的来源后，才预先批准 `shell` 或 `bash` 工具。 预先批准 `shell` 或 `bash` 会移除运行终端命令的确认步骤，并可能允许攻击者控制的技能或提示注入在你的环境中执行任意命令。 当有疑问时，请从`shell`中省略`bash`和`allowed-tools`。 在 Copilot CLI 中，现有权限设置或审批仍可以允许这些工具，而无需提示。

3. **编写说明，说明 Copilot 如何使用脚本。** 在 Markdown 正文 `SKILL.md`中，描述脚本的运行时间和方式。

   ```markdown
   When asked to convert an SVG to PNG, run the `convert-svg-to-png.sh` script
   from this skill's base directory, passing the input SVG file path as the
   first argument.
   ```

## 添加其他人创建的技能

除了创建自己的技能外，还可以添加其他人创建的技能。

> [!TIP]
> 您也可以在`gh skill`中使用GitHub CLI来搜索、安装、更新和发布代理技能。 有关详细信息，请参阅“[为 GitHub Copilot 添加代理技能](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills#managing-skills-with-github-cli)”。

1. 下载技能目录（即包含 SKILL.md 文件和（可选）其他文件和子目录的目录）。

   例如，从 Awesome GitHub Copilot 存储库下载技能： <https://awesome-copilot.github.com/skills/。>

2. 如果下载了文件 `.zip` ，请解压缩该文件。

3. 将技能目录移动到所需位置：

   * 对于特定于单个存储库的**项目技能**：可以在 `.github/skills`、`.claude/skills` 或者`.agents/skills` 之中选择。

   * 对于跨项目共享的**个人技能**：本地主目录中的 `~/.copilot/skills` 或 `~/.agents/skills`。

4. 启动 CLI 会话，如果当前已经在 CLI 会话中，请输入`/skills reload`。

5. 输入 `/skills get SKILL-NAME` 以检查技能是否已重新加载。

   SKILL-NAME 在 SKILL.md 文件中定义，通常与技能目录的名称相同。

## 使用代理技能

执行任务时，Copilot 将根据您的提示和技能描述决定何时使用您的技能。

当 Copilot 选择使用某项技能时，`SKILL.md` 文件将注入智能体的上下文中，使智能体能够访问你的指令。 然后，它可以按照这些说明执行操作，并使用你在技能目录中包含的任何脚本或示例。

若要告知 Copilot 使用特定技能，请在提示中包含技能名称，并在其前面加上正斜杠。 例如，如果你有一个名为“前端设计”的技能，则可以使用提示：

```copilot
Use the /frontend-design skill to create a responsive navigation bar in React.
```

### CLI 中的技能命令

* **列出当前可用的技能：** 使用命令 `/skills list` 或提示：

  ```copilot
  What skills do you have?
  ```

* **启用或禁用特定技能：** 使用命令`/skills`，然后使用键盘上的向上和向下键选择技能，按 <kbd>Enter</kbd>，然后选择 **“启用或禁用**\*\*”。\*\*

* **详细了解技能** （包括其位置）：使用命令 `/skills get SKILL-NAME`。

* **添加技能位置：** 若要添加用于存储技能的替代位置，请使用命令 `/skills add SKILL-DIRECTORY`，替换为 `SKILL-DIRECTORY` 目录的路径。

* **重载技能：** 如果在 CLI 会话期间添加了技能，则可以使用命令 `/skills reload` 添加该技能，以避免重启 CLI 才能使用它。

* **删除技能：** 若要按名称删除个人或项目技能，请使用 `/skills remove SKILL-NAME`。 这会删除技能的文件。 若要取消注册自定义技能目录而不删除其文件，请使用 `/skills remove SKILL-DIRECTORY`。 若要删除作为插件的一部分添加的技能，必须管理插件本身。
  `get`使用子命令找出技能来自哪个插件。

`/skills`上述命令在交互式会话中运行。 也可以使用子命令从终端命令行 `copilot skill` 获取相同的列表、添加、删除、禁用和启用操作。 这对于编写脚本或在开始会话之前设置技能非常有用。 例如，运行`copilot skill list`以列出技能、`copilot skill add <FILE | URL | DIRECTORY>`添加技能或`copilot skill disable SKILL-NAME``copilot skill enable SKILL-NAME`关闭和重新打开技能。 有关 Copilot CLI 的完整子命令集，请参阅 [GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference)。

## 技能与自定义指令的对比

可以使用技能和自定义说明来教 Copilot 如何在存储库中工作以及如何执行特定任务。

建议使用 **自定义说明** 来提供与几乎所有任务都相关的简单说明（例如有关代码库编码标准的信息），并使用 **技能** 来提供仅应在相关时才由 Copilot 访问的更详细说明。

若要了解有关存储库自定义说明的详细信息，请参阅 [为GitHub Copilot添加存储库自定义说明](/zh/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)。

若要详细了解技能与其他自定义功能有何不同，请参阅 [比较Copilot自定义功能](/zh/copilot/concepts/customizations/comparing-customizations)。