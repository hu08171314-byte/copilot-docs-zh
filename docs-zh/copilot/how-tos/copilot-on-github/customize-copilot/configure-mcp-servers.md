# 为存储库配置 MCP 服务器

为存储库配置模型上下文协议 （MCP） 服务器，以便提供Copilot cloud agentAutomationsCopilot code review外部工具和数据源以及访问这些服务器。

## 先决条件

在为存储库设置 MCP 服务器之前，请阅读 [模型上下文协议 （MCP）](/zh/copilot/concepts/customizations/mcp)。

## Introduction

作为存储库管理员，可以将 MCP 服务器配置为在存储库中使用。 使用 JSON 格式的配置完成此操作，该配置指定要使用的 MCP 服务器的详细信息。 直接在存储库 GitHub.com的设置中输入 JSON 配置。

此存储库级 MCP 配置由 Copilot cloud agent （包括 automations） 和 Copilot code review共享。 有关禁止 Copilot code review 使用 MCP 服务器的信息，请参阅[对 Copilot code review 禁用 MCP 工具](#disabling-mcp-tools-for-code-review)。

Automations 在存储库中，可以使用这些 MCP 服务器中的工具。 只能 automation 使用创建或编辑时选择的 MCP 工具。 请参阅“[使用 Copilot 云代理创建自动化](/zh/copilot/how-tos/use-copilot-agents/cloud-agent/create-automations)”。

Copilot 连接器为在云沙盒中运行的会话提供与受支持服务的托管连接，而无需存储库 MCP 配置 Copilot 。 在运行 GitHub Actions中的会话中尚不支持连接器，例如通过分配问题 Copilot启动的连接器。 请参阅“[Copilot连接器](/zh/copilot/concepts/customizations/copilot-connectors)”。

> [!NOTE]
> 以前在设置下 Copilot cloud agent 管理的现有存储库 MCP 配置会自动移动到新的共享 MCP 设置页。 无需迁移操作。

GitHub MCP 服务器和 Playwright MCP 服务器默认处于启用状态。 你可以在这些默认服务器之外添加自己的 MCP 服务器。

组织和企业管理员还可以使用 YAML frontmatter，将 MCP 服务器配置为 custom agents 的一部分。 有关详细信息，请参阅“[自定义代理配置](/zh/copilot/reference/custom-agents-configuration#mcp-server-configuration-details)”。

> [!WARNING]
> 配置 MCP 服务器后， Copilot 将能够自主使用服务器提供的工具，并且在使用前不会请求批准。

为供 Copilot cloud agent 和 Copilot code review 使用而配置 MCP 服务器时，请记住：

* Copilot cloud agent 和 Copilot code review 仅支持 MCP 工具。 它们当前不支持 MCP 服务器提供的资源或提示。
* 对于在存储库设置或自定义代理配置文件中配置的 MCP 服务器，Copilot cloud agent 和 Copilot code review 目前不支持使用 OAuth 进行身份验证和授权的远程服务器。

## 将 MCP 配置添加到存储库

存储库管理员可以按照以下步骤配置 MCP 服务器：

1. 在 GitHub 上，导航到存储库的主页面。

2. 在仓库名称下，单击 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-gear" aria-label="gear" role="img"><path d="M8 0a8.2 8.2 0 0 1 .701.031C9.444.095 9.99.645 10.16 1.29l.288 1.107c.018.066.079.158.212.224.231.114.454.243.668.386.123.082.233.09.299.071l1.103-.303c.644-.176 1.392.021 1.82.63.27.385.506.792.704 1.218.315.675.111 1.422-.364 1.891l-.814.806c-.049.048-.098.147-.088.294.016.257.016.515 0 .772-.01.147.038.246.088.294l.814.806c.475.469.679 1.216.364 1.891a7.977 7.977 0 0 1-.704 1.217c-.428.61-1.176.807-1.82.63l-1.102-.302c-.067-.019-.177-.011-.3.071a5.909 5.909 0 0 1-.668.386c-.133.066-.194.158-.211.224l-.29 1.106c-.168.646-.715 1.196-1.458 1.26a8.006 8.006 0 0 1-1.402 0c-.743-.064-1.289-.614-1.458-1.26l-.289-1.106c-.018-.066-.079-.158-.212-.224a5.738 5.738 0 0 1-.668-.386c-.123-.082-.233-.09-.299-.071l-1.103.303c-.644.176-1.392-.021-1.82-.63a8.12 8.12 0 0 1-.704-1.218c-.315-.675-.111-1.422.363-1.891l.815-.806c.05-.048.098-.147.088-.294a6.214 6.214 0 0 1 0-.772c.01-.147-.038-.246-.088-.294l-.815-.806C.635 6.045.431 5.298.746 4.623a7.92 7.92 0 0 1 .704-1.217c.428-.61 1.176-.807 1.82-.63l1.102.302c.067.019.177.011.3-.071.214-.143.437-.272.668-.386.133-.066.194-.158.211-.224l.29-1.106C6.009.645 6.556.095 7.299.03 7.53.01 7.764 0 8 0Zm-.571 1.525c-.036.003-.108.036-.137.146l-.289 1.105c-.147.561-.549.967-.998 1.189-.173.086-.34.183-.5.29-.417.278-.97.423-1.529.27l-1.103-.303c-.109-.03-.175.016-.195.045-.22.312-.412.644-.573.99-.014.031-.021.11.059.19l.815.806c.411.406.562.957.53 1.456a4.709 4.709 0 0 0 0 .582c.032.499-.119 1.05-.53 1.456l-.815.806c-.081.08-.073.159-.059.19.162.346.353.677.573.989.02.03.085.076.195.046l1.102-.303c.56-.153 1.113-.008 1.53.27.161.107.328.204.501.29.447.222.85.629.997 1.189l.289 1.105c.029.109.101.143.137.146a6.6 6.6 0 0 0 1.142 0c.036-.003.108-.036.137-.146l.289-1.105c.147-.561.549-.967.998-1.189.173-.086.34-.183.5-.29.417-.278.97-.423 1.529-.27l1.103.303c.109.029.175-.016.195-.045.22-.313.411-.644.573-.99.014-.031.021-.11-.059-.19l-.815-.806c-.411-.406-.562-.957-.53-1.456a4.709 4.709 0 0 0 0-.582c-.032-.499.119-1.05.53-1.456l.815-.806c.081-.08.073-.159.059-.19a6.464 6.464 0 0 0-.573-.989c-.02-.03-.085-.076-.195-.046l-1.102.303c-.56.153-1.113.008-1.53-.27a4.44 4.44 0 0 0-.501-.29c-.447-.222-.85-.629-.997-1.189l-.289-1.105c-.029-.11-.101-.143-.137-.146a6.6 6.6 0 0 0-1.142 0ZM11 8a3 3 0 1 1-6 0 3 3 0 0 1 6 0ZM9.5 8a1.5 1.5 0 1 0-3.001.001A1.5 1.5 0 0 0 9.5 8Z"></path></svg>“Settings”\*\*\*\*。 如果看不到“设置”选项卡，请选择“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-kebab-horizontal" aria-label="更多" role="img"><path d="M8 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3ZM1.5 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Zm13 0a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Z"></path></svg>”下拉菜单，然后单击“设置”。

   ![存储库标头的屏幕截图，其中显示了选项卡。 “设置”选项卡以深橙色边框突出显示。](/assets/images/help/repository/repo-actions-settings.png)

3. 在边栏中的“代码、规划和自动化”下， 单击 **Copilot** 然后 **MCP 服务器**。

4. 在“模型上下文协议（MCP）”页上，在“MCP 配置”部分中添加配置。

   本文中的以下各节解释如何编写需要在此处输入的 JSON 配置。

5. 单击“ **保存 MCP 配置**”。

   系统将验证配置以确保其语法正确。

6. 如果 MCP 服务器需要变量、密钥或机密，请添加名称为 `COPILOT_MCP_`前缀的代理机密或变量。 只有带有前缀名称 `COPILOT_MCP_` 的代理机密和变量可用于 MCP 配置。 请参阅“[为 Copilot 云代理配置机密和变量](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/configure-secrets-and-variables)”。

## 编写 MCP 服务器的 JSON 配置

使用专用 JSON 格式配置 MCP 服务器。 JSON 必须包含一个 `mcpServers` 对象，其中键是 MCP 服务器的名称（例如 `sentry`），值是具有该 MCP 服务器的配置的对象。

```json copy
{
  "mcpServers": {
    "MCP SERVER 1": {
      "command": "VALUE",
      "args": [ VALUES ],
      ...
    },
    "MCP SERVER 2": {
      "command": "VALUE",
      "args": [ VALUES ],
      ...
    },
    ...
  }
}
```

配置对象可包含以下键：

本地和远程 MCP 服务器的必需密钥\*\*\*\*

* `tools` (`string[]`)：要启用的 MCP 服务器中的工具。 有可能在服务器的文档或代码中找到工具列表。 我们强烈建议你将特定的只读工具列入允许列表，因为代理将能够自主使用这些工具，且不会事先征求你的批准。 你还可通过在数组中包含 `*` 来启用所有工具。
* `type` （`string`）： Copilot cloud agent 接受 `"local"`、 `"stdio"`、 `"http"`或 `"sse"`。

> [!NOTE]
> 对于Copilot code review，在 MCP 服务器的`tools/list`响应中，每个工具都必须将`annotations.readOnlyHint`设置为`true`，以允许Copilot使用它。
> Copilot code review 在缺少此注释或将其设置为 `false` 时，会排除工具。 有关详细信息，请参阅 [MCP 规范中的工具注释](https://modelcontextprotocol.io/specification/2025-11-25/schema#toolannotations-readonlyhint)。

本地 MCP 特定密钥\*\*\*\*

* `command` (`string`)：必需。 启动 MCP 服务器时要运行的命令。
* `args` (`string[]`)：必需。 要传递给 `command` 的参数。
* `env` (`object`)：可选。 需传递至服务器的环境变量。 此对象应将应公开给 MCP 服务器的环境变量的名称映射到以下其中一项：
  * Copilot 环境中机密或变量的替换引用，例如 `$COPILOT_MCP_API_KEY` 或 `${COPILOT_MCP_API_KEY}`。 引用的名称必须以 . 开头 `COPILOT_MCP_`。
  * 一个文本字符串值。

远程 MCP 特定密钥\*\*\*\*

* `url` (`string`)：必需。 MCP 服务器的 URL。
* `headers` (`object`)：可选。 要附加到对服务器的请求的标头。 此对象应将标头键的名称映射到以下项之一：
  * Copilot 环境中机密或变量的替换引用，例如 `$COPILOT_MCP_API_KEY` 或 `${COPILOT_MCP_API_KEY}`。 引用的名称必须以 . 开头 `COPILOT_MCP_`。
  * 一个文本字符串值。

请注意，所有`string`和`string[]`字段，都支持替换为您在`tools`环境中配置的变量或机密，`type`和Copilot除外。

### 变量替换

在环境中引用配置的 Copilot 环境变量时，支持以下语法模式：

| Syntax            | 示例                                       |
| ----------------- | ---------------------------------------- |
| `$VAR`            | `$COPILOT_MCP_API_KEY`                   |
| `${VAR}`          | `${COPILOT_MCP_API_KEY}`                 |
| `${VAR:-default}` | `${COPILOT_MCP_API_KEY:-fallback_value}` |

## 示例配置

以下示例显示了不同提供程序的 MCP 服务器配置。

* [Sentry](#example-sentry)
* [Notion](#example-notion)
* [Azure](#example-azure)
* [Cloudflare](#example-cloudflare)
* [Azure DevOps](#example-azure-devops)
* [Atlassian](#example-atlassian)

### 示例：Sentry

[Sentry MCP 服务器](https://github.com/getsentry/sentry-mcp?utm_source=configure-mcp-servers-your-repo-doc-sentry-mcp\&utm_medium=docs\&utm_campaign=universe-2026)提供Copilot对 [Sentry](https://sentry.io) 中记录的异常的经过身份验证的访问权限。

```javascript copy
// If you copy and paste this example, you will need to remove the comments prefixed with `//`, which are not valid JSON.
{
  "mcpServers": {
    "sentry": {
      "type": "local",
      "command": "npx",
      // We can use the $SENTRY_HOST environment variable which is passed to
      // the server because of the `env` value below.
      "args": ["@sentry/mcp-server@latest", "--host=$SENTRY_HOST"],
      "env": {
        // We can specify an environment variable value as a string...
        "SENTRY_HOST": "https://contoso.sentry.io",
        // or refer to a variable or secret in your Copilot environment
        // with a name starting with `COPILOT_MCP_`
        "SENTRY_ACCESS_TOKEN": "$COPILOT_MCP_SENTRY_ACCESS_TOKEN"
      }
    }
  }
}
```

### 示例：Notion

[Notion MCP 服务器](https://github.com/makenotion/notion-mcp-server?utm_source=configure-mcp-servers-your-repo-doc-notion-mcp-server\&utm_medium=docs\&utm_campaign=universe-2026)提供Copilot对[来自 Notion](https://notion.so) 的笔记和其他内容的经过身份验证的访问权限。

```javascript copy
// If you copy and paste this example, you will need to remove the comments prefixed with `//`, which are not valid JSON.
{
  "mcpServers": {
    "notionApi": {
      "type": "local",
      "command": "docker",
      "args": [
        "run",
        "--rm",
        "-i",
        "-e",
        // We can use the $NOTION_API_KEY environment variable which is passed to
        // the server because of the `env` value below.
        "OPENAPI_MCP_HEADERS={\"Authorization\": \"Bearer $NOTION_API_KEY\", \"Notion-Version\": \"2022-06-28\"}",
       "mcp/notion"
      ],
      "env": {
        // The value of the `COPILOT_MCP_NOTION_API_KEY` secret will be passed to the
        // server command as an environment variable called `NOTION_API_KEY`
        "NOTION_API_KEY": "$COPILOT_MCP_NOTION_API_KEY"
      },
      "tools": ["*"]
    }
  }
}
```

### 示例：Azure

[Microsoft MCP 存储库包括 Azure MCP](https://github.com/microsoft/mcp?utm_source=configure-mcp-servers-your-repo-doc-microsoft-mcp\&utm_medium=docs\&utm_campaign=universe-2026) 服务器，该服务器允许Copilot在更改代码时了解订阅中特定于 Azure 的文件和 Azure 资源。

若要使用 `copilot-setup-steps.yml` 文件自动配置存储库以使用Azure进行身份验证，以及用于身份验证的机密，请在本地克隆存储库，然后在存储库根目录中运行 [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/?ref_product=copilot\&ref_type=engagement\&ref_style=button)的 `azd cloud-agent config` 命令。

运行命令并合并创建的拉取请求后，即可将 MCP 配置添加到存储库。

```json copy
 {
   "mcpServers": {
     "Azure": {
      "type": "local",
      "command": "npx",
      "args": [
        "-y",
        "@azure/mcp@latest",
        "server",
        "start"
       ],
      "tools": ["*"]
     }
   }
 }
```

### 示例：Cloudflare

[Cloudflare MCP 服务器](https://github.com/cloudflare/mcp-server-cloudflare?utm_source=configure-mcp-servers-your-repo-doc-cloudflare-mcp-server\&utm_medium=docs\&utm_campaign=universe-2026)在 Cloudflare 服务（包括处理文档和数据分析）之间创建连接。

```json copy
{
  "mcpServers": {
    "cloudflare": {
      "type": "sse",
      "url": "https://docs.mcp.cloudflare.com/sse",
      "tools": ["*"]
    }
  }
}
```

### 示例：Azure DevOps

[Azure DevOps MCP 服务器](https://github.com/microsoft/azure-devops-mcp?utm_source=configure-mcp-servers-your-repo-doc-azure-devops-mcp-server\&utm_medium=docs\&utm_campaign=universe-2026)在 Copilot 与Azure DevOps服务（包括工作项、管道或文档）之间创建无缝连接。

若要将 Azure DevOps MCP 服务器与 Copilot cloud agent 配合使用，必须更新存储库的copilot-setup-steps.yml文件，以包含 Azure 登录工作流步骤。

仅当 Copilot 在 GitHub Actions 上运行时，此自定义才适用。 它不适用于在云沙盒中运行的会话。

1. 在 Microsoft Entra 应用程序中配置 OIDC，并信任 GitHub。 请参阅 [使用 OpenID Connect 的 Azure 登录操作](https://learn.microsoft.com/en-us/azure/developer/github/connect-from-azure-openid-connect)。
2. 为应用程序标识设置对 Azure DevOps 组织和项目的访问权限。 请参阅[添加组织用户和管理访问权限](https://learn.microsoft.com/en-us/azure/devops/organizations/accounts/add-organization-users)。
3. 如果你还没有工作流文件，请在你的存储库中添加 `.github/workflows/copilot-setup-steps.yml` Actions 工作流文件。
4. 将 Azure 登录步骤添加到 `copilot-setup-steps` 工作流作业。

   ```yaml copy
   # 此工作流使用未经 GitHub 认证的操作。
   # 它们由第三方提供，并受
   # 单独的服务条款、隐私政策和支持
   # 文档。
   on:
     workflow_dispatch:
   permissions:
     id-token: write
     contents: read
   jobs:
     copilot-setup-steps:
       runs-on: ubuntu-latest
       permissions:
         id-token: write
         contents: read
       environment: copilot
       steps:
         - name: Azure login
           uses: azure/login@a457da9ea143d694b1b9c7c869ebb04ebe844ef5
           with:
             client-id: ${{ secrets.AZURE_CLIENT_ID }}
             tenant-id: ${{ secrets.AZURE_TENANT_ID }}
             allow-no-subscriptions: true
   ```

   此配置可确保 `azure/login` 在运行时执行 Copilot cloud agent 操作。
5. 在组织或存储库级别将 `AZURE_CLIENT_ID` 和 `AZURE_TENANT_ID` 机密配置为智能体机密。 有关详细信息，请参阅“[为 Copilot 云代理配置机密和变量](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/configure-secrets-and-variables)”。
6. 通过向 MCP 配置中添加一个 `ado` 对象，并加入您希望 Copilot 使用的工具，来配置 Azure DevOps MCP 服务器。

```json copy
{
  "mcpServers": {
    "ado": {
      "type": "local",
      "command": "npx",
      "args": ["-y", "@azure-devops/mcp", "<your-azure-devops-organization>", "-a", "azcli"],
      "tools": ["wit_get_work_item", "wit_get_work_items_batch_by_ids", ...]
    }
  }
}
```

### 示例：Atlassian

[Atlassian MCP 服务器](https://github.com/atlassian/atlassian-mcp-server?utm_source=configure-mcp-servers-your-repo-doc-atlassian-mcp-server\&utm_medium=docs\&utm_campaign=universe-2026)提供Copilot对 Atlassian 应用的身份验证访问权限，包括 Jira、Compass 和 Confluence。

有关使用 API 令牌向 Atlassian MCP 服务器进行身份验证的详细信息，请参阅 Atlassian 文档中 [的 API 令牌配置身份验证](https://support.atlassian.com/atlassian-rovo-mcp-server/docs/configuring-authentication-via-api-token/) 。 对于 API 令牌身份验证，请将服务器配置为远程 HTTP 服务器。

创建一个以值`Basic`后跟空格和 base64 编码`email:api_token`的机密`COPILOT_MCP_ATLASSIAN_AUTH`。

```json copy
{
  "mcpServers": {
    "atlassian-rovo-mcp": {
      "type": "http",
      "url": "https://mcp.atlassian.com/v2/mcp",
      "tools": ["*"],
      "headers": {
        "Authorization": "$COPILOT_MCP_ATLASSIAN_AUTH"
      }
    }
  }
}
```

`https://mcp.atlassian.com/v1/mcp`终结点也仍受支持。

## 重复使用来自 Visual Studio Code 的 MCP 配置

如果你已在 VS Code 中配置了 MCP 服务器，则可以在 GitHub 上为你的仓库 MCP 设置沿用类似的配置。

根据 VS Code 的配置方式，您可能可以在存储库的 `.vscode/mcp.json` 文件或机器的专用 `settings.json` 文件中找到 MCP 设置。

若要在 GitHub 上调整存储库 MCP 设置的配置，您需要：

1. 为每个 MCP 服务器添加一个 `tools` 密钥，指定哪些工具可供使用 Copilot。
2. 如果配置了 `inputs`，直接切换为使用 `env`。
3. 如果配置了 `envFile`，直接切换为使用 `env`。
4. 将 `inputs` 配置中对 `args` 的任何引用更新为引用 `env` 中的环境变量。

有关 MCP 的详细信息 VS Code，请参阅 [VS Code 文档](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)。

## 验证 MCP 配置

设置 MCP 配置后，应对其进行测试以确保设置正确。

### 使用 Copilot cloud agent 进行验证

1. 在存储库中创建问题，然后将其分配给 Copilot。
2. 等待几秒，Copilot 会在问题上留下 👀 回应。
3. 再等待几秒钟，Copilot 将会创建一个拉取请求，该请求将显示在问题的时间轴中。
4. 单击时间线中创建的拉取请求，然后等待“Copilot 开始工作”时间线事件的出现。
5. 单击“ **查看会话** ”打开 Copilot cloud agent 日志。
6. 单击日志查看器右上角的省略号按钮（**...**），然后单击 **Copilot** 边栏。
7. 单击**Start MCP Servers**步骤以展开日志。
8. 如果 MCP 服务器成功启动，日志底部会列出其工具。

如果 MCP 服务器需要默认情况下未安装在运行程序上GitHub Actions的任何依赖项，例如`uv``pipx`，或者需要特殊设置步骤，则可能需要创建 `copilot-setup-steps.yml` Actions 工作流文件来安装它们。 有关详细信息，请参阅“[在 GitHub Actions 上为代理配置开发环境](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment)”。

### 使用 Copilot code review 进行验证

1. 在存储库中打开拉取请求。
2. 向 Copilot请求评审。
3. 在拉取请求时间线中，点击**查看会话**打开关联的评审会话。 在会话日志中，查看“设置环境”部分，查看启动和调用了哪些 MCP 服务器和工具。

## 自定义内置 GitHub MCP 服务器

GitHub MCP 服务器默认启用，并使用特定作用域的令牌连接到 GitHub，该令牌仅对当前存储库有只读权限。

如果想要允许 Copilot 访问当前存储库外部的数据，则可以配置 personal access token 具有更广泛的访问权限或 GitHub App访问权限。

1. 在 GitHub 上，导航到存储库的主页面。

2. 在仓库名称下，单击 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-gear" aria-label="gear" role="img"><path d="M8 0a8.2 8.2 0 0 1 .701.031C9.444.095 9.99.645 10.16 1.29l.288 1.107c.018.066.079.158.212.224.231.114.454.243.668.386.123.082.233.09.299.071l1.103-.303c.644-.176 1.392.021 1.82.63.27.385.506.792.704 1.218.315.675.111 1.422-.364 1.891l-.814.806c-.049.048-.098.147-.088.294.016.257.016.515 0 .772-.01.147.038.246.088.294l.814.806c.475.469.679 1.216.364 1.891a7.977 7.977 0 0 1-.704 1.217c-.428.61-1.176.807-1.82.63l-1.102-.302c-.067-.019-.177-.011-.3.071a5.909 5.909 0 0 1-.668.386c-.133.066-.194.158-.211.224l-.29 1.106c-.168.646-.715 1.196-1.458 1.26a8.006 8.006 0 0 1-1.402 0c-.743-.064-1.289-.614-1.458-1.26l-.289-1.106c-.018-.066-.079-.158-.212-.224a5.738 5.738 0 0 1-.668-.386c-.123-.082-.233-.09-.299-.071l-1.103.303c-.644.176-1.392-.021-1.82-.63a8.12 8.12 0 0 1-.704-1.218c-.315-.675-.111-1.422.363-1.891l.815-.806c.05-.048.098-.147.088-.294a6.214 6.214 0 0 1 0-.772c.01-.147-.038-.246-.088-.294l-.815-.806C.635 6.045.431 5.298.746 4.623a7.92 7.92 0 0 1 .704-1.217c.428-.61 1.176-.807 1.82-.63l1.102.302c.067.019.177.011.3-.071.214-.143.437-.272.668-.386.133-.066.194-.158.211-.224l.29-1.106C6.009.645 6.556.095 7.299.03 7.53.01 7.764 0 8 0Zm-.571 1.525c-.036.003-.108.036-.137.146l-.289 1.105c-.147.561-.549.967-.998 1.189-.173.086-.34.183-.5.29-.417.278-.97.423-1.529.27l-1.103-.303c-.109-.03-.175.016-.195.045-.22.312-.412.644-.573.99-.014.031-.021.11.059.19l.815.806c.411.406.562.957.53 1.456a4.709 4.709 0 0 0 0 .582c.032.499-.119 1.05-.53 1.456l-.815.806c-.081.08-.073.159-.059.19.162.346.353.677.573.989.02.03.085.076.195.046l1.102-.303c.56-.153 1.113-.008 1.53.27.161.107.328.204.501.29.447.222.85.629.997 1.189l.289 1.105c.029.109.101.143.137.146a6.6 6.6 0 0 0 1.142 0c.036-.003.108-.036.137-.146l.289-1.105c.147-.561.549-.967.998-1.189.173-.086.34-.183.5-.29.417-.278.97-.423 1.529-.27l1.103.303c.109.029.175-.016.195-.045.22-.313.411-.644.573-.99.014-.031.021-.11-.059-.19l-.815-.806c-.411-.406-.562-.957-.53-1.456a4.709 4.709 0 0 0 0-.582c-.032-.499.119-1.05.53-1.456l.815-.806c.081-.08.073-.159.059-.19a6.464 6.464 0 0 0-.573-.989c-.02-.03-.085-.076-.195-.046l-1.102.303c-.56.153-1.113.008-1.53-.27a4.44 4.44 0 0 0-.501-.29c-.447-.222-.85-.629-.997-1.189l-.289-1.105c-.029-.11-.101-.143-.137-.146a6.6 6.6 0 0 0-1.142 0ZM11 8a3 3 0 1 1-6 0 3 3 0 0 1 6 0ZM9.5 8a1.5 1.5 0 1 0-3.001.001A1.5 1.5 0 0 0 9.5 8Z"></path></svg>“Settings”\*\*\*\*。 如果看不到“设置”选项卡，请选择“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-kebab-horizontal" aria-label="更多" role="img"><path d="M8 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3ZM1.5 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Zm13 0a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Z"></path></svg>”下拉菜单，然后单击“设置”。

   ![存储库标头的屏幕截图，其中显示了选项卡。 “设置”选项卡以深橙色边框突出显示。](/assets/images/help/repository/repo-actions-settings.png)

3. 在边栏中的“代码、规划和自动化”下， 单击 **Copilot** 然后 **MCP 服务器**。

4. 在“MCP 配置”部分中添加配置。

   为此 personal access token，可以添加以下示例：

   ```javascript copy
    // If you copy and paste this example, you will need to remove the comments prefixed with `//`, which are not valid JSON.
    {
      "mcpServers": {
        "github-mcp-server": {
          "type": "http",
          // Remove "/readonly" to enable wider access to all tools.
          // Then, use the "X-MCP-Toolsets" header to specify which toolsets you'd like to include.
          // Use the "tools" field to select individual tools from the toolsets.
          "url": "https://api.githubcopilot.com/mcp/readonly",
          "tools": ["*"],
          "headers": {
            "X-MCP-Toolsets": "repos,issues,users,pull_requests,code_security,secret_protection,actions,web_search"
          }
        }
      }
    }
   ```

   为此 GitHub App，可以添加以下示例：

   ```javascript copy
    {
      "mcpServers": {
        "github-wider-access": {
          "type": "stdio",
          "command": "docker",
          "args": [
            "run", "--rm", "-i",
            "-e", "GITHUB_APP_ID",
            "-e", "GITHUB_APP_INSTALLATION_ID",
            "-e", "GITHUB_APP_PRIVATE_KEY",
            "-e", "GITHUB_READ_ONLY",
            "-e", "GITHUB_TOOLSETS",
            "ghcr.io/github/github-mcp-server"
          ],
          "env": {
            "GITHUB_APP_ID": "$COPILOT_MCP_GITHUB_APP_ID",
            "GITHUB_APP_INSTALLATION_ID": "$COPILOT_MCP_GITHUB_APP_INSTALLATION_ID",
            "GITHUB_APP_PRIVATE_KEY": "$COPILOT_MCP_GITHUB_APP_PRIVATE_KEY",
            "GITHUB_READ_ONLY": "true",
            "GITHUB_TOOLSETS": "repos,pull_requests"
          },
          "tools": ["*"]
        }
      }
    }
   ```

   有关 MCP 服务器GitHub App的详细信息GitHub，请参阅[GitHub应用身份验证](https://github.com/github/github-mcp-server/blob/main/docs/github-app-auth.md?utm_source=configure-mcp-servers-your-repo-doc-app-auth-gh-mcp-server\&utm_medium=docs\&utm_campaign=universe-2026)。

   有关工具集的详细信息，请参阅远程 MCP 服务器文档中的[](https://github.com/github/github-mcp-server?tab=readme-ov-file\&utm_source=configure-mcp-servers-your-repo-doc-gh-mcp-server-available\&utm_medium=docs\&utm_campaign=universe-2026#available-toolsets)GitHub。

5. 单击“ **保存 MCP 配置**”。

6. 添加代理机密和变量。 可以在组织或存储库级别配置这些配置。 有关详细信息，请参阅“[为 Copilot 云代理配置机密和变量](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/configure-secrets-and-variables)”。

   对于personal access token，添加一个使用你的personal access token值调用`COPILOT_MCP_GITHUB_PERSONAL_ACCESS_TOKEN`的机密。 我们建议使用一个 fine-grained personal access token ，以便可以限制令牌对特定存储库的只读权限的访问权限。 如需了解有关 personal access tokens 的更多信息，请参阅 [管理个人访问令牌](/zh/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)。

   对于 GitHub App，添加前缀为  的 `COPILOT_MCP_`代理机密。 使用机密而不是变量，因此值在云沙盒中运行时也可用 Copilot 。 例如，添加名为 GitHub App ID 的机密`COPILOT_MCP_GITHUB_APP_ID`作为值、使用GitHub App安装 ID 调用`COPILOT_MCP_GITHUB_APP_INSTALLATION_ID`的机密作为值，并将使用私钥调用`COPILOT_MCP_GITHUB_APP_PRIVATE_KEY`GitHub App的机密添加为值。

7. 如果在使用 GitHub MCP 服务器时看到防火墙警告 `api.github.com` ，请添加到`api.github.com`自定义允许列表。 有关详细信息，请参阅“[自定义或禁用GitHub Copilot的防火墙](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall)”。

有关在其他环境中使用 GitHub MCP 服务器的信息，请参阅 [在 IDE 中使用 GitHub MCP 服务器](/zh/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/use-the-github-mcp-server)。

## 禁用 MCP 工具进行代码评审

在存储库设置中，默认启用 Copilot code review 对 MCP 工具的使用。

如果您希望已配置的 MCP 服务器仅对 Copilot cloud agent 可用，而不对 Copilot code review 可用，请禁用此设置。

如果禁用此设置， Copilot code review 则不会在该存储库中调用 MCP 工具进行拉取请求评审，包括来自默认 GitHub 服务器和 Playwright MCP 服务器的工具。

1. 在 GitHub 上，导航到存储库的主页面。
2. 在仓库名称下，单击 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-gear" aria-label="gear" role="img"><path d="M8 0a8.2 8.2 0 0 1 .701.031C9.444.095 9.99.645 10.16 1.29l.288 1.107c.018.066.079.158.212.224.231.114.454.243.668.386.123.082.233.09.299.071l1.103-.303c.644-.176 1.392.021 1.82.63.27.385.506.792.704 1.218.315.675.111 1.422-.364 1.891l-.814.806c-.049.048-.098.147-.088.294.016.257.016.515 0 .772-.01.147.038.246.088.294l.814.806c.475.469.679 1.216.364 1.891a7.977 7.977 0 0 1-.704 1.217c-.428.61-1.176.807-1.82.63l-1.102-.302c-.067-.019-.177-.011-.3.071a5.909 5.909 0 0 1-.668.386c-.133.066-.194.158-.211.224l-.29 1.106c-.168.646-.715 1.196-1.458 1.26a8.006 8.006 0 0 1-1.402 0c-.743-.064-1.289-.614-1.458-1.26l-.289-1.106c-.018-.066-.079-.158-.212-.224a5.738 5.738 0 0 1-.668-.386c-.123-.082-.233-.09-.299-.071l-1.103.303c-.644.176-1.392-.021-1.82-.63a8.12 8.12 0 0 1-.704-1.218c-.315-.675-.111-1.422.363-1.891l.815-.806c.05-.048.098-.147.088-.294a6.214 6.214 0 0 1 0-.772c.01-.147-.038-.246-.088-.294l-.815-.806C.635 6.045.431 5.298.746 4.623a7.92 7.92 0 0 1 .704-1.217c.428-.61 1.176-.807 1.82-.63l1.102.302c.067.019.177.011.3-.071.214-.143.437-.272.668-.386.133-.066.194-.158.211-.224l.29-1.106C6.009.645 6.556.095 7.299.03 7.53.01 7.764 0 8 0Zm-.571 1.525c-.036.003-.108.036-.137.146l-.289 1.105c-.147.561-.549.967-.998 1.189-.173.086-.34.183-.5.29-.417.278-.97.423-1.529.27l-1.103-.303c-.109-.03-.175.016-.195.045-.22.312-.412.644-.573.99-.014.031-.021.11.059.19l.815.806c.411.406.562.957.53 1.456a4.709 4.709 0 0 0 0 .582c.032.499-.119 1.05-.53 1.456l-.815.806c-.081.08-.073.159-.059.19.162.346.353.677.573.989.02.03.085.076.195.046l1.102-.303c.56-.153 1.113-.008 1.53.27.161.107.328.204.501.29.447.222.85.629.997 1.189l.289 1.105c.029.109.101.143.137.146a6.6 6.6 0 0 0 1.142 0c.036-.003.108-.036.137-.146l.289-1.105c.147-.561.549-.967.998-1.189.173-.086.34-.183.5-.29.417-.278.97-.423 1.529-.27l1.103.303c.109.029.175-.016.195-.045.22-.313.411-.644.573-.99.014-.031.021-.11-.059-.19l-.815-.806c-.411-.406-.562-.957-.53-1.456a4.709 4.709 0 0 0 0-.582c-.032-.499.119-1.05.53-1.456l.815-.806c.081-.08.073-.159.059-.19a6.464 6.464 0 0 0-.573-.989c-.02-.03-.085-.076-.195-.046l-1.102.303c-.56.153-1.113.008-1.53-.27a4.44 4.44 0 0 0-.501-.29c-.447-.222-.85-.629-.997-1.189l-.289-1.105c-.029-.11-.101-.143-.137-.146a6.6 6.6 0 0 0-1.142 0ZM11 8a3 3 0 1 1-6 0 3 3 0 0 1 6 0ZM9.5 8a1.5 1.5 0 1 0-3.001.001A1.5 1.5 0 0 0 9.5 8Z"></path></svg>“Settings”\*\*\*\*。 如果看不到“设置”选项卡，请选择“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-kebab-horizontal" aria-label="更多" role="img"><path d="M8 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3ZM1.5 9a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Zm13 0a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Z"></path></svg>”下拉菜单，然后单击“设置”。

   ![存储库标头的屏幕截图，其中显示了选项卡。 “设置”选项卡以深橙色边框突出显示。](/assets/images/help/repository/repo-actions-settings.png)
3. 在边栏中的“代码、规划和自动化”下， 单击 **Copilot**，然后单击 **代码评审**。
4. 单击**允许 Copilot 在审查拉取请求时使用 MCP 工具**开关，以禁用该设置。

## 后续步骤

* [为 GitHub Copilot CLI 添加 MCP 服务器](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers)
* [使用 GitHub Copilot 进行代码审查](/zh/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review)
* [为Copilot cloud agent创建自定义代理](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/create-custom-agents)
* [在 GitHub Actions 上为代理配置开发环境](/zh/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment)
* [使用模型上下文协议（MCP）服务器来扩展 GitHub Copilot 聊天功能](/zh/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/extend-copilot-chat-with-mcp)