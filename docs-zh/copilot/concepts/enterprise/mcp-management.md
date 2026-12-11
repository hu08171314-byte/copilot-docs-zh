# 公司中的 MCP 服务器使用情况

你可以管理 MCP 服务器使用情况，为开发人员提供有价值的工具，同时保持安全性和合规性。

模型上下文协议 (MCP) 是一个开放标准，用于定义应用程序与大型语言模型 (LLM) 共享上下文的方式。 MCP 提供了一种将 AI 模型与不同的数据源和工具连接起来的标准化方式，使它们能够更高效地协同工作。

可以通过配置 MCP 策略 GitHub来管理组织中的 MCP 服务器使用情况。

\*\*
Copilot 中的 MCP 服务器\*\*策略定义 MCP 服务器是否可以在所有 Copilot 客户端上运行。 建议启用此策略，并在必要时限制用户可以运行的 MCP 服务器到批准的列表。

此策略也适用于 Copilot 连接器。 由于连接器位于 公开预览 中，因此还必须启用 **编辑器预览功能** 策略。 若要启用它，请参阅 [管理组织中GitHub Copilot的策略和功能](/zh/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies#enabling-copilot-features-and-models-in-your-organization) 或 [管理企业中 GitHub Copilot 的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies#defining-policies-for-your-enterprise)。 在强制实施 MCP 限制的客户端上，如果 **将 MCP 访问限制为注册表服务器** 设为 **仅限注册表**，或者允许列表不包含连接器 URL，则会阻止连接器。 请参阅“[Copilot连接器](/zh/copilot/concepts/customizations/copilot-connectors#enabling-connectors-in-your-organization)”。

## MCP 允许列表

创建允许列表的推荐方法是使用企业的 `managed-settings.json` 文件。 这允许你跨客户端应用无法由用户替代的设置。

或者，可以托管自己的 MCP 注册表，并限制对注册表中的服务器的访问。 但是，此方法的约束力比 `managed-settings.json` 弱。

<div class="ghd-tool rowheaders">

| 方法            | 托管设置文件                                                                                                                                                          | 自定义注册表                                                                                                  |
| ------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| 发布阶段          | 普遍可用                                                                                                                                                            |                                                                                                         |
| 公共预览，未列为优先开发项 |                                                                                                                                                                 |                                                                                                         |
| 易于设置          | 您可以在 GitHub 上托管一个会自动应用到客户端的配置文件。                                                                                                                                | 必须托管自己的注册表，该注册表与 MCP 规范匹配，并提供 HTTPS 请求。                                                                 |
| 强制级别          | 企业范围设置，可由企业团队替代                                                                                                                                                 | 适用于整个企业或单个组织                                                                                            |
| 支持的客户端        | 有关该 `managed-settings.json` 文件支持的客户端，请参阅 [企业管理设置入门](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/get-started)。 计划在不久的将来扩大。 | 请参阅“[MCP 私有注册表强制要求](/zh/copilot/reference/enterprise-administrators/mcp-private-registry-enforcement)”。 |
| 服务器匹配方法       | 基于名称、URL 或 `stdio` 命令进行安全匹配                                                                                                                                     | 仅基于名称或 ID 的匹配安全性较低。 用户可以通过编辑配置文件来绕过限制。                                                                  |

</div>

## 通过插件市场分发 MCP 服务器

如果企业已使用插件市场，则可以将批准的 MCP 服务器配置与相同插件中的技能一起分发。 这样您就可以维护一个自定义目录，而不必为发现功能单独托管 MCP 注册表。

在支持的客户端上，合并以下设置：

* `strictKnownMarketplaces` 限制符合条件的市场源。
* `strictPluginOnlyCustomization` 使用 `mcp` 阻止独立用户和项目 MCP 配置，同时允许符合条件的插件和托管源。

这些源限制不会替换 MCP 服务器允许列表和拒绝列表。 如果需要限制服务器 URL 或命令，请保留这些规则。

在停用注册表策略之前，请验证替换控件是否涵盖每个受影响的客户端和会话类型。 有关设置和迁移步骤，请参阅 [使用企业管理的设置管理插件市场和插件](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/manage-plugin-marketplaces-and-plugins#move-mcp-distribution-from-a-registry-to-a-marketplace)。

## 后续步骤

若要配置 GitHub允许列表，请参阅 [为企业配置 MCP 服务器允许列表](/zh/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist)。

## 延伸阅读

* [支持 GitHub Copilot 策略的界面](/zh/copilot/reference/supported-surfaces-for-policies)
* [为组织或企业配置 MCP 注册表](/zh/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-mcp-registry)