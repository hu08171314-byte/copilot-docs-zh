# 安装 GitHub Copilot CLI

了解如何安装 Copilot CLI ，以便直接从命令行使用 Copilot 。

若要在安装之前了解 Copilot CLI 相关信息，请参阅 [GitHub Copilot 命令行界面 (CLI)](/zh/copilot/concepts/copilot-surfaces/copilot-cli)。

## 先决条件

* **有效GitHub Copilot订阅**，除非使用自己的模型提供程序或使用符合条件的 Microsoft Entra 帐户登录。 模型提供商可能会单独收取使用费。 Microsoft Entra登录目前仅在 Windows 和 macOS 上受支持。 有关帐户要求，请参阅 [对 GitHub Copilot CLI 进行身份验证](/zh/copilot/how-tos/copilot-cli/set-up-copilot-cli/authenticate-copilot-cli)。
* （在 Windows 上）**PowerShell**。
  Copilot CLI也可以使用 Windows PowerShell 5.1。

如果您通过组织或企业访问 GitHub Copilot 但组织所有者或企业管理员在组织或企业设置中禁用了 Copilot CLI ，则您无法使用 Copilot CLI 。 请参阅 [管理组织中GitHub Copilot的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies)。

## 安装或更新 Copilot CLI

可以使用 WinGet（Windows）、Homebrew（macOS 和 Linux）、npm（所有平台）或安装脚本（macOS 和 Linux）安装 Copilot CLI。

### 使用 npm 安装（所有平台）

先决条件： Node.js 22 or later.

```shell copy
npm install -g @github/copilot
```

> [!NOTE]
> 如果在`ignore-scripts=true`文件中有`~/.npmrc`，则必须使用以下命令：
>
> ```shell copy
> npm_config_ignore_scripts=false npm install -g @github/copilot
> ```

安装预发行版版本：

```shell copy
npm install -g @github/copilot@prerelease
```

### 使用 WinGet 进行安装（Windows）

```powershell copy
winget install GitHub.Copilot
```

安装预发行版版本：

```powershell copy
winget install GitHub.Copilot.Prerelease
```

### 使用 Homebrew 进行安装（macOS 和 Linux）

```shell copy
brew install --cask copilot-cli
```

安装预发行版版本：

```shell copy
brew install --cask copilot-cli@prerelease
```

### 使用安装脚本进行安装（macOS 和 Linux）

```shell copy
curl -fsSL https://gh.io/copilot-install | bash
```

或者：

```shell copy
wget -qO- https://gh.io/copilot-install | bash
```

若要以根身份运行并安装到 `/usr/local/bin`，请使用 `| sudo bash`。

若要安装到自定义目录，请设置 `PREFIX` 环境变量。 运行时，如果以根用户身份运行，默认为 `/usr/local`；如果以非根用户身份运行，默认为 `$HOME/.local`。

若要安装特定版本，请设置 `VERSION` 环境变量。 默认为最新版本。

例如，若要将版本 `v0.0.369` 安装到自定义目录，

```shell copy
curl -fsSL https://gh.io/copilot-install | VERSION="v0.0.369" PREFIX="$HOME/custom" bash
```

### 从 GitHub.com 下载

可以直接从[存储库`copilot-cli`下载可执行文件](https://github.com/github/copilot-cli/releases/?utm_source=docs-article-cli-releases\&utm_medium=docs\&utm_campaign=ignite-nov-2026)。

下载平台的可执行文件，将其解压缩并运行。

## 使用 Copilot CLI 进行身份验证

首次启动时，如果未登录且未配置任何自定义模型提供程序，系统会提示你使用 `/login` 斜杠命令。 输入此命令，并按照屏幕上的说明对帐户GitHub或Microsoft Entra帐户进行身份验证。 有关身份验证过程的详细信息，请参阅 [对 GitHub Copilot CLI 进行身份验证](/zh/copilot/how-tos/copilot-cli/set-up-copilot-cli/authenticate-copilot-cli)。

### 使用personal access token进行身份验证

你也可使用已启用“fine-grained personal access token 请求”权限的 Copilot 进行身份验证。

1. 访问 [Fine-grained personal access tokens](https://github.com/settings/personal-access-tokens/new)。
2. 在 **“资源所有者**”下，选择 **个人帐户**。 请勿选择组织。
   \*\*
   Copilot请求\*\*权限仅适用于用户拥有的 fine-grained personal access tokens。
3. 在 **存储库访问**下，选择适合用例的访问级别：
   * **公共存储库**，如果你只需要使用公共存储库。
   * **所有存储库** 如果需要跨所有当前和将来的存储库进行访问。
   * 仅当想要限制对特定存储库的访问时 **，才选择存储库**。
4. 在 **“权限**”下，选择“ **帐户** ”选项卡。
5. 单击“ **添加权限** ”并选择“ **Copilot 请求**”。
6. 单击“生成令牌”。\*\*\*\*
7. 在终端或环境配置中导出令牌。 使用`COPILOT_GITHUB_TOKEN`、`GH_TOKEN`或`GITHUB_TOKEN`环境变量（按优先级顺序）。

## 后续步骤

现在可以从命令行使用 Copilot 。 请参阅 [使用 GitHub Copilot CLI](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/overview)。

有关 Copilot CLI 的命令列表（包括更新命令），请参阅 [GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference)。