# 在云中使用Copilot更改的内容

2026 年 10 月 28 日的更新将 Web 和移动端对话以及委派工作统一纳入同一个 Copilot in the cloud 策略下，改变了存储库访问和云会话的管控方式。

<!-- expires 2027-05-30 -->

<!-- At retirement, redirect this article to /copilot/concepts/copilot-surfaces/copilot-on-github. -->

Copilot in the cloud 将对话和委托的工作汇集在一起，并在一次体验 GitHub.com 中 GitHub Mobile协同工作。 开发人员可以询问有关存储库的问题，并在同一对话中请求更改。 2026 年 10 月 28 日更新将这些活动置于一个策略下，使企业能够一起启用和管理它们。 请参阅 [Changelog 中的 GitHub 启动公告](https://blog.github.com/changelog/2026-10-28-work-from-anywhere-with-a-new-connected-copilot-cloud-experience/)。

云沙盒为这项工作提供独立的 GitHub托管环境，而不是使用开发人员的计算机。 开发人员可以并行运行会话，在客户端之间继续会话，并在断开连接时让工作保持运行状态。

通过企业托管设置，可以集中控制云沙盒中的代理自治和第三方数据访问。 防火墙设置为出站网络访问提供单独的控制。

默认情况下，云会话的范围限定为一个组织或用户的个人存储库，并具有控制访问权限的存储库权限。 如果组织需要单一登录（SSO），用户必须使用 SSO 进行身份验证才能访问关联的会话数据。 审核日志记录代理操作并标识发起这些操作的人员。

模型使用情况使用您Copilot计划的AI credits包含限额，而沙盒计算使用帐户包含的计算限额。 通过单独的预算，可以限制模型使用情况和沙盒的额外支出。

## 对于管理员来说，有哪些变化？

* **一个策略控制访问权限。** 该 **Copilot in the cloud** 策略现在涵盖 Web 和移动对话和委派工作。 可以为所有或选定的组织启用它。

* **存储库访问权限控制这两项活动。** 组织当前的仓库选择现在决定了用户可以就哪些仓库进行聊天，以及在哪些仓库中委派工作。 请参阅 [现有设置的迁移方式](#how-your-existing-settings-were-migrated)。

* **云会话具有不同的环境和成本。** 支持的企业托管设置现在也适用于云会话，具体取决于会话的运行位置。 当开发人员可以选择环境时，云沙盒是默认值。 云沙盒使用计费从 2026 年 11 月 23 日开始，独立于模型使用情况。 请参阅 [会话的运行位置](#where-sessions-run)。

## 现有设置是如何迁移的

该 **Copilot in the cloud** 策略取代了有关在 GitHub.com 上聊天、在 GitHub Mobile 上聊天以及将工作分配给 Copilot 的单独策略。 若要查看哪些组织现在可以使用该功能，请查看企业 **AI 控件** 选项卡中的当前策略。如果企业允许组织决定，请在组织的 Copilot 设置中检查策略。

组织的 **存储库访问** 选择已传递。 如果您之前已将某个存储库从委派工作中排除，即使启用了新策略，该存储库仍会保持排除状态。 用户无法在 GitHub.com 或 GitHub Mobile 上与 Copilot 讨论该存储库。

### 如果无法再与 Copilot 存储库聊天

如果已启用云策略，但人员无法就某个仓库聊天，请让组织所有者在组织设置中的**Copilot** > **Cloud**下检查**Repository access**。 若要还原对一个存储库的访问权限，请将其包含在 **所选存储库**中。 无需启用所有存储库或更改企业策略。 请参阅 [配置存储库访问权限](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-copilot-in-the-cloud#disabling-the-cloud-agent-in-your-repositories)。

## 开发人员可以在云会话中执行的操作

云沙盒是托管 GitHub 的独立环境。 例如，开发人员可以在GitHub Mobile中使用`copilot --cloud`启动云会话，断开连接，然后在GitHub.com或Copilot CLI上查看同一会话中建议的更改。 工作会继续在沙盒中进行，而不是在开发者的本地计算机上。 开发人员可以并行运行多个此类会话。

开发人员还可以用于 automations 按计划启动会话或响应存储库事件。 例如，当有人打开问题时，自动化可能会要求 Copilot 调查 bug。

### 会话运行位置

* **默认使用云沙盒：** 云会话可从 GitHub.com、GitHub Mobile、Copilot app、VS Code、Slack 或 Microsoft Teams 中的对话启动。
  Copilot CLI 默认情况下，除非开发人员启动云会话，否则在本地运行。
* **开发人员的选择：** 对于在 Web 或移动设备上启动的存储库任务，环境选取器会显示可用选项。
  **Cloud** 和 **Actions** 都可用时，**Cloud** 是默认选项。 对于需要存储库设置步骤或自承载运行程序的任务，请选择 **Actions**。
* **GitHub Actions仅：** 将问题分配给Copilot或在拉取请求中提及`@copilot`时，会话将在GitHub Actions上运行。

对于工作运行所在的环境，请使用策略参考中的 **沙盒** 或 **GitHub Actions** 列，而不是开发者输入提示词的客户端环境。 请参阅“[支持 GitHub Copilot 策略的界面](/zh/copilot/reference/supported-surfaces-for-policies)”。 有关环境选项和自定义选项，请参阅 [自定义云沙盒会话](/zh/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes#customizing-a-cloud-sandbox-session)。

## 安全和治理的控制

\*\*
Copilot in the cloud
\*\* 策略控制对整个云体验的访问。 可以限制 Copilot 对存储库的访问以及其对工具和集成的使用，而无需禁用该功能。 你无法分别禁用各项单独的功能和使用界面，例如聊天和委派工作、Web 版和移动版，以及 GitHub Actions 会话和云沙盒。

以下默认值并不能反映您的设置是如何迁移的。 如果未配置功能策略，则 **新功能和客户端的默认策略** 可以确定其有效设置。 请参阅 [功能的默认可用性](/zh/copilot/concepts/enterprise/default-availability#default-availability-of-features)。

根据需要限制或监视的内容选择控件：

* **功能访问**：使用 **Copilot in the cloud** 策略来控制企业的访问权限，或让组织决定。 除非受策略限制，否则为符合条件的成员启用该功能。 请参阅 [查看云策略](#review-your-cloud-policy)。

* **存储库访问**：组织所有者使用 **存储库访问权限** 来选择允许聊天和委派工作的存储库。 默认情况下包括所有存储库，除非已设置选择。 请参阅 [还原存储库访问权限](#if-you-can-no-longer-chat-with-copilot-about-a-repository)。

* **工具审批**：交互式云沙盒会话默认使用 assisted permissions。 这些可以批准符合条件的请求来运行命令、访问文件或提取 URL，并提示用户请求仍需要审批的请求。 请参阅“[允许安全命令在未经手动批准的情况下运行](/zh/copilot/concepts/customizations/allowing-safe-commands)”。

  用户可以切换到“全部允许”，除非企业阻止它。 若要防止全面批准，请在企业托管设置中将`permissions.disableBypassPermissionsMode`设置为`"disable"`。 有关控制特定操作的规则，请参阅 [工具权限](/zh/copilot/reference/enterprise-administrators/enterprise-managed-settings#permissions)。

* **外部工具和数据**：模型上下文协议（MCP）服务器允许 Copilot 在存储库外部使用工具和数据。 策略**中的 CopilotMCP 服务器**控制企业或组织的第三方 MCP 访问。 此访问权限默认处于关闭状态。 请参阅 [MCP 策略设置](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies#defining-policies-for-your-enterprise)。

  用户可以添加个人服务器和 GitHub已验证的服务器（连接器）。 安装连接器不会授权其使用：它只能在策略允许的情况下在沙盒会话中运行。 请参阅 [github.com/copilot/customize](https://github.com/copilot/customize)。

* **MCP 服务器限制**：使用 `allowedMcpServers` 和 `deniedMcpServers` 在企业托管设置中限制可在云沙盒中运行的第三方服务器。 可以按服务器名称、URL 或命令进行匹配。 请参阅 [配置允许列表](/zh/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist#defining-an-allowlist-or-denylist)。

  如果没有允许列表，策略允许的服务器可以运行，除非被拒绝。 拒绝规则优先于允许规则。 这些列表涵盖用户和存储库设置，而不是存储库自定义代理配置文件中定义的内置服务器或服务器。

* **出站网络访问**：云沙盒使用代理防火墙，默认启用 **建议允许列表** 。 组织所有者可以配置规则并允许存储库管理员添加自己的规则。 防火墙涵盖的是特定进程，而不是所有网络流量。 请参阅 [防火墙设置和限制](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall#limitations)。

* **Automations**：组织所有者可以使用 **“允许自动化”** 来控制工作是否在其专用和内部存储库中自动启动。 Copilot in the cloud 可用的地方默认允许 Automations。 请参阅 [控制自动化](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-copilot-in-the-cloud#controlling-automations-in-your-repositories)。

* **第三方代理**：企业所有者启用单个代理和**Agent apps**，然后组织所有者选择允许哪些代理。 还必须安装该应用，并启用其代理功能。 请参阅 [“启用代理和应用”](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-agents/manage-copilot-in-the-cloud#enabling-agent-apps-and-third-party-agents)。

* **对存储库数据的访问**：存储库权限和组织单一登录（SSO）要求控制访问权限。 聊天会话默认限定为一个组织或用户的个人存储库。 请参阅 [会话数据和访问权限](#session-data-and-access)。

* **审计可见性**：使用企业审计日志中的 `actor:Copilot` 筛选器来检查代理操作并确定发起者。 日志将这些事件保留 180 天。 请参阅 [查看代理活动](#review-agent-activity)。

* **支出限制**：为云沙盒设置单独的预算 AI credits 。 预算 AI credits 不会对沙盒费用设上限。 请参阅 [“设置支出限制”](#set-spending-limits)。

服务器管理的设置适用于席位由您的企业或其组织提供的人员。 对于例外情况，可以将受支持的设置标记为可替代 **企业团队**，其中包括来自不同组织的人员。 这不是组织级别的异常。 请参阅“[为企业团队覆盖企业托管设置](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/override-settings-for-teams)”。

云沙盒支持 MCP 服务器列表，但不支持插件。
GitHub Actions 会话支持插件，但不会强制执行这些托管服务器列表或沙盒工具批准设置。 请参阅 [客户端支持（按键）](/zh/copilot/reference/enterprise-administrators/enterprise-managed-settings#client-support-by-key)。

## 数据隐私和处理

考虑如何使用会话数据、处理会话数据的位置以及 AI 工具可以访问哪些文件：

* **模型训练**： GitHub 不使用 Copilot Business 或 Copilot Enterprise 提示、代码或输出来训练 AI 模型。 根据用户的设置，个人计划中的数据可用于训练。 请参阅“[GitHub Copilot 的模型托管](/zh/copilot/reference/ai-models/model-hosting)”。

* **托管和数据驻留**：云沙盒会话和快照使用由GitHub托管的基础设施。 模型推理（生成响应的处理）可以使用外部提供程序。 请参阅“[关于 GitHub Copilot 的云沙盒](/zh/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes)”。

  如果企业使用带有数据驻留权的 GitHub Enterprise Cloud，则可以启用策略，以在企业指定的美国或欧盟区域中保留Copilot推理和关联日志。 有关支持的模型、客户端要求和定价更改，请参阅 [拥有数据驻留权的GitHub Copilot](/zh/enterprise-cloud@latest/admin/data-residency/github-copilot-with-data-residency)。

* **内容排除**：内容排除适用于云会话，但不是文件系统安全边界。 不保证第三方 MCP 服务器或客户端遵守这些排除项。 将权限和其他访问控制与排除项一起使用。 请参阅“[GitHub Copilot 的内容排除功能](/zh/copilot/concepts/security-governance-and-network-settings/content-exclusion)”。

### 会话数据和访问

默认情况下，聊天会话的范围限定为一个组织的存储库或用户的个人存储库。 如果组织需要 SSO，则用户必须使用 SSO 进行身份验证才能访问与其存储库关联的会话数据。 如果没有对存储库的写入访问权限，用户对该存储库的会话是只读的。

默认情况下，云沙盒会话未共享。 相比之下，用于工作的 GitHub Actions 会话日志对有权访问存储库的人员可见。 请参阅“[关于 GitHub Copilot 会话数据](/zh/copilot/concepts/security-governance-and-network-settings/session-data)”。

## 查看代理活动

在企业审核日志中使用 `actor:Copilot`，查找创建拉取请求等操作。 该 `user` 字段标识发起操作的人员。 当某个事件由代理会话导致时，`agent_session_id` 会将其关联到该会话。 这些是操作记录，而不是文字记录。 请参阅“[代理的审计日志事件](/zh/copilot/reference/enterprise-administrators/agentic-audit-log-events)”。

可以通过企业审计日志 API 检索事件。 对于超过审核日志 180 天的历史记录，请将事件流式传输到安全信息和事件管理 （SIEM） 平台。 请参阅 [在企业中使用审核日志 API](/zh/enterprise-cloud@latest/admin/monitoring-activity-in-your-enterprise/reviewing-audit-logs-for-your-enterprise/using-the-audit-log-api-for-your-enterprise) 和 [查看 GitHub Copilot 的审核日志](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/review-audit-logs)。

若要衡量采用情况，而不是检查单个操作，请参阅 [“按用户划分”报告字段](/zh/copilot/reference/copilot-usage-metrics/copilot-usage-metrics#per-user-report-fields)。

## 设置支出限额

模型使用会消耗 AI credits。
Copilot Business 和 Copilot Enterprise 共享一个额度池。 若要限制额度使用量或超出共享额度池的支出，请参阅 [基于使用情况的计费预算](/zh/copilot/concepts/billing-and-usage/organizations-and-enterprises/budgets)。

沙盒费用涵盖会话运行时的计算和内存，以及停止时的快照存储。 对于使用存储库的会话，将向其所有者收费。 对于没有存储库的会话，将按所选所有者计费;如果未选择所有者，则为用户的个人帐户计费。 计算和内存会占用帐户包含的计算额度，并与符合条件的 GitHub Actions Runner 共享。

设置单独的产品级或 SKU 级云沙盒预算。 选择**当达到预算限制时停止使用**，以在预算达到 100% 时阻止预算范围内的其他沙盒使用。 请参阅“[适用于 GitHub Copilot 的云和本地沙盒的计费](/zh/billing/concepts/product-billing/cloud-and-local-sandboxes)”。

## 查看云策略

在企业的 **AI 控制** 选项卡中，查看 **Copilot in the cloud**。 若要将其推广到企业子集，请选择 **“为所选组织启用”**，然后让这些组织所有者查看 **存储库访问权限**。 请参阅“[为企业或组织管理云中的GitHub Copilot](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-agents/manage-copilot-in-the-cloud)”。

<!-- end expires 2027-05-30 -->