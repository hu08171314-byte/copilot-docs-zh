# 在 GitHub Copilot CLI 中安排提示

使用 /every 和 /after 斜杠命令，按定期计划或在指定延迟后向 Copilot 提交提示。

在交互式 Copilot CLI 会话中，可以计划自动提交提示。 如果要 Copilot 定期重复任务或在延迟后执行一次性任务，而无需记住手动提交提示，这非常有用。

为此提供了两个斜杠命令：

* `/every` — 安排提示**重复发送**，可按固定时间间隔发送，或按由 Copilot 确定的频率发送。
* `/after` — 安排在指定时间段后发送 **一次**的提示。

这两个命令仅在交互式 Copilot CLI 会话中可用：仅当创建它们的会话正在运行时，计划才会触发。 有关在未打开任何会话时按计划运行 Copilot CLI 的方法，请参阅本文末尾的 [从外部计划程序运行提示](#running-a-prompt-from-an-external-scheduler)。

## 使用 `/every` 安排重复提示

在交互式 Copilot CLI 会话中，输入 `/every`，后面跟上要提交的提示词。 若要使用固定间隔，请在提示符之前包括该间隔。

```copilot
/every [INTERVAL] PROMPT
```

如果指定间隔，则在间隔过后提交提示，然后再次按相同的节奏提交，直到删除计划条目或结束交互式 CLI 会话。

### 示例

```copilot
/every 1h run the test suite and summarize any new failures
```

```copilot
/every 30m check for new comments on my open pull requests
```

> [!NOTE]
> `/loop` 是 . 的 `/every`别名。 因此，可以输入 `/loop` ，而不是 `/every`，如果你愿意，效果是相同的。

### 自定进度计划

如果你使用带有提示的 `/every`，但未设置间隔或时间，例如 `/every keep checking the deployment and let me know once it's healthy`，Copilot 会创建一个自定节奏的计划，而不会报错。 每次运行后， Copilot 根据任务决定何时再次运行提示，而不是按照固定间隔运行，一旦它决定没有待观察内容，就会自行停止。 由于模型会自行选择执行频率，自定频率计划的运行频率可能高于或低于固定间隔计划，因此请留意其运行情况；如果其运行次数超过您的预期，请将其删除（如 [管理计划提示](#managing-scheduled-prompts)中所述）。

## 使用 `/after` 设置一次性提示

键入 `/after`，后跟延迟时间和要提交的提示：

```copilot
/after DELAY PROMPT
```

在延迟时间结束后，该提示会触发一次，随后从调度列表中移除。

> [!NOTE]
> `/after` 不支持自定进度计划。 如果将提示传递给 `/after`，则必须提供延迟或时间值。

### 示例

```copilot
/after 30m Give me details of changes to README.md made in the last 30 minutes
```

```copilot
/after 10m Check that the address finder is visible on example.com/register
```

## 安排技能

你可以使用 `/every` 和 `/after` 为技能设置计划。 为此，可以使用斜杠命令显式引用技能，也可以使用自然语言告诉 Copilot 运行技能。

> [!NOTE]
> 只有用户可调用的技能和部分内置斜杠命令可以设为计划任务。 启动独立工作（如`/plan`、`/review`或`/research``/security-review`）的命令是可计划性的。 更改会话或配置的命令（例如 `/model`、`/clear`、`/compact`、`/sandbox` 或 `/permissions`）、仅显示信息的命令（如 `/usage` 或 `/context`），以及管理调度本身的命令（`/every` 和 `/after`）都无法设为计划任务；当你尝试这样做时，Copilot 会拒绝这些命令。

### 示例

```copilot
/after 2h Use the docx skill to create a new file summarizing recent changes to this repo
```

```copilot
/every 1d /refactor-plan Adjust the architecture of this project to improve the responsiveness of the client UI
```

## 间隔和延迟语法

| 后缀  | 单位      | 示例    |
| --- | ------- | ----- |
| `s` | seconds | `30s` |
| `m` | minutes | `5m`  |
| `h` | hours   | `2h`  |
| `d` | days    | `1d`  |

指定数字持续时间时，请始终包含后缀。 单独的数字（例如 `/every 30 remind me to check for Slack messages`）不会被识别为间隔。

对于固定间隔，最小值为 **10 秒** ，最大值为 **1 天** （24 小时）。

还可以使用纯语言描述计时，而不是使用持续时间，例如， `/after at 3pm push the release`或 `/every day at 9am post the standup`。
Copilot 使用模型来解释短语，然后根据该短语创建计划。

## 识别会话中已安排的提示

当计划提示被触发时，Copilot 会在提示前加上诸如 `[Scheduled prompt #4]` 之类的文本，以便将其与您自己键入的提示区分开来。

可以使用 ID 取消计划。 例如，通过输入 `stop prompt 4`。

## 管理定时提示

若要列出当前会话的活动计划，请键入 `/every` 或 `/after` 不使用参数。

若要删除计划，请使用键盘上的箭头键在列表中移动，然后选择要删除的计划，然后按 <kbd>x</kbd>。

按 <kbd>Esc</kbd> 退出计划列表。

## 关闭并重新打开会话时会发生什么情况

计划提示仅限于其创建时所在的会话，并且只有在该会话运行期间才会被触发。

重新打开会话（使用 `--continue` 或 `--resume` 命令行选项）时，将还原计划。 对于使用固定间隔创建的定期计划，从重新打开会话的那一刻开始测量下一次运行之前的等待时间。

`/after`以延迟方式创建的计划会在重新打开会话时重新开始该延迟。 为绝对时间创建的计划保留其原始目标时间。 如果这段时间是在会话关闭期间过去的，那么在你重新打开会话后，系统会立即提交提示词。

## 从外部调度程序运行提示

`/every` 和 `/after` 命令仅在交互式 Copilot CLI 会话处于打开状态时运行。 如果你希望某个提示即使在没有活动会话时也能按计划运行，可以通过外部计划程序运行 Copilot CLI，例如在 macOS 或 Linux 上使用 **cron**，或在 Windows 上使用 **任务计划程序**。

若要以编程方式运行 Copilot CLI ，请使用语法 `copilot -p "YOUR PROMPT"`。 CLI 在不显示交互式界面的情况下处理提示，然后退出。

这对于以下任务非常有用：

* **夜间维护** - 例如，每晚针对某个分支上的最新更改运行测试套件，并将摘要发布到跟踪问题。
* **定期依赖项检查** - 例如，打开每周拉取请求来更新依赖项，并针对结果运行测试套件。
* **计划报告** - 例如，生成分配给你的新问题或拉取请求的每日摘要，以及通过电子邮件发送或将其发布到聊天频道。

有关详细信息，请参阅“[以编程方式运行GitHub Copilot CLI](/zh/copilot/how-tos/copilot-cli/automate-copilot-cli/run-cli-programmatically)”。

## 延伸阅读

* [GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#slash-commands-in-the-interactive-interface)