# 代理技能

为 Copilot 提供包含特定任务说明、脚本和资源的可重复工作流。

## 关于代理技能

代理技能是包含说明、脚本和资源的文件夹，当需要时，这些文件夹可以被加载，以提升其在专用任务中的性能。 代理技能规范是一种 [开放标准](https://github.com/agentskills/agentskills)，由一系列不同的 AI 系统使用。

你可以创建自己的技能来教授 Copilot 以特定、可重复的方式执行任务，或使用联机共享的技能，例如存储库 [`anthropics/skills`](https://github.com/anthropics/skills) 或 GitHub社区创建的 [`github/awesome-copilot`](https://github.com/github/awesome-copilot) 集合中。

例如，编写发行说明的技能可以包括团队的模板、用于收集更改的脚本以及将这些更改分组的说明。 代理在处理发行说明时加载这些资源，而不是在每个对话中包含整个工作流。

## 可在其中使用代理技能

您可以将代理技能用于：

* GitHub Copilot app。
* GitHub Copilot CLI。
* Copilot cloud agent 和 Copilot code review 在 GitHub.com。
* 在 Visual Studio Code、Visual Studio 和 JetBrains IDE系列 中的代理模式。

对 IDE 的支持取决于所使用的版本。 请参阅“[Copilot特征矩阵](/zh/copilot/reference/copilot-feature-matrix)”。

## 查找和保存技能

你还可以在`gh skill`中使用GitHub CLI来发现和安装GitHub存储库中的技能。 有关详细信息，请参阅“[为 GitHub Copilot 添加代理技能](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills#managing-skills-with-github-cli)”。

Copilot 支持：

* 项目技能，存储在您的存储库中（`.github/skills`、`.claude/skills` 或 `.agents/skills`）
* 个人技能，存储在主目录中并跨项目共享（`~/.copilot/skills` 或 `~/.agents/skills`）
  * 若要在云沙盒会话中提供个人技能，请将其包含在 dotfiles 存储库中的 `.copilot/skills` 中。 这不适用于基于GitHub Actions的会话。 请参阅“[个性化设置云端会话](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/personalize-cloud-sessions)”。

支持的位置取决于表面。 使用其设置指南选择位置，而不是假设个人技能组件可用于云中运行的代理。

## 后续步骤

若要创建或添加代理技能，请参阅：

* [为 GitHub Copilot 添加代理技能](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)
* [为 GitHub Copilot CLI 添加代理技能](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
* [自定义 GitHub Copilot 应用](/zh/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
* [Copilot自定义备忘单](/zh/copilot/reference/customization-cheat-sheet)