# GitHub Copilot 应用的内置技能

使用此参考可查找GitHub Copilot app中提供的内置代理技能。

此页列出了 GitHub 提供的适用于 GitHub Copilot app
的内置代理技能。 它不会列出插件、存储库、组织或个人自定义中的代理技能。

## 中的内置技能 GitHub Copilot app

某些内置技能可用作斜杠命令。 在当前上下文中可用时，可以通过在提示框中键入 `/<skill-id>` 来执行这些命令，例如 `/orchestrate`。 其他内置技能可能会作为特定应用工作流的一部分自动运行，或者在提示中提及相关任务时运行。

| 技能 ID                   | 何时使用                                                                                                                                                                                                        |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `af`                    | 通过搜索 ARD 代理查找器查找可安装的 MCP 服务器、工具、技能和代理。 使用 `/af` 调用此技能。 请参阅“[模型上下文协议 （MCP）](/zh/copilot/concepts/customizations/mcp#agent-finder)”。                                                                          |
| `agent-merge`           | 在为拉取请求启用 Agent Merge 之后，跟进评审注释、失败的检查和合并冲突。 工作流 Agent Merge 会自动调用此技能。 请参阅“[使用 GitHub Copilot 应用管理问题和拉取请求](/zh/copilot/how-tos/github-copilot-app/managing-issues-and-pull-requests#merging-a-pull-request)”。 |
| `create-canvas`         | 在应用侧面板中创建和排查画布扩展中的问题，包括操作、输入、呈现的内容和设置。 使用 `/create-canvas` 调用此技能。 请参阅“[在 GitHub Copilot 应用中使用画布扩展](/zh/copilot/how-tos/github-copilot-app/working-with-canvas-extensions)”。                                 |
| `orchestrate`           | 通过创建和指导子会话来协调跨会话和存储库的工作。 使用 `/orchestrate` 调用此技能。                                                                                                                                                           |
| `pr-stack`              | 创建和管理依赖拉取请求的堆栈，每个层都有一个子请求。 使用 `/pr-stack` 调用此技能。 请参阅“[关于堆叠式拉取请求](/zh/pull-requests/get-started/about-stacked-prs)”。                                                                                         |
| `customize-cloud-agent` | 设置云代理环境，包括 `copilot-setup-steps.yml`预安装的工具和依赖项、运行器和设置。 当提示要求设置或自定义云代理环境时，应用会调用此技能。                                                                                                                          |

## 延伸阅读

* [GitHub Copilot 应用程序的斜杠命令](/zh/copilot/reference/github-copilot-app-reference/slash-commands)
* [自定义 GitHub Copilot 应用](/zh/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
* [代理技能](/zh/copilot/concepts/agents/about-agent-skills)