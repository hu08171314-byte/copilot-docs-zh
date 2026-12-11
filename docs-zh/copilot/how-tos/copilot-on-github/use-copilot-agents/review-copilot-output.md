# 查看来自 Copilot 的输出

Copilot 拉取请求应得到与任何贡献相同的彻底审查。

## 查看 Copilot的更改

当Copilot完成编码任务并请求您评审时，请在合并之前彻底检查拉取请求。

> [!IMPORTANT]
> 如果你的存储库需要拉取请求审批，**你对 Copilot 拉取请求的批准将不计入**所需数量。 另一位审阅者必须先批准拉取请求，然后才能将其合并。

要在其拉取请求中向 Copilot 请求更改，请在评论中提及 `@copilot`，或直接将提交推送到分支。 有关详细信息，请参阅“[在云中使用 GitHub 中的Copilot](/zh/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-on-github)”。

## 管理 GitHub Actions 工作流运行

默认情况下，当 Copilot 向拉取请求推送更改时，GitHub Actions 工作流不会自动运行。

GitHub Actions 工作流可以具有特权，并且有权访问敏感机密。 检查拉取请求中的拟议更改，确保您在拉取请求分支上自由运行您的工作流程。 应特别注意 `.github/workflows/` 目录中影响工作流文件的任何拟议更改。

若要允许 GitHub Actions 工作流运行，请单击拉取请求合并框中的 **“批准并运行工作流** ”按钮。

![来自 Copilot 的拉取请求的合并框的屏幕截图，其中包含“Approve and run workflows”按钮。](/assets/images/help/copilot/cloud-agent/approve-and-run-workflows.png)

（可选）你可以配置为 Copilot cloud agent 允许 GitHub Actions 工作流在没有人工干预的情况下运行。 有关详细信息，请参阅 [配置云中GitHub Copilot的设置](/zh/copilot/how-tos/use-copilot-agents/cloud-agent/configuring-agent-settings)。

若要监视Copilot拉取请求并自动修复失败的GitHub Actions工作流或合并冲突，请在合并框中使用**监视并修复**启用Agent Merge。 请参阅“[让拉取请求做好与  合并的准备](/zh/copilot/how-tos/copilot-on-github/use-copilot-agents/get-pull-requests-ready-to-merge)”。

## 对Copilot的工作提供反馈

使用Copilot的拉取请求和评论上的反馈按钮对输出进行评分。 你的反馈有助于提高 Copilot质量。

1. 在 Copilot 的拉取请求或评论上，单击点赞 (:+1:) 或点踩 (:-1:) 按钮。
2. 如果单击拇指向下按钮，可以选择原因并留下批注，然后单击 **“提交反馈**”。

## 延伸阅读

* [使用GitHub Copilot处理任务的最佳做法](/zh/copilot/tutorials/cloud-agent/get-the-best-results)
* [GitHub Copilot云代理故障排除](/zh/copilot/how-tos/use-copilot-agents/cloud-agent/troubleshoot-cloud-agent)