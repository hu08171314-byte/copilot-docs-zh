# GitHub Copilot的安全、治理和网络设置

了解如何控制对 GitHub Copilot数据的访问、保护数据、隔离代理执行和配置网络访问。

## Links

* [GitHub Copilot 的内容排除功能](/zh/copilot/concepts/security-governance-and-network-settings/content-exclusion)

  可以阻止 Copilot 访问某些文件。

* [关于 GitHub Copilot 会话数据](/zh/copilot/concepts/security-governance-and-network-settings/session-data)

  了解什么是会话数据、存储位置、谁可以访问它以及如何对其进行管理。

* [关于 GitHub Copilot 的本地沙盒](/zh/copilot/concepts/security-governance-and-network-settings/about-cloud-and-local-sandboxes)

  本地沙盒提供独立的执行环境，让 Copilot 能够在您的本地计算机上安全地与代码、工具、文件系统和网络资源进行交互。

* [了解 GitHub Copilot CLI 中用于本地沙盒的文件系统策略](/zh/copilot/concepts/security-governance-and-network-settings/understanding-local-sandboxing)

  启用本地沙盒后，在 Copilot CLI 文件系统策略下运行每个沙盒进程或操作，以控制它可以读取和写入的文件和目录。 了解该策略的生成方式以及如何检查它授予的访问权限。

* [关于 GitHub Copilot 的云沙盒](/zh/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes)

  云沙盒是GitHub托管的隔离环境，Copilot在其中运行你的云会话，而不使用你的计算机。

* [GitHub Copilot 云代理的风险和缓解措施](/zh/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations)

  内置的安全保护措施如何缓解Copilot cloud agent已知风险？

* [GitHub Copilot 的网络设置](/zh/copilot/concepts/security-governance-and-network-settings/network-settings)

  可以通过 HTTP 代理连接到 GitHub Copilot 并使用自定义证书。