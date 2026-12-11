# 使用深层链接打开 GitHub Copilot 应用

使用深层链接从终端、票证和内部工具启动 GitHub Copilot app ，以便用户可以直接跳入正确的存储库、拉取请求、自动化或会话。

深度链接可帮助人们在 GitHub Copilot app 中减少上下文切换，更快开始工作。 例如，可以共享启动提示、在 markdown 文件中包括指向应用的链接、从终端脚本启动应用，或添加一个按钮以在外部工具中打开应用。

可以从浏览器链接打开 GitHub Copilot app，该链接将应用程序链接包装在托管启动程序中。 托管启动器会在可能时打开应用；如果浏览器无法将控制权交给该应用，则会显示后备页面。 有关支持的应用链接的完整列表，请参阅 [“可用应用链接](#available-app-links)”。

## 为何使用深层链接

如果要直接从网页或工作流移动到应用中的特定页面或任务，请使用深层链接。 常见用例包括：

* 使用预先填充的启动提示启动会话。
* 共享自动化提示，以便团队成员可以快速打开和重复使用它们。
* 在内部文档或 Markdown 文件中添加启动按钮以打开常见工作流。
* 从终端命令或脚本作为本地工作流的一部分启动应用。
* 从第三方产品（如问题或票证系统）打开应用程序。

## 启动器 URL 格式

将托管启动器 URL 与查询参数中 `open` 编码的完整应用链接配合使用。 托管启动器会在可能时打开应用；如果浏览器无法将控制权交给该应用，则会显示后备页面。

```text
https://github.com/copilot/app/launch?open=ENCODED_APP_LINK
```

使用 `encodeURIComponent`编程语言或等效语言对完整的应用链接进行编码。 如果应用链接包含查询参数，在编码完整的应用链接 `open`之前，请对这些查询参数值进行编码。

例如，若要打开存储库，应用链接为：

```text
ghapp://github.com/OWNER/REPO
```

将其编码到启动器 URL 中后，就变成：

```text
https://github.com/copilot/app/launch?open=ghapp%3A%2F%2Fgithub.com%2FOWNER%2FREPO
```

公共链接应使用官方 `ghapp://` 计划。 应用还接受 `github-app://` 并 `gh://` 链接以保持兼容性，但生成的链接和记录的链接应使用 `ghapp://`。

## 打开存储库或工作项

若要在 GitHub Copilot app 中打开某个页面，请使用要打开页面的应用链接构建启动器 URL。

* 若要打开存储库，请使用以下应用链接：

   ```text
   ghapp://github.com/OWNER/REPO
   ```

   将其编码到启动器 URL 中后，就变成：

   ```text
   https://github.com/copilot/app/launch?open=ghapp%3A%2F%2Fgithub.com%2FOWNER%2FREPO
   ```

* 若要提交问题，请使用此应用链接：

   ```text
   ghapp://github.com/OWNER/REPO/issues/NUMBER
   ```

   将其编码到启动器 URL 中后，就变成：

   ```text
   https://github.com/copilot/app/launch?open=ghapp%3A%2F%2Fgithub.com%2FOWNER%2FREPO%2Fissues%2F123
   ```

* 若要打开拉取请求，请使用以下应用链接：

   ```text
   ghapp://github.com/OWNER/REPO/pull/NUMBER
   ```

   将其编码到启动器 URL 中后，就变成：

   ```text
   https://github.com/copilot/app/launch?open=ghapp%3A%2F%2Fgithub.com%2FOWNER%2FREPO%2Fpull%2F123
   ```

* 若要恢复代理任务，请使用以下应用链接：

   ```text
   ghapp://github.com/OWNER/REPO/tasks/TASK_ID
   ```

   将其编码到启动器 URL 中后，就变成：

   ```text
   https://github.com/copilot/app/launch?open=ghapp%3A%2F%2Fgithub.com%2FOWNER%2FREPO%2Ftasks%2FTASK_ID
   ```

   将 GitHub 任务 ID 用于 `TASK_ID`。 不要对恢复GitHubCopilot代理任务的链接使用运行时会话 ID 或应用本地会话 URL。

## 打开会话

若要从深层链接启动新会话，请使用 `ghapp://session/new` 查询参数来预填充存储库、分支、拉取请求、提示或模式。 有关可用参数，请参阅 [会话参数](#session-parameters)。

例如，若要使用存储库和启动提示启动新的交互式会话，请使用以下应用链接：

```text
ghapp://session/new?repo=OWNER%2FREPO&mode=interactive&prompt=Investigate%20failing%20tests
```

将其编码到启动器 URL 中后，就变成：

```text
https://github.com/copilot/app/launch?open=ghapp%3A%2F%2Fsession%2Fnew%3Frepo%3DOWNER%252FREPO%26mode%3Dinteractive%26prompt%3DInvestigate%2520failing%2520tests
```

若要在不选择存储库的情况下准备提示，请省略`repo`并提供 `prompt` 或 `agent`：

```text
ghapp://session/new?prompt=Investigate%20failing%20tests
```

将其编码到启动器 URL 中后，就变成：

```text
https://github.com/copilot/app/launch?open=ghapp%3A%2F%2Fsession%2Fnew%3Fprompt%3DInvestigate%2520failing%2520tests
```

在你确认打开该链接后，应用将打开未选择任何存储库的新会话页面。 提供的提示将替换新会话页上的任何未发送提示。 在查看并提交提示之前，不会发送任何内容。

### 会话参数

链接`ghapp://session/new``ghapp://session/new/OWNER/REPO`接受这些查询参数。

| 参数 | 必需 | 备注 |
| --- | --- | --- |
| `repo` | 必需，除非存储库位于路径中，或者链接提供不带特定于存储库的参数的 `prompt` 或 `agent` | 
`OWNER/REPO` 格式的存储库。 特定于存储库的参数（例如 `pr` 和 `branch`）需要存储库。 |
| `pr` | 否 | 拉取请求编号为正数。 不能与 `branch` 组合。 |
| `branch` | 否 | 新会话的基础分支。 不能与 `pr` 组合。 |
| `prompt` | 否 | 启动提示。 不要在 URL 中包含机密或敏感用户内容。 |
| `mode` | 否 | 
`plan`、`interactive`、或`autopilot`之一。 |
| `agent` | 否 | 自定义代理 ID 或名称。 仅在没有存储库时受支持。 |

## 创建项目

单击“**允许**”后，使用`ghapp://project/new`创建新的持久 Project。 此链接不会打开现有项目。

```text
ghapp://project/new?name=Release&repo=OWNER%2FREPO
```

将其编码到启动器 URL 中后，就变成：

```text
https://github.com/copilot/app/launch?open=ghapp%3A%2F%2Fproject%2Fnew%3Fname%3DRelease%26repo%3DOWNER%252FREPO
```

所有参数都是可选的：

| 参数 | 备注 |
| --- | --- |
| `name` | Project 名称，最多 40 个字符。 |
| `color` | 
`neutral`、`green`、`blue`、`violet`、`pink`、`red`、`orange` 或 `yellow` 其中之一。 |
| `icon` | Lucide 图标名称，例如 `Rocket` 或 `BookOpen`。 |
| `repo` | 用于克隆并为项目设置的存储库，采用 `OWNER/REPO` 格式。 对多个存储库重复此参数。 |
| `prompt` | 启动提示在审批后运行，即使没有存储库也是如此。 不要在 URL 中包含机密或敏感用户内容。 |

如果没有提示，Project 将设置任何提供的存储库。 在没有提示或存储库的情况下，它将提供存储库设置。

## 选择模型

使用 `ghapp://?select_model=MODEL_ID` 在应用中打开新的会话页，并在确认后选择已启用的模型。 将其替换为该模型的 ID，或者使用 `auto` 选择 Copilot Fusion 或自动，具体取决于你的应用设置：

```text
ghapp://?select_model=auto
```

将其编码到启动器 URL 中后，就变成：

```text
https://github.com/copilot/app/launch?open=ghapp%3A%2F%2F%3Fselect_model%3Dauto
```

这只会更改模型选择。 它保留未发送的新会话草稿和当前的自动工作层，并且不会创建会话或发送提示。 模型选择链接适用于本地或工作树会话，而不是云会话。 如果请求的模型不可用或被策略禁用，应用会显示错误，而不是选择另一个模型。

## 打开自动化功能

若要打开自动化或从深层链接创建新的自动化草稿，请使用自动化应用链接。 有关创建新自动化草稿时可用的参数，请参阅 [自动化参数](#automation-parameters)。

* 若要打开“自动化”页，请使用以下应用链接：

   ```text
   ghapp://automations
   ```

   将其编码到启动器 URL 中后，就变成：

   ```text
   https://github.com/copilot/app/launch?open=ghapp%3A%2F%2Fautomations
   ```

* 若要打开新的自动化草稿，请使用以下应用链接：

   ```text
   ghapp://automations/new?name=Daily%20triage&trigger=daily&time=09%3A00&prompt=Summarize%20new%20issues
   ```

   将其编码到启动器 URL 中后，就变成：

   ```text
   https://github.com/copilot/app/launch?open=ghapp%3A%2F%2Fautomations%2Fnew%3Fname%3DDaily%2520triage%26trigger%3Ddaily%26time%3D09%253A00%26prompt%3DSummarize%2520new%2520issues
   ```

* 若要打开现有自动化，请使用以下应用链接：

   ```text
   ghapp://automations/AUTOMATION_ID
   ```

   将其编码到启动器 URL 中后，就变成：

   ```text
   https://github.com/copilot/app/launch?open=ghapp%3A%2F%2Fautomations%2FAUTOMATION_ID
   ```

* 若要打开云端自动化，请先将 `mode=cloud` 添加到应用链接前面，再对其进行编码：

   ```text
   ghapp://automations/AUTOMATION_ID?mode=cloud
   ```

   将其编码到启动器 URL 中后，就变成：

   ```text
   https://github.com/copilot/app/launch?open=ghapp%3A%2F%2Fautomations%2FAUTOMATION_ID%3Fmode%3Dcloud
   ```

### 自动化参数

该 `ghapp://automations/new` 链接将打开新的自动化对话框。 在用户查看对话框并在应用中确认之前，它不会创建自动化。 不要在 URL 中嵌入的提示中包含机密或敏感用户内容。

| 参数 | 适用对象 | 备注 |
| --- | --- | --- |
| `name` | `ghapp://automations/new` | 自动化名称。 |
| `prompt` | `ghapp://automations/new` | 自动化提示。 不要在 URL 中包含机密或敏感用户内容。 |
| `trigger` | `ghapp://automations/new` | 其中之一为`manual`、`hourly`、`daily`或`weekly`。 无效值会被忽略。 
`interval` 也接受为别名。 |
| `time` | `ghapp://automations/new` | 
`HH:mm` 采用本地 24 小时制格式的时间。 可用于 `daily` 和 `weekly` 触发器。 当所有条目共享同一分钟时，每日触发器也接受逗号分隔或重复的时间，例如 `time=08:00,13:00`。 无效值会被忽略。 |
| `day` | `ghapp://automations/new` | 每周日期（`0`-`6``0`= 星期日）或工作日名称。 无效值会被忽略。 
`schedule_day` 也被接受为别名，周触发器接受逗号分隔或重复的值，如 `schedule_day=1,3,5`。 |
| `mode` | 
`ghapp://automations/AUTOMATION_ID` 和 `ghapp://automations/AUTOMATION_ID/RUN_ID` | 将 `cloud` 用于云自动化。 省略它，或对本地自动化使用 `local`。 |

## 打开插件流

若要从深层链接打开插件安装或市场流，请使用插件应用链接。 有关可用参数，请参阅 [插件参数](#plugin-parameters)。

例如，若要使用预填充的源打开插件安装表单，请使用以下应用链接：

```text
ghapp://plugins/install?source=my-plugin%40acme
```

将其编码到启动器 URL 中后，就变成：

```text
https://github.com/copilot/app/launch?open=ghapp%3A%2F%2Fplugins%2Finstall%3Fsource%3Dmy-plugin%2540acme
```

### 插件参数

插件链接打开“ **自定义** ”页，其中包含预先填充的表单。 在用户确认应用之前，他们不会安装插件或添加市场。

| Link | 参数 | 必需 | 备注 |
| --- | --- | --- | --- |
| `ghapp://plugins/install` | `source` | 是的 | 采用 `PLUGIN@MARKETPLACE` 格式的插件源。 对该值进行 URL 编码，例如 `source=my-plugin%40acme`。 |
| `ghapp://plugins/marketplace/add` | `source` | 是的 | 将应用市场源指定为 `OWNER/REPO` 或 Git URL。 对该值进行 URL 编码，例如 `source=acme%2Fplugins`。 |

## 可用的应用链接

以下应用链接可以包装在托管启动器中。 当应用打开链接时，将保留查询字符串和哈希。

| 应用链接形状 | 打开次数 | 备注 |
| --- | --- | --- |
| `ghapp://` | 新增内容 | 打开 **“新建** ”视图以启动新会话。 |
| `ghapp://?select_model=MODEL_ID` | 新会话页上的模型选择 | 在选择所请求的模型之前显示确认提示。 请参阅 [“选择模型”](#select-a-model)。 |
| `ghapp://project/new` | 新建项目 | 在创建持久 Project 之前显示确认提示。 请参阅 [“创建项目](#create-a-project)”。 |
| `ghapp://chats` | 聊天 | 打开聊天。 |
| `ghapp://mywork` | 我的工作 | 在“我的工作”中打开问题和拉取请求。 |
| `ghapp://github.com/OWNER/REPO` | 存储库设置 | 打开或克隆存储库。 |
| `ghapp://github.com/OWNER/REPO/issues/NUMBER` | 问题 | 当存储库已连接到应用时，将在应用中打开问题。 |
| `ghapp://github.com/OWNER/REPO/pull/NUMBER` | 拉取请求 | 当存储库已连接到应用时，在应用中打开拉取请求。 保留可选的尾随路径段。 |
| `ghapp://github.com/OWNER/REPO/tasks/TASK_ID` | 代理任务 | 
GitHub Copilot恢复代理任务。 请使用GitHub任务 ID，而不是应用内会话 ID。 |
| `ghapp://automations` | Automations | 打开自动化功能。 |
| `ghapp://automations/new` | 新自动化草稿 | 打开新的自动化对话框，其中预先填充了支持的查询参数。 请参阅 [自动化参数](#automation-parameters)。 |
| `ghapp://automations/AUTOMATION_ID` | 自动化 | 默认情况下，打开本地自动化。 为云自动化添加 `?mode=cloud` 。 |
| `ghapp://automations/AUTOMATION_ID/RUN_ID` | 自动化运行 | 默认情况下开启本地自动化运行。 为云自动化运行添加 `?mode=cloud` 。 |
| `ghapp://recent` | 最近使用的工作区 | 打开最近的工作区。 |
| `ghapp://sessions/SESSION_ID` | 应用会话 | 打开应用本地工作区或会话。 请勿使用此形状来恢复 GitHub Copilot 智能体任务。 |
| `ghapp://clone/OWNER/REPO` | 存储库设置 | 在克隆或打开存储库设置之前显示确认。 |
| `ghapp://repo/OWNER/REPO` | 存储库设置 | 在克隆或打开存储库设置之前显示确认。 |
| `ghapp://session/new` | 新会话 | 在创建存储库会话或在没有存储库的情况下准备草稿之前显示确认。 请参阅 [会话参数](#session-parameters)。 |
| `ghapp://session/new/OWNER/REPO` | 存储库的新会话 | 在为存储库创建会话之前显示确认。 请参阅 [会话参数](#session-parameters)。 |
| `ghapp://plugins/install` | 插件安装表单 | 显示确认，然后打开“ **自定义** ”，其中预填充了安装表单。 请参阅 [插件参数](#plugin-parameters)。 |
| `ghapp://plugins/marketplace/add` | 插件市场表单 | 显示确认，然后打开“**自定义**”，并预先填好市场表单。 请参阅 [插件参数](#plugin-parameters)。 |