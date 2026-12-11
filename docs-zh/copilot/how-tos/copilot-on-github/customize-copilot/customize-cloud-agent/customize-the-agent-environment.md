# 在 GitHub Actions 上为代理配置开发环境

预安装工具和依赖项，以便 Copilot cloud agent 可以可靠地生成、测试和验证更改。

## 关于自定义 Copilot cloud agent 的开发环境

在代理会话期间， Copilot 可以访问开发环境，可在其中浏览代码、进行更改、执行自动测试和 linters 等。 会话可以在云沙盒、在 GitHub Actions 上或自定义环境中运行。 本文中的设置步骤、运行程序和 Windows 选项使用 GitHub Actions，因此它们仅适用于在 GitHub Actions 上运行的会话。 有关详细信息，请参阅“[关于 GitHub Copilot 的云沙盒](/zh/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes#choosing-where-copilot-runs)”。

若要在 GitHub Actions 之外使用自己的工具和依赖项，可以将 Linux 计算机或代码空间注册为自定义环境。 你管理主机，并在支持自定义环境的客户端中选择它。 请参阅“[为代理创建自定义环境](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/create-a-custom-environment)”。

可以使用Copilot自定义Copilot的开发环境。 可以使用一个Copilot 的设置步骤文件来：

* [在 Copilot环境中预安装工具或依赖项](#preinstalling-tools-or-dependencies-in-copilots-environment)
* [从标准的 GitHub 托管 GitHub Actions 运行器升级到更大的运行器](#upgrading-to-larger-github-hosted-github-actions-runners)
* [在 GitHub Actions 自托管运行器上运行](#using-self-hosted-github-actions-runners)
* [提供 Copilot Windows 开发环境](#switching-copilot-to-a-windows-development-environment)，而不是默认的 Ubuntu Linux 环境
* [启用 Git 大文件存储（LFS）](#enabling-git-large-file-storage-lfs)

Copilot code review 也可以在临时开发环境中运行，并且可以按照本文中所述的相同方式对其进行自定义。 默认情况下，Copilot code review重复使用文件`copilot-setup-steps.yml`，但也可以创建专用`copilot-code-review.yml`文件来独立于Copilot code review配置Copilot cloud agent环境。 请参阅“[使用 GitHub Copilot 进行代码审查](/zh/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review#customizing-copilot-code-reviews-environment)”。

此外，你可以：

* [为 Copilot 云代理配置机密和变量](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/configure-secrets-and-variables)
* [自定义或禁用GitHub Copilot的防火墙](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall)。

> [!NOTE]
> 组织所有者可以为其 Copilot cloud agent 组织中的所有存储库配置默认运行程序类型，并选择是否允许存储库替代此默认值。 有关详细信息，请参阅“[在组织中为 GitHub Copilot 云智能体配置运行器](/zh/copilot/how-tos/administer-copilot/manage-for-organization/configure-runner-for-coding-agent)”。

## 通过 Copilot 设置步骤自定义 Copilot 的开发环境

通过在存储库中创建位于 Copilot 的特殊 GitHub Actions 工作流文件，可以自定义 `.github/workflows/copilot-setup-steps.yml` 的环境。

仅当 Copilot 在 GitHub Actions 上运行时，此自定义才适用。 它不适用于在云沙盒中运行的会话。

文件 `copilot-setup-steps.yml` 类似于普通 GitHub Actions 工作流文件，但必须包含单个 `copilot-setup-steps` 作业。 该作业中的步骤将在 GitHub Actions 开始工作之前在 Copilot 中执行。 有关工作流文件的详细信息 GitHub Actions ，请参阅 [GitHub Actions 的工作流语法](/zh/actions/reference/workflows-and-actions/workflow-syntax)。

> [!NOTE]
> 除非默认分支上存在 `copilot-setup-steps.yml` 工作流，否则不会触发该工作流。

下面是用于克隆project、安装 Node.js 并下载和缓存project依赖项的 TypeScript project `copilot-setup-steps.yml` 文件的简单示例。 应对其进行自定义以适合自己的项目，包括其语言、依赖项和所需的工作流触发器。 例如，你通常不会同时在`push`和`pull_request`上运行。

```yaml
name: "Copilot Setup Steps"

# Automatically run the setup steps when they are changed to allow for easy validation, and
# allow manual testing through the repository's "Actions" tab
on:
  workflow_dispatch:
  push:
    paths:
      - .github/workflows/copilot-setup-steps.yml
  pull_request:
    paths:
      - .github/workflows/copilot-setup-steps.yml

jobs:
  # The job MUST be called `copilot-setup-steps` or it will not be picked up by Copilot.
  copilot-setup-steps:
    runs-on: ubuntu-latest

    # Set the permissions to the lowest permissions possible needed for your steps.
    # Copilot will be given its own token for its operations.
    permissions:
      # If you want to clone the repository as part of your setup steps, for example to install dependencies, you'll need the `contents: read` permission.
      # If you don't clone the repository in your setup steps, Copilot will do this for you automatically after the steps complete.
      contents: read

    # You can define any steps you want, and they will run before the agent starts.
    # If you do not check out your code, Copilot will do this for you.
    steps:
      # ...
```

在 `copilot-setup-steps.yml` 文件中，只能自定义 `copilot-setup-steps` 作业的以下设置。 如果尝试自定义其他设置，所做的更改将被忽略。

* `steps`（请参阅上文）
* `permissions`（请参阅上文）
* `runs-on`（请参阅下文）
* `services`
* `snapshot`
* `timeout-minutes`（最大值：`59`）

有关这些选项的详细信息，请参阅 [GitHub Actions 的工作流语法](/zh/actions/reference/workflows-and-actions/workflow-syntax#jobs)。

为 `fetch-depth` 操作的 `actions/checkout` 选项设置的任何值都将被替代，以允许代理在请求时回滚提交，同时降低安全风险。 有关详细信息，请参阅 [`actions/checkout/README.md`](https://github.com/actions/checkout/blob/main/README.md?utm_source=configure-dev-environment-agents-actions-article-actions\&utm_medium=docs\&utm_campaign=universe-2026)。

进行更改时，文件 `copilot-setup-steps.yml` 将自动作为正常 GitHub Actions 工作流运行，因此可以查看该文件是否成功运行。 在拉取请求中创建或修改该文件时，这项检查会与其他检查一起显示。

将 YAML 文件合并到默认分支后，您可以随时在仓库的 **Actions** 选项卡中手动运行该工作流，以确认一切运行正常。 有关详细信息，请参阅“[手动运行工作流](/zh/actions/how-tos/manage-workflow-runs/manually-run-a-workflow)”。

当Copilot开始工作时，您的设置步骤将被执行，更新将在会话日志中显示。 请参阅“[管理智能体会话](/zh/copilot/how-tos/copilot-on-github/use-copilot-agents/manage-and-track-agents)”。

如果任何安装步骤通过返回非零退出代码失败， Copilot 将跳过其余安装步骤并开始处理其开发环境的当前状态。

## 在Copilot的环境中预安装工具或依赖项

在其临时开发环境中，Copilot 可以生成或编译项目并运行自动化测试、Linter 和其他工具。 为此，您需要安装项目的依赖项。

Copilot 可以通过一系列试错过程自行发现和安装这些依赖项，但由于大型语言模型（LLM）的不确定性，这可能会变得缓慢且不可靠。在某些情况下，它可能完全无法下载这些依赖项，例如如果它们是私有的。

当Copilot在GitHub Actions上运行时，可以使用 Copilot 安装步骤文件确定性地安装工具或依赖项，然后再让Copilot开始工作。 为此，请将`steps`添加到`copilot-setup-steps`作业中：

```yaml
# ...

jobs:
  copilot-setup-steps:
    # ...

    # You can define any steps you want, and they will run before the agent starts.
    # If you do not check out your code, Copilot will do this for you.
    steps:
      - name: Checkout code
        uses: actions/checkout@v6

      - name: Set up Node.js
        uses: actions/setup-node@v7
        with:
          node-version: "20"
          cache: "npm"

      - name: Install JavaScript dependencies
        run: npm ci
```

## 升级到更大的 GitHub 托管 GitHub Actions 运行器

仅当 Copilot 在 GitHub Actions 上运行时，此自定义才适用。 它不适用于在云沙盒中运行的会话。

默认情况下， Copilot 在标准 GitHub Actions 运行器中工作。 可以升级到更大的运行程序以提高性能（CPU 和内存）、更多的磁盘空间和高级功能，例如 Azure 专用网络。 有关详细信息，请参阅“[大型运行程序](/zh/actions/concepts/runners/larger-runners)”。

1. 为你的组织设置更大型的运行器。 有关详细信息，请参阅“[管理较大的运行器](/zh/actions/how-tos/manage-runners/larger-runners/manage-larger-runners)”。

2. 如果你使用的是具有 Azure 专用网络的大型运行器，请配置你的 Azure 专用网络以允许对 Copilot cloud agent所需主机的出站访问：

   * `uploads.github.com`
   * `user-images.githubusercontent.com`
   * `api.individual.githubcopilot.com`（如果您预计 Copilot Pro、Copilot Pro+ 或 Copilot Max 用户会在您的仓库中使用 Copilot cloud agent）
   * `api.business.githubcopilot.com`（如果你预计 Copilot Business 用户会在你的存储库中使用 Copilot cloud agent）
   * `api.enterprise.githubcopilot.com`（如果你预计 Copilot Enterprise 用户会在你的存储库中使用 Copilot cloud agent）
   * 如果使用 OpenAI Codex 第三方编码代理（有关详细信息，请参阅 [第三方编码代理](/zh/copilot/concepts/agent-capabilities/about-agents/about-third-party-coding-agents)）：
     * `npmjs.org`
     * `npmjs.com`
     * `registry.npmjs.com`
     * `registry.npmjs.org`
     * `skimdb.npmjs.com`

3. 使用存储库中的`copilot-setup-steps.yml`文件来配置Copilot cloud agent以在您选择的运行程序上运行。 将 `runs-on` 作业的 `copilot-setup-steps` 步骤设置为希望 Copilot 使用的大型运行器的标签和/或组。 有关使用 `runs-on` 指定大型运行器的详细信息，请参阅“[在较大的运行器上运行作业](/zh/actions/how-tos/manage-runners/larger-runners/use-larger-runners)”。

   ```yaml
   # ...

   jobs:
     copilot-setup-steps:
       runs-on: ubuntu-4-core
       # ...
   ```

> [!NOTE]
> \*
> Copilot cloud agent 仅与 Ubuntu x64 Linux 和 Windows 64 位运行程序兼容。 不支持 macOS 或其他操作系统的运行器。

## 使用自托管的 GitHub Actions 运行器

仅当 Copilot 在 GitHub Actions 上运行时，此自定义才适用。 它不适用于在云沙盒中运行的会话。

可以在自托管运行器上运行 Copilot cloud agent。 可能需要执行此操作，以便匹配您在 GitHub Actions 上运行 CI/CD 工作流的方式，或授予 Copilot 访问您网络上内部资源的权限。

我们建议你仅在临时的、一次性使用的运行器上使用 Copilot cloud agent，这些运行器不会在多个作业中重复使用。 大多数客户会使用 ARC (Actions Runner Controller) 或 GitHub Actions 运行器规模集客户端来进行此类配置。 有关详细信息，请参阅“[自托管运行程序参考](/zh/actions/reference/runners/self-hosted-runners#autoscaling)”。

> [!NOTE]
> Copilot cloud agent仅与 Ubuntu x64 和 Windows 64 位运行程序兼容。 不支持 macOS 或其他操作系统的运行器。

1. 为 GitHub Actions 运行程序配置网络安全控制，以确保 Copilot cloud agent 对网络或公共 Internet 没有开放访问权限。

   你必须配置防火墙，以允许连接到[用于 GitHub Actions 自托管运行器的标准主机](/zh/actions/reference/runners/self-hosted-runners#accessible-domains-by-function)，以及以下主机：

   * `uploads.github.com`
   * `user-images.githubusercontent.com`
   * `api.individual.githubcopilot.com`（如果您预计 Copilot Pro、Copilot Pro+ 或 Copilot Max 用户会在您的仓库中使用 Copilot cloud agent）
   * `api.business.githubcopilot.com`（如果你预计 Copilot Business 用户会在你的存储库中使用 Copilot cloud agent）
   * `api.enterprise.githubcopilot.com`（如果你预计 Copilot Enterprise 用户会在你的存储库中使用 Copilot cloud agent）
   * 如果使用 OpenAI Codex 第三方编码代理（有关详细信息，请参阅 [第三方编码代理](/zh/copilot/concepts/agent-capabilities/about-agents/about-third-party-coding-agents)）：
     * `npmjs.org`
     * `npmjs.com`
     * `registry.npmjs.com`
     * `registry.npmjs.org`
     * `skimdb.npmjs.com`

2. 在存储库设置中禁用 Copilot cloud agent“集成防火墙”。 防火墙与自托管运行器不兼容。 除非禁用此功能，否则将阻止使用 Copilot cloud agent 。 有关详细信息，请参阅“[自定义或禁用GitHub Copilot的防火墙](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall)”。

3. 在你的`copilot-setup-steps.yml`文件中，将`runs-on`属性设置为 ARC 管理的伸缩集名称。

   ```yaml
   # ...

   jobs:
     copilot-setup-steps:
       runs-on: arc-scale-set-name
       # ...
   ```

4. 如果要为 Copilot cloud agent与 Internet 的连接配置代理服务器，请根据需要配置以下环境变量：

   | Variable      | Description                                                             | Example                                                                                     |
   | ------------- | ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
   | `https_proxy` | HTTPS 流量的代理 URL。 如果需要，可以包括基本身份验证。                                       | `http://proxy.local`<br>`http://192.168.1.1:8080`<br>`http://username:password@proxy.local` |
   | `http_proxy`  | 用于 HTTP 流量的代理 URL。 如果需要，可以包括基本身份验证。                                     | `http://proxy.local`<br>`http://192.168.1.1:8080`<br>`http://username:password@proxy.local` |
   | `no_proxy`    | 以逗号分隔的主机或 IP 地址列表，这些主机或 IP 地址应绕过代理。 某些客户端只在直接连接到 IP 地址而不是主机名时才接受 IP 地址。 | `example.com`<br>`example.com,myserver.local:443,example.org`                               |

|
`ssl_cert_file`    |代理服务器提供的 SSL 证书的路径。 如果代理截获 SSL 连接，则需要对其进行配置。
|
`/path/to/key.pem`                               |
\| `node_extra_ca_certs`    |代理服务器提供的 SSL 证书的路径。 如果代理截获 SSL 连接，则需要对其进行配置。 | `/path/to/key.pem`                               |

```
可以通过创建代理变量或机密来设置这些环境变量，也可以直接在运行程序上设置它们，例如使用自定义运行程序映像。 有关详细信息，请参阅 [AUTOTITLE](/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/configure-secrets-and-variables) 和 [AUTOTITLE](/actions/concepts/runners/actions-runner-controller#creating-your-own-runner-image)。
```

## 将 Copilot 切换到 Windows 开发环境

仅当 Copilot 在 GitHub Actions 上运行时，此自定义才适用。 它不适用于在云沙盒中运行的会话。

默认情况下， Copilot 使用基于 Ubuntu Linux 的开发环境。

如果要为 Windows 构建软件或存储库使用基于 Windows 的工具链，则可能需要使用 Windows 开发环境，以便 Copilot 生成项目、运行测试和验证其工作。

Copilot cloud agent集成防火墙与 Windows 不兼容，因此我们建议你仅将自承载运行程序或更大的 GitHub托管运行程序与 Azure 专用网络配合使用，你可以在其中实现自己的网络控制。 有关使用 Azure 专用网络的运行器的详细信息，请参阅 [关于企业中的 GitHub 托管的运行器的 Azure 专用网络](/zh/enterprise-cloud@latest/admin/configuring-settings/configuring-private-networking-for-hosted-compute-products/about-azure-private-networking-for-github-hosted-runners-in-your-enterprise)。

若要将 Windows 与自托管运行器配合使用，请按照上面的 [“使用自托管 GitHub Actions 运行器”](#using-self-hosted-github-actions-runners) 部分中的说明操作，使用适用于 Windows 运行器的标签。 要将 Windows 与较大的 GitHub 托管运行器配合使用，请按照上文[升级到更大的运行器](#upgrading-to-larger-github-hosted-github-actions-runners)一节中的说明操作，并使用适用于 Windows 运行器的标签。

## 启用 Git 大型文件存储（LFS）

如果使用 Git 大型文件存储（LFS）将大型文件存储在存储库中，则需要自定义 Copilot其环境来安装 Git LFS 并提取 LFS 对象。

要启用 Git LFS，请将 `actions/checkout` 步骤添加到 `copilot-setup-steps` 作业中，并将 `lfs` 选项设置为 `true`。

```yaml copy
# ...

jobs:
  copilot-setup-steps:
    runs-on: ubuntu-latest
    permissions:
      contents: read # for actions/checkout
    steps:
      - uses: actions/checkout@v6
        with:
          lfs: true
```

## 延伸阅读

* [为 Copilot 云代理配置机密和变量](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/configure-secrets-and-variables)
* [自定义或禁用GitHub Copilot的防火墙](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall)