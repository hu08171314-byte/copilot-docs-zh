# 使用 GitHub Copilot CLI 请求代码评审

使用Copilot CLI直接从终端查看代码更改。

## 关于智能体式代码审查

可以使用 `/review` 斜杠命令来 Copilot 分析代码更改，而无需离开 CLI。 这样，便可以在提交之前快速获取有关更改的反馈。

1. 键入 `/review` 并根据需要指定提示、路径或文件模式以缩小审阅范围，然后按 <kbd>Enter</kbd>。
2. 如果 Copilot 建议运行命令（例如检查差异或验证文件），请查看命令，然后使用箭头键选择一个选项，然后按 <kbd>Enter</kbd>。
   * 选择 **“是** ”以运行命令。
   * 选择 **“否** ”可跳过命令并告知 Copilot 要以不同方式执行哪些操作。
3. 阅读 Copilot 提供的有关更改的反馈，并在代码编辑器中应用任何建议的改进。

## 延伸阅读

* [使用 Copilot CLI 和 GitHub Actions 自动执行任务](/zh/copilot/how-tos/copilot-cli/automate-copilot-cli/automate-with-actions)
* [为 GitHub Copilot CLI 添加自定义说明](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)