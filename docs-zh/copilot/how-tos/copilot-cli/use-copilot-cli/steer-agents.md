# 引导 GitHub Copilot CLI 中的智能体

在任务执行期间使用 Copilot 指导工作，使工作保持与你的意图一致。

## 在 Copilot 正在思考的时候，引导谈话。

在 Copilot 执行任务期间，你可以随时输入新提示。 默认情况下，当 Copilot 正在思考时，你发送的普通提示会被视为引导，并会在当前任务的上下文中加以考虑。

## 将提示词加入队列，以便下一步处理

还可以通过<kbd>按 Ctrl</kbd><kbd>Enter</kbd>（或 <kbd>Ctrl</kbd>++<kbd>Q</kbd>）而不是 <kbd>Enter</kbd> 将消息排入队列，而不是引导消息。 排队消息会等待当前任务完成，然后作为下一轮运行，而不是折叠到正在进行的任务中。 有关取消带有排队提示的操作的信息，请参阅 [在 GitHub Copilot CLI 中取消操作和回滚更改](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/roll-back-changes#canceling-an-operation)。

借助方向盘，你可以：

* 中断朝错误方向前进的代理。
* 在拒绝工具权限请求时提供即刻反馈。
* 优化或阐明执行过程中的任务范围。

## 后续步骤

若要了解如何使用 Copilot CLI AI 来评审代码更改，请参阅 [使用 GitHub Copilot CLI 请求代码评审](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/agentic-code-review)。