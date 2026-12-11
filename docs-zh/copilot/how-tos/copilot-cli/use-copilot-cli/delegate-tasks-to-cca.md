# 将任务委派给 Copilot

使用自动驾驶模式或 /delegate 斜杠命令，使 Copilot 自动地替你工作。

Copilot CLI 提供两种方式让 Copilot 自主工作：**自动驾驶模式**和\*\*`/delegate`命令\*\*。 两者都允许你交出任务，但它们在工作发生的地方有所不同：

* **Autopilot 模式** 在 CLI 会话中本地运行。 当你授予 autopilot 完全权限后，Copilot 便会持续执行任务，而无需中途停下来请求你的输入。 本地计算机可以执行工作，并且可以实时监视进度。 当您想要无需动手地进行本地执行时，请使用 autopilot。

* **`/delegate`** 将任务推送到 Copilot cloud agent 上的 GitHub。 该工作在远程运行：Copilot 创建分支，打开草稿拉取请求，并在后台工作。 当您希望完全移交任务并在关闭本地计算机的情况下继续运行时，请使用`/delegate`。

## 安装 autopilot，以便在本地计算机上自动完成任务。

可通过两种方法使用 autopilot 模式：

* **交互：** 在交互式会话中，按 <kbd>Shift</kbd>+<kbd>Tab</kbd> ，直到状态栏中显示“autopilot”。 如果系统提示选择 Autopilot 模式的权限，请允许完全权限，然后输入提示。
* **以编程方式：** 直接在命令中传递 CLI 提示，并包含 `--autopilot` 选项。 例如，若要使用具有完全权限的 Autopilot 模式，将其限制为 10 个延续，请输入 `copilot --autopilot --yolo --max-autopilot-continues 10 -p“你的提示在这里”`。

有关详细信息，请参阅“[在 GitHub Copilot CLI 中使用 Autopilot 模式](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/use-autopilot-mode)”。

## 将任务委托给 Copilot cloud agent

可以使用 `/delegate` 斜杠命令在 GitHub 上将任务委托给 Copilot cloud agent，然后输入提示：

```shell
/delegate complete the API integration tests and fix any failing edge cases
```

或者，在提示前面添加 `&` 以委托它。

```shell
& complete the API integration tests and fix any failing edge cases
```

Copilot 会要求将你所有未暂存的更改作为检查点提交到它创建的新分支中。
Copilot cloud agent 会打开草稿拉取请求，在后台进行更改，并请求你进行评审。

默认情况下，合并请求面向当前分支。 若要以其他分支为目标，请在 `--base BRANCH-NAME` 后面添加 `/delegate`。 例如：

```shell
/delegate --base main complete the API integration tests and fix any failing edge cases
```

Copilot 会话开始后，会提供 GitHub 上的拉取请求和智能体会话链接。

## 后续步骤

若要了解如何调用专为特定任务定制的专用代理（如代码评审、文档或安全审核），请参阅 [调用自定义代理](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/invoke-custom-agents)。