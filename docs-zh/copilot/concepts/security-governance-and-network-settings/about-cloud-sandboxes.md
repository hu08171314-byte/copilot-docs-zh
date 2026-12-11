# 关于 GitHub Copilot 的云沙盒

云沙盒是GitHub托管的隔离环境，Copilot在其中运行你的云会话，而不使用你的计算机。

## 关于云沙盒

云沙盒是GitHub为Copilot会话创建的隔离 Linux 环境。 在一个或多个存储库中工作时， Copilot 将每个存储库克隆到沙盒中，然后运行命令和测试，并在其中进行更改。 由于会话不在你的计算机上运行，你可以并行运行多个会话而不使用本地资源，并且在Copilot工作时无需保持连接。

你无需自行创建或管理云沙盒。 当你启动在云中运行的会话时，GitHub会创建一个云沙盒。

### 跨客户端继续会话

由于云沙盒会话在GitHub托管的基础结构中运行，你可以在任何客户端上接续Copilot会话，无论该会话最初是在哪里启动的。 这使工作流更加灵活，无需复制文件或重新安装依赖项。

### 卸载计算密集型工作流

可以在云中并行运行多个 Copilot 会话，而无需使用本地资源。 这样既能让本地环境保持轻量和响应迅速，又能扩展由代理驱动的工作负载。

## 云沙盒和本地沙盒

云沙盒和本地沙盒解决了不同的问题。 云沙盒将整个会话从你的计算机移出。 本地沙盒将会话保留在您的计算机上，但会限制 Copilot 可以访问哪些资源。

> [!NOTE]
> 云沙盒和本地沙盒是单独的技术。 云沙盒是一个由 GitHub 托管并运行整个会话的环境。 本地沙盒机制是你自己的计算机上的一组操作系统限制。 一方的设置、策略和命令不适用于另一方。

|                                   | 云沙盒                                                                                                                            | 本地沙盒机制                                             |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------- |
| Copilot运行的位置                      | 在 GitHub 托管的独立 Linux 环境中                                                                                                       | 在你的计算机上                                            |
| 它的用途                              | 在不使用你的计算机的情况下运行会话                                                                                                              | 限制 Copilot 的命令在你的计算机上可以访问哪些资源                      |
| 使用场景                              | 你使用 Copilot 在 GitHub 网站、GitHub Mobile、Slack、Microsoft Teams、GitHub Copilot app、Visual Studio Code、JetBrains IDEs 和 Copilot SDK |                                                    |
| 上启动的云会话                           |                                                                                                                                |                                                    |
| Copilot CLI 和该 GitHub Copilot app |                                                                                                                                |                                                    |
| 如何开始使用它                           | 没有单独的设置。 当你使用在其中运行的Copilot功能时，它可用。                                                                                             | 在Copilot CLI或GitHub Copilot app中开启它，或者你的企业可以要求使用它。 |

有关本地沙盒的更多信息，请参阅 [关于 GitHub Copilot 的本地沙盒](/zh/copilot/concepts/security-governance-and-network-settings/about-cloud-and-local-sandboxes)。

## Copilot使用云沙盒的位置

默认情况下，当您从以下任一位置启动 Copilot 时，它会在云沙盒中运行一个云会话：

* 网站上的聊天界面GitHub

* GitHub Mobile

* Slack 和 Microsoft Teams

* GitHub Copilot app

* Visual Studio Code

* Copilot SDK中的云会话

在 Copilot CLI默认情况下，会话在计算机上运行。 还可以在云沙盒中启动会话。 请参阅[“从Copilot CLI启动云会话”](#starting-a-cloud-session-from-copilot-cli)。

在 JetBrains IDEs
中，你可以选择在云沙盒 (Copilot) 中运行会话。 请参阅“[在 IDE 中向 GitHub Copilot 提问问题](/zh/copilot/how-tos/copilot-in-your-ide/chat-with-copilot/chat-in-ide?tool=jetbrains#running-a-session-in-a-cloud-sandbox)”。

## 选择 Copilot 的运行位置

Copilot 可以在以下环境之一中运行会话：

* **云**：Copilot 在托管 GitHub 的云沙盒中运行会话。
* **操作**：Copilot cloud agent 在 GitHub Actions 作业中运行会话，可在 GitHub 托管的运行程序或您配置的运行程序上运行。

会话也可以在你自己的计算机上运行，例如在Copilot CLI或GitHub Copilot app中。 这些会话不使用云沙盒。

在可以选择**云**或**Actions**的位置，**云**是默认选项。 在会话启动时选择环境，之后无法更改它。 若要使用不同的环境，请启动一个新会话。

选择方式以及可从中选择的环境取决于从中启动会话的客户端。 有关每个客户端中的步骤，请参阅 [启动GitHub Copilot会话](/zh/copilot/how-tos/use-copilot-agents/cloud-agent/start-copilot-sessions)。

如果你的存储库依赖仅在GitHub Actions上有效的自定义内容，例如设置步骤、更大的运行器或自托管运行器，或 Windows 开发环境，请选择**Actions**。 否则，请使用 **Cloud**。 有关详细信息，请参阅 [自定义云沙盒会话的方法](#customizing-a-cloud-sandbox-session)。

## 从 Copilot CLI 启动云会话

若要在云沙盒中启动 Copilot CLI 会话，请运行：

```shell copy
copilot --cloud
```

`--cloud`命令行选项在云沙盒中启动交互式Copilot CLI会话。 你可以提示 Copilot 执行任务、运行 shell 命令并迭代修改代码，就像在本地会话中一样。
Copilot 运行的命令是在云沙盒中执行，而不是在本地计算机上执行。

该 `--cloud` 选项仅适用于使用该选项启动的会话。 若要在云沙盒中运行另一个会话，请再次启动 `--cloud` CLI。
`--cloud`只能用于交互式会话，因此不能将其与`-i`或`-p`选项结合使用。

## 会话生命周期

返回到会话时，会恢复到之前状态，文件和未完成的工作都会保留。 当会话停止时，云沙盒会保留其状态的快照，以便你可以从上次停止的地方继续。

## 隔离和网络访问

每个云沙盒都独立于计算机和其他会话。 由于会话未在您的计算机上运行，因此 Copilot 在云沙盒中运行的命令无法读取或更改您计算机上的文件。

从云沙盒进行网络访问遵循与Copilot cloud agent相同的防火墙设置，包括建议的允许列表以及组织或存储库所有者添加的任何自定义允许列表规则。 有关详细信息，请参阅“[自定义或禁用GitHub Copilot的防火墙](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall)”。

如果 Copilot 需要访问不在允许列表中的主机，请将该主机添加到允许列表，然后启动一个新会话。 允许列表更改不适用于正在运行的会话。

## 自定义云沙盒会话

可以在 [github.com/copilot/customize](https://github.com/copilot/customize?utm_source=cloud-sandboxes-docs-customize\&utm_medium=docs\&utm_campaign=universe-2026) 自定义云沙盒设置。 还可以使用带根 `.copilot` 目录的 dotfiles 存储库将个人说明、技能和自定义代理引入云沙盒会话。 创建或恢复沙盒时，将复制点文件，而无需运行安装脚本。 此个性化设置在基于 GitHub Actions 的会话中不可用。 有关设置指南，请参阅 [个性化设置云端会话](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/personalize-cloud-sessions)。

其他自定义项使用 GitHub Actions，因此它们仅适用于在 **操作**上运行的会话：其中包括：

* 在 `copilot-setup-steps.yml` 文件中的设置步骤，包括使用 OpenID Connect (OIDC) 登录到云提供商的步骤
* 更大的自托管运行器
* Windows开发环境

如果存储库依赖于其中任一项，请在委托任务时选择“**操作**”。 有关详细信息，请参阅 [在 GitHub Actions 上为代理配置开发环境](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment)。

如果你需要更高级别的自定义，可以将 Linux 计算机或 codespace 注册为自定义环境，并在支持自定义环境的客户端中选择它。 与云沙盒不同，你需要管理主机、其工具和依赖项及其生命周期。 请参阅“[为代理创建自定义环境](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/create-a-custom-environment)”。

## Access

云沙盒使用现有的 Copilot 身份验证。 无需配置单独的云提供商、管理 API 密钥或设置基础结构。

云沙盒没有单独的访问策略。 如果你通过组织或企业获取 Copilot，**Copilot in the cloud** 策略将控制是否可以启动在云沙盒中运行的会话。 默认情况下，策略处于启用状态。 有关管理员的信息，请参阅 [管理组织或企业的云沙盒](/zh/copilot/how-tos/cloud-and-local-sandboxes/enabling-or-disabling-cloud-sandboxes-for-your-organization)。

## Billing

云沙盒是根据使用情况计费的。
GitHub 通过三项计量指标来衡量云沙盒使用情况：

| 米  | Description     | 单位     | 价格（USD）    |
| -- | --------------- | ------ | ---------- |
| 计算 | 云沙盒会话的运行时间。     | vCPU·秒 | $0.000024  |
| 内存 | 云沙盒会话运行期间分配的内存。 | GiB 秒  | $0.0000003 |
| 存储 | 已停止会话的快照存储。     | GiB/月  | 0.005 美元   |

有关如何测量和计费云沙盒使用情况的详细信息，请参阅 [适用于 GitHub Copilot 的云和本地沙盒的计费](/zh/billing/concepts/product-billing/cloud-and-local-sandboxes)。

## 延伸阅读

* [关于 GitHub Copilot 的本地沙盒](/zh/copilot/concepts/security-governance-and-network-settings/about-cloud-and-local-sandboxes)
* [管理组织或企业的云沙盒](/zh/copilot/how-tos/cloud-and-local-sandboxes/enabling-or-disabling-cloud-sandboxes-for-your-organization)
* [适用于 GitHub Copilot 的云和本地沙盒的计费](/zh/billing/concepts/product-billing/cloud-and-local-sandboxes)
* [在 GitHub Actions 上为代理配置开发环境](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment)