# 为 GitHub Enterprise 配置 GitHub MCP 服务器

了解如何将 GitHub Model Context Protocol (MCP) 服务器配置为与 GitHub Enterprise Server 或 带有数据驻留权的 GitHub Enterprise Cloud 一起使用。

GitHub MCP 服务器可配置为使用GitHub Enterprise Server和 带有数据驻留权的 GitHub Enterprise Cloud。 配置步骤因使用的是远程或本地 MCP 服务器而异。

## 关于企业 MCP 服务器配置

GitHub MCP 服务器支持两种企业部署类型：

* **[带有数据驻留权的 GitHub Enterprise Cloud](#configuring-the-remote-mcp-server-for-github-enterprise-cloud-with-data-residency)**：支持远程和本地 MCP 服务器配置
* **[GitHub Enterprise Server](#configuring-the-local-mcp-server-for-enterprise)**： **仅支持本地 MCP 服务器配置**

> [!IMPORTANT]
> GitHub Enterprise Server**不支持**远程 MCP 服务器托管。 如果使用 GitHub Enterprise Server， **则必须** 使用 [“为企业配置本地 MCP 服务器”中所述的本地 MCP 服务器](#configuring-the-local-mcp-server-for-enterprise)配置。 跳过下面的远程 MCP 服务器配置部分。

## 先决条件

* 一个GitHub Enterprise Server实例或一个具有GitHub Enterprise Cloud的数据驻留帐户
* 你在GitHub编辑器中配置的 MCP 服务器。 请参阅“[设置 GitHub MCP 服务器](/zh/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/set-up-the-github-mcp-server)”。

## 配置远程 MCP 服务器 带有数据驻留权的 GitHub Enterprise Cloud

> [!NOTE]
> 本部分 **仅适用于**带有数据驻留权的 GitHub Enterprise Cloud. 如果使用 GitHub Enterprise Server，请跳到 [为企业配置本地 MCP 服务器](#configuring-the-local-mcp-server-for-enterprise)。

<div class="ghd-tool vscode">

带有数据驻留权的 GitHub Enterprise Cloud 可以使用远程 MCP 服务器。 若要对其进行配置，需要更新 MCP 服务器 URL 以指向 GitHub Enterprise Cloud 实例。

例如，如果 GitHub Enterprise Cloud 实例是 `https://octocorp.ghe.com`，则 MCP 服务器 URL 将为 `https://copilot-api.octocorp.ghe.com/mcp`。

1. 在 Visual Studio Code 中，按 <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>（Windows/Linux） / <kbd>Command</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>（Mac）打开命令板。

2. 键入并选择 **MCP：打开用户配置**。

3. 在设置文件中，找到该 `servers` 部分。 如果已配置 GitHub MCP 服务器，则会看到一个 `github` 条目。

4. 更新字段 `url` 以指向 GitHub Enterprise Cloud 实例。

**选项 A：使用 PAT 身份验证**

```json copy
{
  "servers": {
    "github": {
      "type": "http",
      "url": "https://copilot-api.SUBDOMAIN.ghe.com/mcp",
      "headers": {
        "Authorization": "Bearer ${input:github_mcp_pat}"
      }
    }
  },
  "inputs": [
    {
      "type": "promptString",
      "id": "github_mcp_pat",
      "description": "GitHub PAT",
      "password": true
    }
  ]
}
```

**选项 B：使用 OAuth 身份验证**

```json copy
{
  "servers": {
    "github": {
      "type": "http",
      "url": "https://copilot-api.SUBDOMAIN.ghe.com/mcp"
    }
  }
}
```

用你的`SUBDOMAIN.ghe.com`子域替换GHE.com。

1. 保存文件。

2. 将 OAuth 与 带有数据驻留权的 GitHub Enterprise Cloud 配合使用时，将 VS Code 设置配置为指向 GitHub Enterprise Cloud 实例。 将以下内容添加到 [VS Code 用户设置](https://code.visualstudio.com/docs/configure/settings#_user-settings)：

   ```json
   {
     "github-enterprise.uri": "https://copilot-api.SUBDOMAIN.ghe.com/mcp"
   }
   ```

3. 重新启动 Visual Studio Code 或重新加载窗口，使更改生效。

</div>

<div class="ghd-tool visualstudio">

GitHub Enterprise Cloud 具有数据驻留功能时可以使用远程 MCP 服务器。 若要对其进行配置，需要更新 MCP 服务器 URL 以指向 GitHub Enterprise Cloud 实例。

例如，如果 GitHub Enterprise Cloud 实例是 `https://octocorp.ghe.com`，则 MCP 服务器 URL 将为 `https://copilot-api.octocorp.ghe.com/mcp`。

1. 在Visual Studio菜单栏中，单击“**视图**”，然后单击**GitHub Copilot Chat**。
2. 在聊天面板底部，从模式下拉列表中选择“Agent”\*\*\*\*。
3. 在 Copilot Chat 窗口中，单击工具图标，然后单击工具选取器窗口中的加号图标。
4. 在“Configure MCP server”弹出窗口中，填写各字段。
   1. 对于“服务器 ID”，请键入 `github`。
   2. 对于“Type”，从下拉列表中选择“HTTP/SSE”。
   3. 对于“URL”，请键入`https://copilot-api.YOURSUBDOMAIN.ghe.com/mcp`，将`YOURSUBDOMAIN`替换为你的GitHub Enterprise Cloud子域。
   4. 在“Headers”下添加一个新标头，命名为“Authorization”，并将其值设置为 `Bearer YOUR_GITHUB_PAT`，然后将“YOUR\_GITHUB\_PAT”替换为你的 personal access token。
5. 单击“ **保存**”。

</div>

<div class="ghd-tool jetbrains">

GitHub Enterprise Cloud 具有数据驻留功能时可以使用远程 MCP 服务器。 若要对其进行配置，需要更新 MCP 服务器 URL 以指向 GitHub Enterprise Cloud 实例。

例如，如果 GitHub Enterprise Cloud 实例是 `https://octocorp.ghe.com`，则 MCP 服务器 URL 将为 `https://copilot-api.octocorp.ghe.com/mcp`。

1. 在右下角，单击“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>”\*\*\*\*。
2. 在菜单中，选择“Open Chat”，确保处于代理模式，然后单击聊天窗口底部的工具图标（称为“配置 MCP 服务器”）。
3. 单击“Add MCP Tools”\*\*\*\*。
4. 在`mcp.json`文件中，添加以下配置，将`YOURSUBDOMAIN`替换为您的GitHub Enterprise Cloud子域名，将`YOUR_GITHUB_PAT`替换为您的personal access token。

   ```json copy
   {
     "servers": {
       "github": {
         "url": "https://copilot-api.YOURSUBDOMAIN.ghe.com/mcp",
         "requestInit": {
           "headers": {
             "Authorization": "Bearer YOUR_GITHUB_PAT"
           }
         }
       }
     }
   }
   ```

</div>

<div class="ghd-tool xcode">

GitHub Enterprise Cloud 具有数据驻留功能时可以使用远程 MCP 服务器。 若要对其进行配置，需要更新 MCP 服务器 URL 以指向 GitHub Enterprise Cloud 实例。

例如，如果 GitHub Enterprise Cloud 实例是 `https://octocorp.ghe.com`，则 MCP 服务器 URL 将为 `https://copilot-api.octocorp.ghe.com/mcp`。

1. 打开适用于 Xcode 的 GitHub Copilot 扩展，并转到“Settings”。
   * 或者，可以在活动的 Xcode 工作区中，通过以下方式找到设置：单击菜单栏中的“Editor”****，选择“GitHub Copilot”****，然后单击“Open GitHub Copilot for Xcode Settings”\*\*\*\*。
2. 选择“MCP”选项卡，然后单击“Edit Config”\*\*\*\*\*\*\*\*。
3. 添加以下配置，将`YOURSUBDOMAIN`替换为您的GitHub Enterprise Cloud子域，将`YOUR_GITHUB_PAT`替换为您的personal access token：

   ```json copy
   {
     "servers": {
       "github": {
         "url": "https://copilot-api.YOURSUBDOMAIN.ghe.com/mcp",
         "requestInit": {
           "headers": {
             "Authorization": "Bearer YOUR_GITHUB_PAT"
           }
         }
       }
     }
   }
   ```

</div>

<div class="ghd-tool eclipse">

GitHub Enterprise Cloud 具有数据驻留功能时可以使用远程 MCP 服务器。 若要对其进行配置，需要更新 MCP 服务器 URL 以指向 GitHub Enterprise Cloud 实例。

例如，如果 GitHub Enterprise Cloud 实例是 `https://octocorp.ghe.com`，则 MCP 服务器 URL 将为 `https://copilot-api.octocorp.ghe.com/mcp`。

1. 在 Eclipse 底部的状态栏中，单击 Copilot 图标 (<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>)。

2. 在菜单中选择“Open Chat”\*\*\*\*，然后在聊天窗口中单击“Configure Tools...”图标。
   * 或者，可以选择“Edit preferences”****，然后在左窗格中展开 GitHub Copilot 并单击“MCP”****。

3. 在“服务器配置”下添加以下配置，将`YOURSUBDOMAIN`替换为您的GitHub Enterprise Cloud子域，并将`YOUR_GITHUB_PAT`替换为您的personal access token：

   ```json copy
   {
     "servers": {
       "github": {
         "url": "https://copilot-api.YOURSUBDOMAIN.ghe.com/mcp",
         "requestInit": {
           "headers": {
             "Authorization": "Bearer YOUR_GITHUB_PAT"
           }
         }
       }
     }
   }
   ```

4. 单击 **“应用”**。

</div>

## 为企业配置本地 MCP 服务器

具有数据驻留能力的 GitHub Enterprise Server 和 GitHub Enterprise Cloud 支持本地 MCP 服务器。 可以使用`GITHUB_HOST`环境变量或命令行标志`--gh-host`配置本地服务器。

### 重要注意事项

* **对于GitHub Enterprise Server**：在主机名前添加`https://` URI方案，因为如果不这样做，它将默认为`http://`，而GitHub Enterprise Server不支持此方案。
* **对于 GitHub Enterprise Cloud 数据驻留**：将 `https://YOURSUBDOMAIN.ghe.com` 用作主机名。

### 使用 Docker 进行配置

<div class="ghd-tool vscode">

要在Visual Studio Code使用 Docker 配置本地 MCP 服务器，请按以下步骤进行：

1. 在 Visual Studio Code 中，按 <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>（Windows/Linux） / <kbd>Command</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>（Mac）打开命令板。

2. 键入并选择 **MCP：打开用户配置**。

3. 在设置文件中，找到分区 `servers` ，或者创建它（如果不存在）。

4. 添加以下配置：

**对于 GitHub Enterprise Server：**

```json copy
{
  "inputs": [
    {
      "type": "promptString",
      "id": "github_token",
      "description": "GitHub PAT",
      "password": true
    }
  ],
  "servers": {
    "github": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "GITHUB_PERSONAL_ACCESS_TOKEN",
        "-e",
        "GITHUB_HOST",
        "ghcr.io/github/github-mcp-server"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${input:github_token}",
        "GITHUB_HOST": "https://YOUR_GHES_HOSTNAME"
      }
    }
  }
}
```

将`YOUR_GHES_HOSTNAME`替换为您的GitHub Enterprise Server主机名（例如`https://github.example.com`）。

**对于具有数据驻留能力的 GitHub Enterprise Cloud：**

```json copy
{
  "inputs": [
    {
      "type": "promptString",
      "id": "github_token",
      "description": "GitHub PAT",
      "password": true
    }
  ],
  "servers": {
    "github": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "GITHUB_PERSONAL_ACCESS_TOKEN",
        "-e",
        "GITHUB_HOST",
        "ghcr.io/github/github-mcp-server"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${input:github_token}",
        "GITHUB_HOST": "https://YOURSUBDOMAIN.ghe.com"
      }
    }
  }
}
```

用你的`YOURSUBDOMAIN`子域替换GitHub Enterprise Cloud。

1. 保存文件。
2. 重新启动 Visual Studio Code 或重新加载窗口，使更改生效。

</div>

<div class="ghd-tool visualstudio">

若要使用 Docker Visual Studio配置本地 MCP 服务器，需要手动编辑 `mcp.json` 该文件。

1. 在`mcp.json`中打开Visual Studio文件。 该文件通常位于用户配置文件目录中。

2. 添加以下配置：

**对于 GitHub Enterprise Server：**

```json copy
{
  "mcp": {
    "inputs": [
      {
        "type": "promptString",
        "id": "github_token",
        "description": "GitHub PAT",
        "password": true
      }
    ],
    "servers": {
      "github": {
        "command": "docker",
        "args": [
          "run",
          "-i",
          "--rm",
          "-e",
          "GITHUB_PERSONAL_ACCESS_TOKEN",
          "-e",
          "GITHUB_HOST",
          "ghcr.io/github/github-mcp-server"
        ],
        "env": {
          "GITHUB_PERSONAL_ACCESS_TOKEN": "${input:github_token}",
          "GITHUB_HOST": "https://YOUR_GHES_HOSTNAME"
        }
      }
    }
  }
}
```

将`YOUR_GHES_HOSTNAME`替换为您的GitHub Enterprise Server主机名（例如`https://github.example.com`）。

**对于具有数据驻留能力的 GitHub Enterprise Cloud：**

```json copy
{
  "mcp": {
    "inputs": [
      {
        "type": "promptString",
        "id": "github_token",
        "description": "GitHub PAT",
        "password": true
      }
    ],
    "servers": {
      "github": {
        "command": "docker",
        "args": [
          "run",
          "-i",
          "--rm",
          "-e",
          "GITHUB_PERSONAL_ACCESS_TOKEN",
          "-e",
          "GITHUB_HOST",
          "ghcr.io/github/github-mcp-server"
        ],
        "env": {
          "GITHUB_PERSONAL_ACCESS_TOKEN": "${input:github_token}",
          "GITHUB_HOST": "https://YOURSUBDOMAIN.ghe.com"
        }
      }
    }
  }
}
```

用你的`YOURSUBDOMAIN`子域替换GitHub Enterprise Cloud。

1. 保存文件。

</div>

<div class="ghd-tool jetbrains">

若要在 JetBrains IDE 中使用 Docker 配置本地 MCP 服务器，请执行以下作：

1. 在右下角，单击“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>”\*\*\*\*。

2. 在菜单中，选择“Open Chat”，确保处于代理模式，然后单击聊天窗口底部的工具图标（称为“配置 MCP 服务器”）。

3. 单击“Add MCP Tools”\*\*\*\*。

4. 添加以下配置：

**对于 GitHub Enterprise Server：**

```json copy
{
  "inputs": [
    {
      "type": "promptString",
      "id": "github_token",
      "description": "GitHub PAT",
      "password": true
    }
  ],
  "servers": {
    "github": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "GITHUB_PERSONAL_ACCESS_TOKEN",
        "-e",
        "GITHUB_HOST",
        "ghcr.io/github/github-mcp-server"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${input:github_token}",
        "GITHUB_HOST": "https://YOUR_GHES_HOSTNAME"
      }
    }
  }
}
```

将`YOUR_GHES_HOSTNAME`替换为您的GitHub Enterprise Server主机名（例如`https://github.example.com`）。

**对于具有数据驻留能力的 GitHub Enterprise Cloud：**

```json copy
{
  "inputs": [
    {
      "type": "promptString",
      "id": "github_token",
      "description": "GitHub PAT",
      "password": true
    }
  ],
  "servers": {
    "github": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "GITHUB_PERSONAL_ACCESS_TOKEN",
        "-e",
        "GITHUB_HOST",
        "ghcr.io/github/github-mcp-server"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${input:github_token}",
        "GITHUB_HOST": "https://YOURSUBDOMAIN.ghe.com"
      }
    }
  }
}
```

用你的`YOURSUBDOMAIN`子域替换GitHub Enterprise Cloud。

</div>

<div class="ghd-tool xcode">

若要在 Xcode 中使用 Docker 配置本地 MCP 服务器，请执行以下作：

1. 打开适用于 Xcode 的 GitHub Copilot 扩展，并转到“Settings”。
   * 或者，可以在活动的 Xcode 工作区中，通过以下方式找到设置：单击菜单栏中的“Editor”****，选择“GitHub Copilot”****，然后单击“Open GitHub Copilot for Xcode Settings”\*\*\*\*。

2. 选择“MCP”选项卡，然后单击“Edit Config”\*\*\*\*\*\*\*\*。

3. 添加以下配置：

**对于 GitHub Enterprise Server：**

```json copy
{
  "inputs": [
    {
      "type": "promptString",
      "id": "github_token",
      "description": "GitHub PAT",
      "password": true
    }
  ],
  "servers": {
    "github": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "GITHUB_PERSONAL_ACCESS_TOKEN",
        "-e",
        "GITHUB_HOST",
        "ghcr.io/github/github-mcp-server"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${input:github_token}",
        "GITHUB_HOST": "https://YOUR_GHES_HOSTNAME"
      }
    }
  }
}
```

将`YOUR_GHES_HOSTNAME`替换为您的GitHub Enterprise Server主机名（例如`https://github.example.com`）。

**对于具有数据驻留能力的 GitHub Enterprise Cloud：**

```json copy
{
  "inputs": [
    {
      "type": "promptString",
      "id": "github_token",
      "description": "GitHub PAT",
      "password": true
    }
  ],
  "servers": {
    "github": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "GITHUB_PERSONAL_ACCESS_TOKEN",
        "-e",
        "GITHUB_HOST",
        "ghcr.io/github/github-mcp-server"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${input:github_token}",
        "GITHUB_HOST": "https://YOURSUBDOMAIN.ghe.com"
      }
    }
  }
}
```

用你的`YOURSUBDOMAIN`子域替换GitHub Enterprise Cloud。

</div>

<div class="ghd-tool eclipse">

若要在 Eclipse 中使用 Docker 配置本地 MCP 服务器，请执行以下作：

1. 在 Eclipse 底部的状态栏中，单击 Copilot 图标 (<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-copilot" aria-label="copilot" role="img"><path d="M7.998 15.035c-4.562 0-7.873-2.914-7.998-3.749V9.338c.085-.628.677-1.686 1.588-2.065.013-.07.024-.143.036-.218.029-.183.06-.384.126-.612-.201-.508-.254-1.084-.254-1.656 0-.87.128-1.769.693-2.484.579-.733 1.494-1.124 2.724-1.261 1.206-.134 2.262.034 2.944.765.05.053.096.108.139.165.044-.057.094-.112.143-.165.682-.731 1.738-.899 2.944-.765 1.23.137 2.145.528 2.724 1.261.566.715.693 1.614.693 2.484 0 .572-.053 1.148-.254 1.656.066.228.098.429.126.612.012.076.024.148.037.218.924.385 1.522 1.471 1.591 2.095v1.872c0 .766-3.351 3.795-8.002 3.795Zm0-1.485c2.28 0 4.584-1.11 5.002-1.433V7.862l-.023-.116c-.49.21-1.075.291-1.727.291-1.146 0-2.059-.327-2.71-.991A3.222 3.222 0 0 1 8 6.303a3.24 3.24 0 0 1-.544.743c-.65.664-1.563.991-2.71.991-.652 0-1.236-.081-1.727-.291l-.023.116v4.255c.419.323 2.722 1.433 5.002 1.433ZM6.762 2.83c-.193-.206-.637-.413-1.682-.297-1.019.113-1.479.404-1.713.7-.247.312-.369.789-.369 1.554 0 .793.129 1.171.308 1.371.162.181.519.379 1.442.379.853 0 1.339-.235 1.638-.54.315-.322.527-.827.617-1.553.117-.935-.037-1.395-.241-1.614Zm4.155-.297c-1.044-.116-1.488.091-1.681.297-.204.219-.359.679-.242 1.614.091.726.303 1.231.618 1.553.299.305.784.54 1.638.54.922 0 1.28-.198 1.442-.379.179-.2.308-.578.308-1.371 0-.765-.123-1.242-.37-1.554-.233-.296-.693-.587-1.713-.7Z"></path><path d="M6.25 9.037a.75.75 0 0 1 .75.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 .75-.75Zm4.25.75v1.501a.75.75 0 0 1-1.5 0V9.787a.75.75 0 0 1 1.5 0Z"></path></svg>)。

2. 在菜单中选择“Open Chat”\*\*\*\*，然后在聊天窗口中单击“Configure Tools...”图标。
   * 或者，可以选择“Edit preferences”****，然后在左窗格中展开 GitHub Copilot 并单击“MCP”****。

3. 在“Server Configurations”下添加以下配置：

**对于 GitHub Enterprise Server：**

```json copy
{
  "inputs": [
    {
      "type": "promptString",
      "id": "github_token",
      "description": "GitHub PAT",
      "password": true
    }
  ],
  "servers": {
    "github": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "GITHUB_PERSONAL_ACCESS_TOKEN",
        "-e",
        "GITHUB_HOST",
        "ghcr.io/github/github-mcp-server"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${input:github_token}",
        "GITHUB_HOST": "https://YOUR_GHES_HOSTNAME"
      }
    }
  }
}
```

将`YOUR_GHES_HOSTNAME`替换为您的GitHub Enterprise Server主机名（例如`https://github.example.com`）。

**对于具有数据驻留能力的 GitHub Enterprise Cloud：**

```json copy
{
  "inputs": [
    {
      "type": "promptString",
      "id": "github_token",
      "description": "GitHub PAT",
      "password": true
    }
  ],
  "servers": {
    "github": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "GITHUB_PERSONAL_ACCESS_TOKEN",
        "-e",
        "GITHUB_HOST",
        "ghcr.io/github/github-mcp-server"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${input:github_token}",
        "GITHUB_HOST": "https://YOURSUBDOMAIN.ghe.com"
      }
    }
  }
}
```

用你的`YOURSUBDOMAIN`子域替换GitHub Enterprise Cloud。

1. 单击 **“应用”**。

</div>

### 从源生成时的配置

如果要从源而不是使用 Docker 生成 MCP 服务器，则可以设置 `GITHUB_HOST` 环境变量或使用 `--gh-host` 命令行标志：

**使用环境变量：**

```bash
export GITHUB_HOST="https://YOUR_GHES_OR_GHEC_HOSTNAME"
./github-mcp-server stdio
```

**使用命令行标志：**

```bash
./github-mcp-server --gh-host \
  "https://YOUR_GHES_OR_GHEC_HOSTNAME" stdio
```

用您的`YOUR_GHES_OR_GHEC_HOSTNAME`主机名（例如GitHub Enterprise Server）或`https://github.example.com`主机名（例如GitHub Enterprise Cloud）替换`https://octocorp.ghe.com`。

## 后续步骤

* 若要了解如何使用 GitHub MCP 服务器，请参阅 [在 IDE 中使用 GitHub MCP 服务器](/zh/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/use-the-github-mcp-server)。
* 若要了解如何为 GitHub MCP 服务器配置工具集，请参阅 [为 GitHub MCP 服务器配置工具集](/zh/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/configure-toolsets)。