# 当组织中的GitHub Copilot策略出现冲突时的功能可用性

将 Copilot 策略决策委派给组织会影响具有不同策略的组织授予许可证的用户。

## 关于将策略决策委托给组织

可以为整个企业定义策略，也可以在组织级别设置策略。 请参阅“[针对企业和组织的 GitHub Copilot 策略](/zh/copilot/concepts/enterprise/policies)”。

当企业所有者通过设置“No policy”将策略控制权委托给组织所有者时，某些组织可能会启用一项功能，而另一些组织则禁用该功能。 对于同一 Copilot 功能，具有不同策略的组织可能会向用户授予许可证。

## 如何确定可用性

用户的功能、模型和隐私设置根据授予许可证的任何组织\*\*\*\* 定义的**限制性最低**或Copilot策略进行设置。

* 限制性最低：如果有任一组织启用了某个功能，则此功能在任何组织中都对用户启用\*\*\*\*\*\*\*\*。 这适用于除更敏感的 Copilot 功能之外的所有功能。

* 限制性最高：如果有任一组织禁用了某个功能，则此功能在所有组织中对用户禁用\*\*\*\*\*\*\*\*。 这仅适用于最敏感的 Copilot 功能，例如：使用 API 访问 Copilot 指标。

## 来自多个组织拥有 Copilot 的成员的可用性

<!--The table below uses the following sort order:
    1. Policies with "Most restrictive" at the top in alphabetic order.
    2. Follow with remaining policies in alphabetic order.-->

| Policy                                                                                                 | 可用性匹配项                                          | 详细信息                                                                                            |
| :----------------------------------------------------------------------------------------------------- | :---------------------------------------------- | :---------------------------------------------------------------------------------------------- |
| Copilot 指标 API                                                                                         | 限制性最高的组织                                        | 不适用                                                                                             |
| 非GitHub 存储库的语义索引                                                                                       | 限制最严格的组织（仅当所有组织都显式设为 **已启用** 时才可用；**未配置** 视为禁用） |                                                                                                 |
| [为 GitHub Copilot 对存储库进行索引编制](/zh/copilot/concepts/prompting-and-context/repository-indexing)          |                                                 |                                                                                                 |
| 公共代码匹配建议（隐私政策）                                                                                         | 限制性最高的组织                                        |                                                                                                 |
| [IDE 中的GitHub Copilot](/zh/copilot/concepts/copilot-surfaces/copilot-in-ides#code-suggestions)         |                                                 |                                                                                                 |
| 允许没有 Copilot 许可证的成员在 GitHub.com 中使用 Copilot code review                                                | 限制性最高的组织                                        |                                                                                                 |
| [应用卡片：GitHub Copilot 智能体](/zh/copilot/responsible-use/agents)                                          |                                                 |                                                                                                 |
| Copilot 可以搜索网页                                                                                         | 限制性最低的组织                                        | [应用卡片：GitHub Copilot 对话助手](/zh/copilot/responsible-use/chat)                                    |
| Copilot in the cloud                                                                                   | 限制性最低的组织                                        |                                                                                                 |
| [GitHub.com 和 GitHub Mobile 上的GitHub Copilot](/zh/copilot/concepts/copilot-surfaces/copilot-on-github) |                                                 |                                                                                                 |
| Copilot Chat 在 IDE 中                                                                                   | 限制性最低的组织                                        | [应用卡片：GitHub Copilot 对话助手](/zh/copilot/responsible-use/chat)                                    |
| Copilot IDE 聊天中的代理模式                                                                                   | 限制性最低的组织                                        | [应用卡片：GitHub Copilot 对话助手](/zh/copilot/responsible-use/chat)                                    |
| Copilot code review                                                                                    | 限制性最低的组织                                        |                                                                                                 |
| [应用卡片：GitHub Copilot 智能体](/zh/copilot/responsible-use/agents)                                          |                                                 |                                                                                                 |
| Spark                                                                                                  | 限制性最低的组织                                        |                                                                                                 |
| [应用卡片：GitHub Copilot 智能体](/zh/copilot/responsible-use/agents)                                          |                                                 |                                                                                                 |
| Copilot in GitHub Desktop                                                                              | 限制性最低的组织                                        |                                                                                                 |
| [应用卡片：GitHub Copilot 对话助手](/zh/copilot/responsible-use/chat)                                           |                                                 |                                                                                                 |
| Copilot CLI                                                                                            | 限制性最低的组织                                        |                                                                                                 |
| [应用卡片：GitHub Copilot 智能体](/zh/copilot/responsible-use/agents)                                          |                                                 |                                                                                                 |
| GitHub Copilot app                                                                                     | 限制性最低的组织                                        | [GitHub Copilot 应用](/zh/copilot/concepts/copilot-surfaces/github-copilot-app)                   |
| 编辑器预览功能                                                                                                | 限制性最低的组织                                        |                                                                                                 |
| [GitHub 预发行许可条款](/zh/site-policy/github-terms/github-pre-release-license-terms)                        |                                                 |                                                                                                 |
| Copilot 中的 MCP 服务器                                                                                     | 限制性最低的组织                                        | [为存储库配置 MCP 服务器](/zh/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers) |
| Copilot-生成的提交信息                                                                                        | 限制性最低的组织                                        | [应用卡片：GitHub Copilot 对话助手](/zh/copilot/responsible-use/chat)                                    |

## 面向来自多个企业的 Copilot 成员的可用性

如果用户收到来自多个不同企业的许可证，则最 **严格的** 策略通常适用。 例外情况包括：

* AI 积分付费使用（此项适用于企业，而非用户）
* GitHub Spark

## 后续步骤

* [管理组织中GitHub Copilot的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies)
* [管理企业中 GitHub Copilot 的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies)