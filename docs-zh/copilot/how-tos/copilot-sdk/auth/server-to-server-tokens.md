# 服务器到服务器身份验证

当服务需要在没有用户凭据的情况下代表组织发起 Copilot 请求时，请使用短期有效的安装访问令牌。 在GitHub Actions中，改用内置GITHUB_TOKEN。

<!-- markdownlint-disable GHD046 GHD005 -->

<!-- Suppressed: GHD046 (outdated release terminology), GHD005 (hardcoded data variable) -->

## GitHub Actions

对于组织拥有的仓库中的工作流，授予内置令牌发出 Copilot 请求的权限：

```yaml
permissions:
  contents: read
  copilot-requests: write

jobs:
  copilot:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - run: your-application
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

必须启用组织的**允许使用向组织计费的 Copilot CLI** 策略。 此方法不需要GitHub应用或存储的身份验证机密。 有关详细信息，请参阅 [在 GitHub Actions 中使用 GITHUB\_TOKEN 运行 Copilot CLI](/zh/copilot/how-tos/copilot-cli/use-copilot-cli-in-actions)。

## 其他服务和 CI 系统

对于GitHub Actions之外的服务：

1. 创建GitHub应用，并将**Copilot请求**组织权限设置为**只读**。

2. 将其安装到应将使用情况归属到该组织并向其计费的组织中。

3. 具有Copilot权限的 [为 GitHub 应用生成安装访问令牌](/zh/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app)：

   ```json
   {
     "permissions": {
       "organization_copilot_requests": "read"
     }
   }
   ```

4. 将生成的 `ghs_` 令牌传递给 SDK 的 `gitHubToken`或 `github_token`等效选项。 对于现有运行时 URI，请改为在运行时进程上将其设置为 `COPILOT_GITHUB_TOKEN`。

必须为该组织启用来自 GitHub App 安装的 Copilot 请求。 安装令牌在一小时后过期。

> [!NOTE]
> 无需用户登录。
> `useLoggedInUser: false` 关闭自动凭据发现，包括环境变量令牌，例如 `COPILOT_GITHUB_TOKEN`，因此请通过 SDK 的显式令牌选项传递安装令牌。

## 配置运行时

以下示例假定铸造的令牌存储在 `INSTALLATION_TOKEN` 中。 它们仅将其传递给子运行时，并禁用回退到存储的用户凭据。

<div class="ghd-codetabs">
<div class="ghd-codetab" data-lang="typescript" data-label="TypeScript"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">TypeScript</div>

```typescript
import { CopilotClient, RuntimeConnection } from "@github/copilot-sdk";

const token = process.env.INSTALLATION_TOKEN;
if (!token) throw new Error("INSTALLATION_TOKEN is required");

const client = new CopilotClient({
    connection: RuntimeConnection.forStdio(),
    gitHubToken: token,
    useLoggedInUser: false,
});
```

</div>

<div class="ghd-codetab" data-lang="python" data-label="Python"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">Python</div>

```python
import os

from copilot import CopilotClient, RuntimeConnection

client = CopilotClient(
    connection=RuntimeConnection.for_stdio(),
    github_token=os.environ["INSTALLATION_TOKEN"],
    use_logged_in_user=False,
)
```

</div>

<div class="ghd-codetab" data-lang="go" data-label="Go"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">Go</div>

```golang
package main

import (
    "log"
    "os"

    copilot "github.com/github/copilot-sdk/go"
)

func main() {
    token, ok := os.LookupEnv("INSTALLATION_TOKEN")
    if !ok {
        log.Fatal("INSTALLATION_TOKEN is required")
    }
    client := copilot.NewClient(&copilot.ClientOptions{
        Connection:      copilot.StdioConnection{},
        GitHubToken:     token,
        UseLoggedInUser: copilot.Bool(false),
    })
    _ = client
}
```

</div>

<div class="ghd-codetab" data-lang="rust" data-label="Rust"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">Rust</div>

```rust
use github_copilot_sdk::{ClientOptions, Transport};

fn main() {
    let token = std::env::var("INSTALLATION_TOKEN").expect("INSTALLATION_TOKEN is required");
    let options = ClientOptions::new()
        .with_transport(Transport::Stdio)
        .with_github_token(token)
        .with_use_logged_in_user(false);
    drop(options);
}
```

</div>

<div class="ghd-codetab" data-lang="dotnet" data-label=".NET"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">.NET</div>

```csharp
using GitHub.Copilot;

var token = Environment.GetEnvironmentVariable("INSTALLATION_TOKEN")
    ?? throw new InvalidOperationException("INSTALLATION_TOKEN is required");

await using var client = new CopilotClient(new CopilotClientOptions
{
    Connection = RuntimeConnection.ForStdio(),
    GitHubToken = token,
    UseLoggedInUser = false,
});
```

</div>

<div class="ghd-codetab" data-lang="java" data-label="Java"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">Java</div>

```java
import com.github.copilot.CopilotClient;
import com.github.copilot.rpc.CopilotClientOptions;
import java.util.Objects;

var token = Objects.requireNonNull(
    System.getenv("INSTALLATION_TOKEN"), "INSTALLATION_TOKEN is required");

try (var client = new CopilotClient(new CopilotClientOptions()
        .setGitHubToken(token)
        .setUseLoggedInUser(false))) {
    // Use the client.
}
```

</div>

</div>

对于进程内 FFI，请使用相同的令牌选项。当 `useLoggedInUser` 为 false 时，会忽略主机进程中的环境变量令牌。 对于现有的运行时 URI，在该运行时进程上设置 `COPILOT_GITHUB_TOKEN`。

## 刷新令牌

在当前令牌过期之前，先挖掘新的安装令牌。 对于子进程，请使用新令牌重启 SDK 客户端。 对于进程内或现有运行时，请使用新令牌重启主机运行时。

## Billing

使用情况归属于拥有 GitHub 应用安装的组织，并向其计费。

## Troubleshooting

| 症状                                                                         | 检查                                                                                               |
| -------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| `401 Unauthorized`                                                         | 令牌可能已过期或无效。 生成新的安装令牌。                                                                            |
| `403`表明未启用具有GitHub应用安装访问令牌的Copilot请求                                       | 确认该组织支持适用于 Copilot 的 GitHub App 安装身份验证。                                                          |
| `No GitHub OAuth token or Copilot HMAC key provided` 或 `Not authenticated` | 确认安装令牌是通过 SDK 的显式令牌选项传递的。 使用 `useLoggedInUser: false` 时，运行时会忽略 `COPILOT_GITHUB_TOKEN` 和其他环境变量令牌。 |
| `403 Forbidden`来自 Copilot API                                              | 确认安装具有组织**Copilot Requests**权限，然后生成一个新令牌。                                                        |
| 请求的模型不可用                                                                   | 确认组织的 Copilot 策略允许使用该模型，并且随附的运行时支持它。                                                             |
| 错误的帐户计费                                                                    | 确认该安装归属于目标组织。                                                                                    |

## 延伸阅读

* [Authentication](/zh/copilot/how-tos/copilot-sdk/auth/authenticate)：其他身份验证方法和优先级
* [为 GitHub 应用生成安装访问令牌](/zh/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app)：GitHub创建应用令牌