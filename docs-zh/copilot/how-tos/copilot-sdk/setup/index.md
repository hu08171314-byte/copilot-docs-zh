# 设置 Copilot SDK

为用例配置和部署GitHub Copilot SDK。

## Links

* [使用 BYOK Azure托管标识](/zh/copilot/how-tos/copilot-sdk/setup/azure-managed-identity)

  GitHub Copilot SDK 的 BYOK （自带密钥） 支持静态 API 密钥，但Azure部署通常使用托管标识（Microsoft Entra ID），而不是长期密钥。 GitHub Copilot SDK 旨在使用Azure标识 SDK 进行组合，以实现最大的灵活性。 提供一个 Bearer 令牌提供程序回调，以便使用 Azure 标识 SDK API 在需要时获取新的令牌。

* [后端服务设置](/zh/copilot/how-tos/copilot-sdk/setup/backend-services)

  在服务器端应用程序中运行Copilot SDK-API、Web 后端、微服务和后台辅助角色。 CLI 作为一个无头服务器运行，你的后端代码通过网络连接到它。

* [默认设置（随附的 CLI）](/zh/copilot/how-tos/copilot-sdk/setup/bundled-cli)

  Node.js 和.NET SDK 包括 Copilot CLI 作为依赖项 ， 你的应用附带了它所需的一切，无需额外的安装或配置。

* [安装指南](/zh/copilot/how-tos/copilot-sdk/setup/choosing-a-setup-path)

  这些指南将指导你配置特定用例的 Copilot SDK，从个人端项目到为数千个用户提供服务的生产平台。

* [GitHub OAuth 设置](/zh/copilot/how-tos/copilot-sdk/setup/github-oauth)

  让用户使用其GitHub帐户进行身份验证，以便通过应用程序使用Copilot。 这支持个人帐户、组织成员身份和企业标识。

* [在进程中运行Copilot运行时](/zh/copilot/how-tos/copilot-sdk/setup/in-process-runtime)

  进程内托管将本机Copilot运行时加载到应用程序进程中，而不是启动单独的 Copilot CLI 进程。 使用它可以删除子进程管理，同时保留相同的Copilot SDK 会话、事件、工具、挂钩和 JSON-RPC 行为。

* [本地 CLI 设置](/zh/copilot/how-tos/copilot-sdk/setup/local-cli)

  使用特定的 CLI 二进制文件，而不是 SDK 的自动 CLI 管理。 这是一个高级选项-你显式提供 CLI 路径，你负责确保与 SDK 的版本兼容性。

* [多租户与服务器部署](/zh/copilot/how-tos/copilot-sdk/setup/multi-tenancy)

  多用户服务器模式是指在为多个用户、租户、工作区或集成账户提供服务的后端代码中运行 Copilot SDK。 在此设置中，应用程序拥有请求路由和授权，而 SDK 和运行时提供每会话状态、每会话身份验证和显式工具注册，因此一个用户的会话不会继承其他用户的工具或标识。

* [缩放和多租户](/zh/copilot/how-tos/copilot-sdk/setup/scaling)

  将 Copilot SDK 部署设计为可为多个用户提供服务、处理并发会话，并可在整个基础设施中实现横向扩展。 本指南介绍会话隔离模式、缩放拓扑和生产最佳做法。