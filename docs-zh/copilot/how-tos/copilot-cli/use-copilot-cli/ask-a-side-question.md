# 在  中提出一个附带问题

在 CLI 会话期间，可以在不向对话历史记录添加提示或答案的情况下提出 Copilot 问题。

在交互式 Copilot CLI 会话期间，可以使用 `/ask` 斜杠命令提出快速侧边问题，并在单独的对话框中查看答案。
Copilot 在当前对话可用时使用当前对话作为上下文，但不能使用工具来回答问题。

在 `/ask` 当前正在处理任务时，您可以使用 Copilot。 问题和答案不会添加到对话历史记录中，因此，如果希望它们成为对话的一部分，则应改用正常提示。

该 `/ask` 命令不适用于远程会话。

## 快速提问

1. 在本地交互式会话中，输入 `/ask`，然后输入您的问题。

   例如：

   ```copilot copy
   /ask What does the previous response mean by "idempotent"?
   ```

   > [!NOTE]
   > `/btw` 是 `/ask` 的别名。 您可以使用这两个命令中的任意一个来提出附带问题。

Copilot 会在单独的对话框中回答你的问题，与主对话分开显示。

1. 若要取消仍在生成的答案，或取消已完成的答案，请按 <kbd>Esc</kbd>。

该对话框没有后续问题的输入字段。 若要提出另一个问题，请关闭对话框并输入另一个 `/ask YOUR-QUESTION` 命令。

显示答案时，还可以：

* 按 <kbd>Ctrl</kbd>+<kbd>E</kbd> 展开对话框，以便你可以阅读更多长答案，或再次折叠它。
* 按 <kbd>Ctrl</kbd>++<kbd>Y</kbd> 可将整个答案复制到剪贴板。

若要在会话中重新打开最后一个已完成的答案，请在不输入问题的情况下输入 `/ask` 或 `/btw`。

## 延伸阅读

* [GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#slash-commands-in-the-interactive-interface)