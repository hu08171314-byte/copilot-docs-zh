# GitHub Copilot CLI 配置目录

查找有关 ~/.copilot 目录的信息，其中 Copilot CLI 存储配置、会话数据和自定义项。

Copilot CLI 将其配置、会话历史记录、日志和自定义存储在计算机上的单个目录中。 默认情况下，此目录为 `~/.copilot` （即 `$HOME/.copilot`） 。

本文介绍此目录的内容以及如何使用它们。

## 目录概述

该 `~/.copilot` 目录包含以下顶级项。

| 路径                        | 类型   | 说明                              |
| ------------------------- | ---- | ------------------------------- |
| `agents/`                 | 目录   | 个人自定义代理定义                       |
| `config.json`             | File | 自动管理的应用程序状态（身份验证、已安装的插件和其他内部数据） |
| `copilot-instructions.md` | File | 个人自定义说明（适用于所有会话）                |
| `extensions/`             | 目录   | 由 CLI 加载的个人扩展                   |
| `hooks/`                  | 目录   | 用户级挂钩脚本                         |
| `ide/`                    | 目录   | IDE 集成状态                        |
| `installed-plugins/`      | 目录   | 已安装的插件文件                        |
| `instructions/`           | 目录   | 其他个人 `*.instructions.md` 文件     |
| `logs/`                   | 目录   | 会话日志文件                          |
| `lsp-config.json`         | File | 用户级 LSP 服务器定义                   |
| `mcp-config.json`         | File | 用户级 MCP 服务器定义                   |
| `mcp-oauth-config/`       | 目录   | MCP OAuth 令牌和注册后备存储             |
| `mcp-secrets/`            | 目录   | MCP 密钥占位符的本地后备存储和索引             |
| `permissions-config.json` | File | 每个项目保存的工具和目录权限                  |
| `plugin-data/`            | 目录   | 已安装插件的持久数据                      |
| `providers.json`          | File | 用户级自带密钥（BYOK）提供程序和模型注册表         |
| `session-state/`          | 目录   | 会话历史记录和工作区数据                    |
| `command-history-state/`  | 目录   | 命令历史记录数据                        |
| `session-store.db`        | File | 用于跨会话数据的 SQLite 数据库             |
| `settings.json`           | File | 个人配置设置                          |
| `skills/`                 | 目录   | 个人自定义技能定义                       |

> [!NOTE]
> 并非所有项都立即出现。 有些是在首次使用特定功能时按需创建的，例如， `installed-plugins/` 仅在安装第一个插件后显示。

## 用户可编辑的文件

以下文件旨在由你直接编辑，或通过 CLI 命令进行管理。

### `settings.json`

这是用于 Copilot CLI 的主配置文件。 在会话中，可以使用交互式 `/settings` 命令更改特定值，或运行 `/settings KEY VALUE` 以设置单个值。 请参阅“[使用 \`/settings\` 命令更改设置](/zh/copilot/how-tos/copilot-cli/customize-copilot/change-settings)”。 或者，可以直接在文本编辑器中编辑 `settings.json` 文件。 该文件支持带有注释的 JSON（JSONC）。

默认情况下，此文件位于 `~/.copilot` 目录（即用户级配置目录）。 它包含所有存储库的全局用户级默认值。 可以通过将环境变量设置为 `COPILOT_HOME` 其他路径来更改此目录的位置。

> [!NOTE]
> 用户可编辑的设置存储在 `settings.json`. 这些设置最初存储在 `config.json` 中。 在`config.json`中的任何用户设置都将被忽略。 该文件用于存储内部状态，例如已安装的插件和受信任的文件夹。

如果 `settings.json` 读取、解析或验证失败，Copilot CLI 会忽略无效值，并在时间线上显示启动警告，指导你转到 `/settings` 命令的“问题”\*\*\*\* 选项卡。 打开该选项卡以查看特定错误，然后修复报告的问题以还原受影响的设置。

如果 `settings.json` 包含某个不是已识别设置的顶级键（例如拼写错误），Copilot CLI 会在 \*\*\*\* 命令的 `/settings` 选项卡中列出它，而不是在时间线或 stderr 中列出。 当任何配置范围出现问题时，该选项卡的标签会显示一个计数（例如 `Problems (2)`）。
`$schema` 可被容忍，且从不报告。

如果 `~/.copilot/settings.json` 是符号链接（例如，通过 dotfiles 存储库同步设置），则 `/settings` 命令的写入操作将沿用该符号链接并更新其目标，而非将符号链接替换为普通文件。

有关设置的完整列表及其与存储库级配置交互的方式，请参阅本文后面的 [配置文件设置](#configuration-file-settings) 。

> [!TIP]
> 在终端中运行 `copilot help config` 以获取快速参考。

在会话外部的 shell 中使用 `copilot config`，以非交互方式读取或更改设置；它是 `/settings` 斜杠命令对应的脚本方式。 添加 `--repo` 或 `--local` 以将目标设为 `.github/copilot/settings.json` 或 `.github/copilot/settings.local.json`，而不是用户设置文件；只有[存储库可重写的键](#repository-settings-githubcopilotsettingsjson)才能写入其中。 有关完整命令参考，请参阅 [GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#using-copilot-config) 。

### `copilot-instructions.md`

适用于所有会话的个人自定义说明，无论你正在使用哪个项目。 此文件的工作方式与存储库级别 `copilot-instructions.md` 相同，但全局应用。

有关详细信息，请参阅“[为GitHub Copilot添加存储库自定义说明](/zh/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)”。

### `instructions/`

将此处的其他个人说明文件存储为 `*.instructions.md` 文件。 这些内容将与 `copilot-instructions.md` 一起加载，并适用于所有会话。 可以按主题组织说明，例如 `~/.copilot/instructions/code-style.instructions.md`。

### `mcp-config.json`

定义用户级别可用的 MCP（模型上下文协议）服务器。 无论你处于哪个项目目录，这些服务器都可以在所有会话中使用。 项目级 MCP 配置（在 `.mcp.json` 或 `.github/mcp.json` 中）在当服务器名称冲突时，优先于用户级定义。

服务器定义在顶级 `mcpServers` 对象中以服务器名称作为键：

```json
{
  "mcpServers": {
    "my-server": {
      "command": "npx",
      "args": ["-y", "@example/mcp-server"],
      "tools": ["*"]
    }
  }
}
```

配置值支持 shell 样式环境变量扩展。

| Syntax            | 说明                                      |
| ----------------- | --------------------------------------- |
| `$VAR`            | 展开为 `VAR` 环境变量的值。                       |
| `${VAR}`          | 展开为 `VAR` 环境变量的值。                       |
| `${VAR:-default}` | 展开为 `VAR` 的值；如果变量未定义，则展开为 `default` 的值。 |

有关详细信息，请参阅“[为 GitHub Copilot CLI 添加 MCP 服务器](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers)”。

### `lsp-config.json`

定义在用户级别提供的语言服务器协议标准（LSP）服务器。 这些服务器向代理提供语言智能（诊断、完成等）。 使用 `/lsp` 斜杠命令管理此文件，或直接对其进行编辑。

有关详细信息，请参阅“[为 GitHub Copilot CLI 添加 LSP 服务器](/zh/copilot/how-tos/copilot-cli/set-up-copilot-cli/add-lsp-servers)”。

### `providers.json`

将自带密钥（BYOK）提供程序和模型的注册表定义为一个包含 `models` 和 `providers` 键的 JSON 对象。 当此文件声明任何提供程序或模型时，它优先于旧 `COPILOT_PROVIDER_*` 环境变量。

默认情况下，此文件位于 `~/.copilot/providers.json`. 使用 `COPILOT_PROVIDERS_CONFIG` 环境变量替代其位置。

此文件中的模型与你的Copilot订阅提供的模型一起提供。 手动编辑文件后，重启 Copilot CLI 以加载更改。 有关设置的说明，请参阅“[将 LLM 模型添加到 GitHub Copilot CLI](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-llm-models)”。

> [!WARNING]
> 此文件中的 API 密钥、Bearer 令牌和标头值以纯文本形式存储。 不要在未删除凭据的情况下将该文件提交到存储库或共享它。 若要避免将 API 密钥写入该文件，请使用 `apiKeyCommand`。 值（如 `$MY_API_KEY`）是字面量字符串，而不是对环境变量的引用。

#### 提供程序配置结构

使用 JSON 对象，而不使用注释或尾随逗号。 该文件包含两个数组。 每个提供程序定义一个连接，每个模型按名称引用其中一个提供程序。 在下表中， `[]` 表示数组中的条目。 例如，`models[].capabilities.supports.vision` 是模型条目内的 `vision` 内的 `capabilities` 中的 `supports` 设置。

| 领域          | 类型   | 必需 | Default | 说明                                        |
| ----------- | ---- | -- | ------- | ----------------------------------------- |
| `providers` | 对象数组 | 否  | `[]`    | 提供程序连接。 请参阅 [提供程序设置](#provider-settings)。 |
| `models`    | 对象数组 | 否  | `[]`    | 通过这些连接可用的模型。 请参阅 [模型设置](#model-settings)。 |

缺少文件或文件为空，或者文件中没有提供程序或模型条目时，CLI 将回退为使用 `COPILOT_PROVIDER_*` 环境变量。 任一数组的`null`值都被视为空数组。 包含无效 JSON 或无效提供程序或模型条目的文件则会产生配置错误。

若要在启动 CLI 时使用配置的模型，请向 `--model` 选项传递 `PROVIDER-NAME/MODEL-ID`。
`PROVIDER-NAME` 是提供程序的 `name` 值，而 `MODEL-ID` 是模型的 `id` 值。 例如，运行 `copilot --model local/qwen3:8b`。 或者，在交互式会话期间，可以输入 `/model`，然后从选取器中选择模型。

此文件配置在 Copilot CLI 中使用的连接、模型功能和模型说明。 此文件中的 JSON 不是提供程序 API 请求正文。 将设置添加到此文件时，设置不会传递给提供程序。

#### 提供程序设置

在 `providers` 中的每个条目都接受以下字段。 只有 `name` 和 `baseUrl` ，总是必须的。 身份验证要求取决于提供程序。

| 领域                                   | 类型               | 必需    | Default         | 说明                                                                                                                                                                                                                                                     |
| ------------------------------------ | ---------------- | ----- | --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `providers[].name`                   | String           | 是的    | None            | 此连接的唯一名称，例如 `"local"` 或 `"my-anthropic"`。 不得包含 `/`。 模型使用其 `provider` 字段引用此名称。                                                                                                                                                                          |
| `providers[].type`                   | String           | 否     | `"openai"`      | 连接类型：`"openai"` OpenAI 兼容的 API、`"azure"` Azure OpenAI、`"anthropic"` Anthropic 的 Messages API，或 `"local_model"` 由`llama-server`提供服务的本地模型。                                                                                                               |
| `providers[].baseUrl`                | 包含 URL 或文件路径的字符串 | 是的    | None            | 提供程序的 API 基础 URL。 对于与 OpenAI 兼容的 API，请包括所需的 API 前缀，例如 `https://api.openai.com/v1` 或用于 Ollama 的 `http://127.0.0.1:11434/v1`。 若要直接访问 Anthropic，请使用 `https://api.anthropic.com`。 对于 Azure，请使用你的资源端点。 使用 `"type": "local_model"`，这也可以改为指向 `.gguf` 模型文件的路径。 |
| `providers[].wireApi`                | String           | 否     | `"completions"` | OpenAI 和 Azure 连接的 API 格式：用于聊天补全的`"completions"`，或用于 Responses API 的`"responses"`。 已忽略 Anthropic。                                                                                                                                                      |
| `providers[].transport`              | String           | 否     | `"http"`        | 接受 `"http"` 或 `"websockets"`。 WebSocket 需要 `"type": "openai"` 和 `"wireApi": "responses"`，并且提供程序必须支持该传输。                                                                                                                                                |
| `providers[].apiKey`                 | String           | 依赖提供商 | 未设置             | 提供程序的 API 密钥。 对于未经身份验证的本地服务器，可省略此项。                                                                                                                                                                                                                    |
| `providers[].apiKeyCommand`          | String           | 否     | 未设置             | 输出提供程序 API 密钥的命令。 CLI 在向此提供程序发出每个请求之前都使用 shell 运行它，因此无需将此密钥存储在此文件中。 命令必须在 30 秒内退出状态为 0，并且其输出（删除了周围空格）用作 API 密钥。 CLI 不会向使用 `apiKeyCommand` 的提供程序请求其模型列表，因此请在 `models` 中声明其模型。                                                                           |
| `providers[].bearerToken`            | String           | 依赖提供商 | 未设置             | 不带 `Bearer ` 前缀的 Bearer 令牌。 当两者都设置时，优先于 `apiKey`。 这是静态令牌，而不是令牌刷新命令。                                                                                                                                                                                    |
| `providers[].headers`                | 对象               | 否     | 未设置             | 其他 HTTP 标头，标头名称为键，字符串作为值。                                                                                                                                                                                                                              |
| `providers[].headers.<header-name>`  | String           | 否     | 未设置             | 标头的值，例如 `"X-Project": "my-project"`。 使用 `apiKey` 或 `bearerToken` 用于标准提供程序身份验证。                                                                                                                                                                         |
| `providers[].azure`                  | 对象               | 否     | 未设置             | Azure特定的选项。 包含 `apiVersion` 下面所述的字段。                                                                                                                                                                                                                   |
| `providers[].azure.apiVersion`       | String           | 否     | 未设置             | 要请求的Azure API 版本。 当设置为终结点支持的非空版本字符串时，CLI 使用版本化部署 API。 省略时，CLI 使用无版本号的 `/openai/v1` API。                                                                                                                                                                |
| `providers[].localModel`             | 对象               | 否     | 未设置             | CLI 托管 `.gguf` 模型的服务器选项。 请参阅 [本地模型服务器设置](#local-model-server-settings)。                                                                                                                                                                                |
| `providers[].modelProvider`          | String           | 否     | 从连接推断           | 仅用于遥测的提供程序标签。 已识别的值是`"openai"`、`"anthropic"`、`"azure_openai"`、`"lm_studio"`、`"ollama"`、`"foundry_local"`和`"llama_cpp"`。 不更改连接协议或模型行为。                                                                                                                  |
| `providers[].hasBearerTokenProvider` | 布尔               | 否     | `false`         | 指示使用 SDK 的应用程序通过回调提供令牌。 手动配置 CLI 时省略此项。 在此文件中将其设置为 `true` 不会注册令牌提供程序。                                                                                                                                                                                  |

请勿在 `metadata` 或 `localModel.args` 中放入凭据或令牌刷新命令。

#### 本地模型服务器设置

这些设置仅在 `"local_model"` 为 `baseUrl` 且 `.gguf` 是指向 `providers[].type` 文件的路径时适用。 首次使用模型时，CLI 会启动`llama-server`。 可执行文件必须已安装并在`PATH`上可用。 使用绝对模型路径以避免依赖于启动 CLI 时所在的目录。

如果 `baseUrl` 为 HTTP 或 HTTPS URL，CLI 将连接到该现有服务器，并且不使用这些启动设置。 它们也未配置 Ollama 或其他与 OpenAI 兼容的服务器。

内部 `providers[].localModel` 的所有字段都是可选的。

| 领域                                  | 类型                                                | Default | 说明                                                                                 |
| ----------------------------------- | ------------------------------------------------- | ------- | ---------------------------------------------------------------------------------- |
| `providers[].localModel.ctxSize`    | 非负整数                                              |         |                                                                                    |
| `llama-server` 默认                   | 以令牌数表示的请求上下文大小，传递为 `--ctx-size`。 实际分配量可以小于所请求的数量。 |         |                                                                                    |
| `providers[].localModel.nGpuLayers` | 非负整数                                              |         |                                                                                    |
| `llama-server` 默认                   | 要卸载到 GPU 的模型层数，作为 `--n-gpu-layers` 传递的参数。         |         |                                                                                    |
| `providers[].localModel.parallel`   | 非负整数                                              | `1`     | 服务器槽位数量，作为`--parallel`传递。 多个槽位可以在请求之间分配可用上下文。                                      |
| `providers[].localModel.args`       | 字符串数组                                             | `[]`    | 其他 `llama-server` 参数。 每个参数都是一个单独的字符串，例如 `["--threads", "8"]`。 这些参数位于根据上述字段生成的参数之后。 |
| `providers[].localModel.persist`    | 布尔                                                | `false` | 请求托管服务器在 CLI 正常退出后继续运行，以便以后的 CLI 进程可以重复使用它。 否则，CLI 在退出时清理服务器。                      |
| `providers[].localModel.logs`       | 包含文件路径或 `"inherit"` 的字符串                          | 输出已丢弃   | 将服务器的标准输出和错误输出追加到指定的文件中。 使用绝对路径。                                                   |
| `"inherit"` 将输出发送到终端，并可能会干扰 CLI 显示。 |                                                   |         |                                                                                    |

CLI 管理服务器的模型路径、主机和端口。 你不能通过`args`传递`--model`、`-m`、`--host`或`--port`，包括`--port=8080`等形式。

#### 模型设置

在 `models` 中的每个条目都接受以下字段。 仅 `id` 必需且 `provider` 是必需的。

| 领域                                | 类型                                                                         | 必需 | Default                  | 说明                                                            |
| --------------------------------- | -------------------------------------------------------------------------- | -- | ------------------------ | ------------------------------------------------------------- |
| `models[].id`                     | String                                                                     | 是的 | None                     | CLI 中使用的模型标识符。 在提供程序中必须是唯一的。 也用作提供程序的模型名称，除非 `wireModel` 已设置。 |
| `models[].provider`               | String                                                                     | 是的 | None                     | 必须与 `name` 中某个条目的 `providers` 相匹配。                            |
| `models[].wireModel`              | String                                                                     | 否  |                          |                                                               |
| `id` 的值                           | 发送到提供程序的模型或部署名称。 当提供程序需要与要在 CLI 中选择的 ID 不同的名称时，请使用此选项。                     |    |                          |                                                               |
| `models[].modelId`                | String                                                                     | 否  |                          |                                                               |
| `id` 的值                           | 用于查找 CLI 特定于模型的行为和默认值的模型标识。 对于别名或部署名称，请将它设置为基础模型的识别 ID。 这不会更改发送到提供程序的模型名称。 |    |                          |                                                               |
| `models[].name`                   | String                                                                     | 否  | `PROVIDER-NAME/MODEL-ID` | 模型的显示名称。 不更改其选择 ID。                                           |
| `models[].maxPromptTokens`        | Integer                                                                    | 否  | 依赖于模型，否则 `128000`        | 输入令牌预算。 使用与模型和部署匹配的正整数。                                       |
| `models[].maxContextWindowTokens` | Integer                                                                    | 否  | 已知模型限制，否则不设置             | 上下文窗口的总限制，包括输入和输出令牌。 对于 CLI 不知道其限制的模型，设置此项。                   |
| `models[].maxOutputTokens`        | Integer                                                                    | 否  | 取决于模型和提供程序               | 输出令牌预算。 提供程序和模型的推理要求可以进一步限制输出。                                |
| `models[].capabilities`           | 对象                                                                         | 否  | 模型默认值                    | 介绍支持的功能和限制。 请参阅 [模型功能](#model-capabilities)。                  |
| `models[].systemMessage`          | 对象                                                                         | 否  | 标准 CLI 说明                | 添加、替换或自定义此模型的系统说明。 请参阅 [模型系统消息](#model-system-messages)。      |
| `models[].metadata`               | 对象                                                                         | 否  | 未设置                      | 其他描述性数据，包括发现模型时保存的信息。 请参阅 [模型元数据](#model-metadata)。           |

三个令牌限制字段接受从 `0` 到 `4294967295` 的整数。 使用适合你的部署的正值，而不是依赖`0`作为禁用限制的方式。 这些设置告知 CLI 要使用的限制，但不会增加模型的实际容量。

#### 模型功能

该 `models[].capabilities` 对象描述模型。 将某项功能设置为 `true` 不会将该功能添加到不支持它的模型中。

| 领域                               | 类型     | 说明                                                |
| -------------------------------- | ------ | ------------------------------------------------- |
| `models[].capabilities.family`   | String | 描述性模型系列标识符。 使用 `modelId`（而不是此字段）选择 CLI 的特定于模型的行为。 |
| `models[].capabilities.supports` | 对象     | 支持的功能。 请参阅 [支持的模型功能](#supported-model-features)。  |
| `models[].capabilities.limits`   | 对象     | 令牌和映像限制。 请参阅 [模型功能限制](#model-capability-limits)。  |

所有功能字段都是可选的。 对象与模型的默认值合并，数组替换相应的默认数组。

#### 支持的模型功能

以下字段应位于 `models[].capabilities.supports` 内部。

| 领域                                                 | 类型        | 说明                                                                                          |
| -------------------------------------------------- | --------- | ------------------------------------------------------------------------------------------- |
| `models[].capabilities.supports.vision`            | 布尔        | 模型是否接受图像。 当没有其他功能信息可用时，默认为 `false`。                                                         |
| `models[].capabilities.supports.toolCalls`         | 布尔        | 模型是否支持工具调用。 也接受`tool_calls`这一拼写形式，如果两种形式都存在，则优先使用该形式。 这描述了支持，而不是运行工具的权限。                    |
| `models[].capabilities.supports.streaming`         | 布尔        | 模型是否支持流式响应。 这是功能信息，不是打开或关闭响应流式处理的设置。                                                        |
| `models[].capabilities.supports.adaptive_thinking` | 字符串或布尔值   | 该模型支持Anthropic自适应思维。 首选下面所述的字符串值之一。 为了兼容，`true` 表示 `"optional"`，`false` 表示 `"unsupported"`。 |
| `models[].capabilities.supports.reasoning_effort`  | 字符串数组     | 模型支持的推理强度级别。 此项用于声明可用级别，而非指定请求要使用的级别。 CLI 还实施特定于模型的限制。                                      |
| `models[].capabilities.supports.thinking`          | 布尔        | 模型发现可以保存的描述性支持信息。 其本身不会配置思考或启用推理工作量控制。                                                      |
| `models[].capabilities.supports.reasoningEffort`   | 布尔值或字符串数组 | 兼容性字段。 布尔值无法启用“推理工作量”控制项，并且数组不会在 CLI 功能中被一致地使用。 使用`reasoning_effort`指定支持的级别列表。              |

这些 `adaptive_thinking` 值具有以下含义。

| Value             | Meaning                                  |
| ----------------- | ---------------------------------------- |
| `"unsupported"`   | 模型不支持自适应思维。 这并不排除其他形式的推理。                |
| `"optional"`      | 该模型支持自适应思考，但不要求必须使用。                     |
| `"required"`      | 启用思考时，模型要求使用自适应思考，而不是手动设置思考预算。 仍然可以禁用思考。 |
| `"adaptive_only"` | 模型需要自适应思维，不允许禁用思维。                       |

对于`reasoning_effort`，CLI 识别`"none"`、`"minimal"`、`"low"`、`"medium"`、`"high"`、`"xhigh"`和`"max"`。 仅列出模型支持的级别，例如 `["low", "medium", "high"]`。 省略列表或空列表会让 CLI 使用其特定于模型的默认值。 在可用时，使用 `--reasoning-effort` 或模型选取器选择级别。

#### 模型功能限制

以下字段应位于 `models[].capabilities.limits` 内部。 所有选项都是可选的。

| 领域                                                          | 类型      | 说明                                                                          |
| ----------------------------------------------------------- | ------- | --------------------------------------------------------------------------- |
| `models[].capabilities.limits.max_prompt_tokens`            | Integer | 输入令牌预算。 对应于 。                                                               |
| `models[].capabilities.limits.max_context_window_tokens`    | Integer | 上下文窗口总上限。 对应于 。                                                             |
| `models[].capabilities.limits.max_output_tokens`            | Integer | 输出令牌预算。 对应于 。                                                               |
| `models[].capabilities.limits.vision`                       | 对象      | 图像限制，包含以下字段。                                                                |
| `models[].capabilities.limits.vision.supported_media_types` | 字符串数组   | 接受的图像 MIME 类型，例如 `"image/jpeg"`， `"image/png"`和 `"image/webp"`。 这三种类型是默认类型。 |
| `models[].capabilities.limits.vision.max_prompt_images`     | Integer | 每个提示的最大图像数。 默认值为 `1`。                                                       |
| `models[].capabilities.limits.vision.max_prompt_image_size` | Integer | 每个图像的最大大小（以字节为单位）。 默认值为 `3145728` （3 MiB）。                                  |

手动设置令牌预算时，首选使用模型的`maxPromptTokens`、`maxContextWindowTokens`和`maxOutputTokens`字段。 发现机制可以在这两个位置保存限制。 保持重复值一致，因为不同的 CLI 操作读取两种表示形式。 对于 CLI 管理的本地服务器，测得的上下文限制可以优先于配置值。

对令牌计数和图像大小使用非负整数，为图像计数使用正整数。 令牌计数和图像计数必须在 `0` 到 `4294967295` 的范围内。 图像大小以字节为单位，而不是令牌进行度量。

#### 模型系统消息

`models[].systemMessage` 控制 CLI 为此模型生成标准提示时所使用的系统指令，也包括供通用子代理使用的系统指令。 它优先于这些路径上的会话范围的系统消息配置。 它不会替换所选自定义代理或专用子代理的说明。

仅当需要其他说明时首选 `"mode": "append"` 。 替换或删除内置说明可以更改 CLI 的工具使用和其他预期行为。 省略 `systemMessage` 以保留标准指令，而不是将其设置为 `null`。

| 领域                                                       | 类型     | 必需              | 说明                                                                          |
| -------------------------------------------------------- | ------ | --------------- | --------------------------------------------------------------------------- |
| `models[].systemMessage.mode`                            | String | 否               |                                                                             |
| `"append"` （默认值）， `"replace"`或 `"customize"`。 请参阅下面的模式表。 |        |                 |                                                                             |
| `models[].systemMessage.content`                         | String | 处于 `replace` 模式 | 要追加或用作替换说明的文本。 在`customize`模式下，此项会在该部分完成更改后追加。                              |
| `models[].systemMessage.sections`                        | 对象     | 否               | 节更改，仅在 `customize` 模式下可用。 请参阅 [系统消息部分](#system-message-sections)。           |
| `models[].systemMessage.contentBlocks`                   | 对象数组   | 否               | 替换指令拆分为块，仅在 `replace` 模式下可用。 请参阅 [系统消息内容块](#system-message-content-blocks)。 |

仅接受某一模式下列出的字段。 例如，添加 `sections` 而不设置 `"mode": "customize"` 会导致配置错误。

| Mode                                                              | 接受的字段                                         | Effect |
| ----------------------------------------------------------------- | --------------------------------------------- | ------ |
| `"append"`                                                        |                                               |        |
| `mode`、`content`                                                  | 保留标准提示并追加 `content`。 省略`mode`会选择此模式。          |        |
| `"replace"`                                                       |                                               |        |
| `mode`、`content`、`contentBlocks`                                  | 替换标准指令。                                       |        |
| `content` 必须以字符串的形式存在，即使提供 `contentBlocks`。 CLI 仍可以添加适用的环境和代理上下文。 |                                               |        |
| `"customize"`                                                     |                                               |        |
| `mode`、`sections`、`content`                                       | 更改标准提示中已命名的节，并可选择追加 `content`。 不更改的分区会保留其默认值。 |        |

在替换内容中， `{{copilot:memories}}` 插入 CLI 的内存指令和上下文（如果可用）。

#### 系统消息部分

在 `customize` 模式下，`models[].systemMessage.sections` 将节名称映射到对象。 每个对象指定一个`action`，并在需要时指定一个`content`。 例如， `models[].systemMessage.sections.tone` 更改音调部分。

| 领域                                                           | 类型     | 必需       | 说明                                                                          |
| ------------------------------------------------------------ | ------ | -------- | --------------------------------------------------------------------------- |
| `models[].systemMessage.sections.<section-name>`             | 对象     | 否        | 对下面列出的部分或组之一的更改。                                                            |
| `models[].systemMessage.sections.<section-name>.action`      | String | 是，对于每个条目 |                                                                             |
| `"replace"`、`"remove"`、`"append"`、`"prepend"`或 `"preserve"`。 |        |          |                                                                             |
| `models[].systemMessage.sections.<section-name>.content`     | String | 否        | 由 `replace`、`append` 或 `prepend` 使用的文本 省略的内容被视为空。 对于`remove`或`preserve`不需要。 |

可用操作包括:

| Action       | Effect                                           |
| ------------ | ------------------------------------------------ |
| `"replace"`  | 将分区或组替换为 `content`。                              |
| `"remove"`   | 删除分区或组。 组删除会保留在`sections`中有各自条目的分区。              |
| `"append"`   | 在节或组后面添加 `content` 。 在 `content` 中包含任何必需的空格或换行符。 |
| `"prepend"`  | 在节或组之前添加 `content` 。 在 `content` 中包含任何必需的空格或换行符。 |
| `"preserve"` | 保持该部分不变，并防止其通过组被移除。 不保护它免受组替换。                   |

在 `providers.json` 中，不支持执行 `transform` 操作，因为它需要应用程序回调，而不是保存的 JSON 配置。

在 `sections` 中使用以下部分或组名称作为键。

| Name                   | 种类    | 涵盖的内容                                                   |
| ---------------------- | ----- | ------------------------------------------------------- |
| `preamble`             | 部分    | 助手的介绍性身份说明。                                             |
| `tone`                 | 部分    | 音调和响应样式。                                                |
| `tool_efficiency`      | 部分    | 有关高效工具使用的指导。                                            |
| `environment_context`  | 部分    | 有关工作环境的信息。                                              |
| `code_change_rules`    | 部分    | 进行代码更改的指南                                               |
| `guidelines`           | 部分    | 其他代理行为准则。                                               |
| `safety`               | 部分    | 安全指南和环境限制。                                              |
| `custom_instructions`  | 部分    | 已加载自定义说明。                                               |
| `runtime_instructions` | 部分    | 为该会话整理的附加说明。                                            |
| `last_instructions`    | 部分    | 放在提示末尾的说明。                                              |
| `identity`             | Group | 身份、交互、语气、委派、工具效率、版本、模型和任务说明。 不包括 `environment_context`。 |
| `tool_instructions`    | Group | 工具简介和工具使用说明。                                            |

在组更改之前，将应用单个节更改。 组替换将替换其所有成员部分，包括已单独自定义的分区。

#### 系统消息内容块

在 `replace` 模式下， `models[].systemMessage.contentBlocks` 提供替换指令，而不是纯 `content` 字符串。 保留 `content`，因为配置格式要求保留它。 所有块都必须有一个 `content` 字符串。

| 领域                                                       | 类型     | 必需 | Default | 说明                                      |
| -------------------------------------------------------- | ------ | -- | ------- | --------------------------------------- |
| `models[].systemMessage.contentBlocks[].content`         | String | 是的 | None    | 此块的文本按数组顺序排列。                           |
| `models[].systemMessage.contentBlocks[].isStatic`        | 布尔     | 否  | 未标记为静态  | 标记可以独立于变化的提示内容进行缓存的内容。                  |
| `models[].systemMessage.contentBlocks[].cacheBreakpoint` | 布尔     | 否  | 无显式断点   | 在此块之后为支持显式提示缓存的提供程序请求一个缓存边界。 不保证提供程序缓存。 |

#### 模型元数据

`models[].metadata` 是一个对象，其值可以是任何有效的 JSON 值。 它是描述性数据，而不是提供 API 请求参数或凭据的方法。 无需手动添加元数据。

模型发现可以保存以下字符串字段。 保持现有发现值不变。

| 领域                                     | 类型     | 说明                                             |
| -------------------------------------- | ------ | ---------------------------------------------- |
| `models[].metadata.adapterId`          | String | 标识发现集成，例如`"ollama"`。                           |
| `models[].metadata.providerKind`       | String | 发现的提供程序的类型，例如 `"ollama"`。                      |
| `models[].metadata.providerInstanceId` | String | 标识提供程序实例，例如 `"ollama:http://127.0.0.1:11434"`。 |
| `models[].metadata.providerDigest`     | String | 提供程序提供的模型摘要（如果可用）。                             |

#### 提供程序配置示例

此示例连接到现有的 Ollama 服务器，并演示如何嵌套模型功能和系统指令。 假定已安装 `qwen3:8b`。 令牌限制是示例预算，并不表示模型的最大容量。 调整它们以匹配服务器上配置的上下文。

```json copy
{
  "providers": [
    {
      "name": "local",
      "type": "openai",
      "baseUrl": "http://127.0.0.1:11434/v1",
      "modelProvider": "ollama"
    }
  ],
  "models": [
    {
      "id": "qwen3:8b",
      "provider": "local",
      "name": "Qwen 3 8B",
      "maxPromptTokens": 6144,
      "maxContextWindowTokens": 8192,
      "maxOutputTokens": 2048,
      "capabilities": {
        "supports": {
          "vision": false,
          "toolCalls": true
        }
      },
      "systemMessage": {
        "mode": "customize",
        "sections": {
          "tone": {
            "action": "append",
            "content": "\nUse concise explanations."
          }
        }
      }
    }
  ]
}
```

重新启动 CLI 后，使用 `copilot --model local/qwen3:8b` 或 `/model` 选择器选择此模型。 将更多对象添加到任一数组，以配置其他提供程序和模型。

### `agents/`

将个人自定义代理定义存储在此处作为 `.agent.md` 文件。 放置在此目录中的代理在所有会话中都可用。 如果个人代理和项目级代理具有相同的 ID（例如，如果两个顶级文件都命名 `reviewer.agent.md`），则个人代理优先。 可选的 `name` frontmatter 字段不控制重复数据删除，因此具有相同 `name` 但不同的 ID 的代理会同时加载重复数据。

有关详细信息，请参阅“[为 GitHub Copilot CLI 创建和使用自定义智能体](/zh/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli)”。

### `skills/`

在此处存储个人自定义技能定义。 每个技能都位于一个包含 `SKILL.md` 文件的子目录中，例如 `~/.copilot/skills/my-skill/SKILL.md`。 所有会话中均可使用个人技能。 项目级别的技能优先于个人技能（如果两者同名）。

有关详细信息，请参阅“[为 GitHub Copilot CLI 添加代理技能](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-skills)”。

### `hooks/`

在此处存储用户级挂钩脚本。 这些挂钩适用于所有会话。 还可以使用 `~/.copilot/settings.json` 键在用户配置文件 (`hooks`) 中以内联方式定义挂钩。 存储库级挂钩（in `.github/hooks/`）与用户级挂钩一起加载。

有关详细信息，请参阅“[与 GitHub Copilot CLI 一起使用挂钩](/zh/copilot/how-tos/copilot-cli/customize-copilot/use-hooks)”。

### `extensions/`

在此处存储用户级扩展文件。 此目录中的扩展可在会话之间使用。

该 `extensions.enabled` 设置控制扩展是启用还是禁用。 启用扩展会加载这些扩展，并允许代理管理它们，具体取决于激活、信任和权限要求。 以前的 **“仅加载** ”设置迁移到禁用状态，CLI 会显示一次性通知。

可以手动在此目录中创建文件，或搭建扩展基架，然后编辑生成的文件。

## 自动管理文件

以下项由 CLI 管理。 通常不应手动编辑它们。

### `config.json`

存储 CLI 自动管理的内部应用程序状态，包括身份验证数据、已安装的插件元数据和其他运行时信息。 通常不需要编辑此文件。

> [!NOTE]
> 早期版本的Copilot CLI将用户设置和应用程序状态存储在`config.json`中。 用户可编辑的设置现在位于 `settings.json`。 留在 `config.json` 中的设置将被忽略。 此文件仅保留内部状态，例如已安装的插件和受信任的文件夹。

### `permissions-config.json`

存储已保存的工具和目录权限决策，按项目位置进行组织。 批准工具或授予对当前位置目录的访问权限时，CLI 会在此处记录决策，这样就不会在同一存储库或目录中再次提示你。

> [!NOTE]
> 如果要重置项目的权限，可以从此文件中删除相关条目。 但是，在会话运行时编辑文件可能会导致意外行为。 CLI 会自动删除磁盘上不再存在其位置路径的条目。

#### 文件位置

Copilot CLI 从配置目录中定位该文件。

| 优先级 | Source                   | 使用的文件                                   |
| --- | ------------------------ | --------------------------------------- |
| 1   | `--config-dir=DIRECTORY` | `DIRECTORY/permissions-config.json`     |
| 2   | `COPILOT_HOME`           | `$COPILOT_HOME/permissions-config.json` |
| 3   | Default                  | `~/.copilot/permissions-config.json`    |

CLI 仅按此顺序使用第一个适用的配置目录。 它也不会从优先级较低的位置加载 `permissions-config.json` 。

此选项 `--config-dir` 是旧选项。 需要更改配置目录时首选 `COPILOT_HOME` 。

在Windows上，默认文件通常是：

```text
C:\Users\YOUR-USER\.copilot\permissions-config.json
```

较旧的构建版本使用了一个名为 `permissions-config` 的无扩展名文件。 如果 `permissions-config.json` 不存在，但无扩展文件仍然存在，CLI 仍遵循旧文件。 新编辑时请使用 `permissions-config.json`。

当未设置 `~/.copilot` 时，程序会在启动时将先前基于 XDG 的配置位置迁移到 `COPILOT_HOME`。

#### 位置键

顶层 `locations` 对象以绝对路径为键。

* 对于 Git 存储库，请使用用于界定权限范围的 Git 根目录。
* 链接的工作树解析为主存储库根，因此它们与主工作树共享权限。
* 子模块使用自己的工作目录。
* 对于不在 Git 存储库中的目录，请使用规范化当前工作目录。

密钥必须与运行的位置 Copilot CLI 匹配。 如果密钥不匹配，则保存的审批将不适用。

当会话启动和活动工作目录更改时，CLI 会加载匹配位置的批准。

#### Schema

该文件必须包含 JSON 对象。

| 领域                                                                                                                         | 类型          | 必需                                 | Default | 允许的值              | 说明                                   |
| -------------------------------------------------------------------------------------------------------------------------- | ----------- | ---------------------------------- | ------- | ----------------- | ------------------------------------ |
| `locations`                                                                                                                | 对象          | 否                                  | `{}`    | 绝对路径键             | 保存批准的位置键映射。                          |
| `locations.<key>`                                                                                                          | 对象          | 否                                  | `{}`    | 任意绝对位置键           | 针对一个存储库或目录的已保存批准。                    |
| `locations.<key>.tool_approvals`                                                                                           | Array       | 否                                  | `[]`    | 审批对象              | 已批准用于此位置的工具。                         |
| `locations.<key>.allowed_directories`                                                                                      | 字符串数组       | 否                                  | `[]`    | 绝对目录路径            | 路径门可以访问此位置的额外目录。 CLI 应用配置时，必须存在每个目录。 |
| `locations.<key>.tool_approvals[].kind`                                                                                    | String      | 是的                                 | None    |                   |                                      |
| `commands`、`read`、`write`、`mcp`、`mcp-sampling`、`memory`、`custom-tool`、`extension-management`、`extension-permission-access` | 选择审批类型。     |                                    |         |                   |                                      |
| `commandIdentifiers`                                                                                                       | 字符串数组       | 是，对于 `commands`                    | None    | 命令标识符             | 待批准的 Shell 命令标识符。                    |
| `serverName`                                                                                                               | String      | 是，对于 `mcp` 和 `mcp-sampling`        | None    | MCP 服务器名称         | 待批准的 MCP 服务器。                        |
| `toolName`                                                                                                                 | 字符串或 `null` | 是，对于 `mcp`                         | None    | MCP 工具名称，或 `null` | 要批准的 MCP 工具。 使用 `null` 批准服务器上的所有工具。  |
| `toolName`                                                                                                                 | String      | 是，对于 `custom-tool`                 | None    | 自定义工具名称           | 按确切名称批准的自定义工具。                       |
| `operation`                                                                                                                | String      | 否，对于 `extension-management`        | 省略      | 扩展操作名称            | 待批准的扩展管理操作。 省略此字段以批准所有扩展管理操作。        |
| `extensionName`                                                                                                            | String      | 是，对于 `extension-permission-access` | None    | 扩展名称              | 已批准访问权限门控功能的扩展。                      |

`permissions-config.json` 不支持拒绝规则、“ask”规则、默认模式、URL 规则、工具筛选或存储库本地共享策略。 对于这些行为，请使用命令行选项，例如`--deny-tool`、`--available-tools`、`--excluded-tools`和`--allow-url``--deny-url`。 保存的 URL 规则存储在其中 `settings.json`，而不是存储在其中 `permissions-config.json`。

未知字段不是架构的一部分。 CLI 可能会忽略它们，以后的写入可能会删除它们。

#### 审批类型

每个项 `tool_approvals` 必须是下列对象之一。

| `kind`                        | 必填字段                 | 可选字段                                              | Meaning                                 |
| ----------------------------- | -------------------- | ------------------------------------------------- | --------------------------------------- |
| `commands`                    | `commandIdentifiers` | None                                              | 批准匹配的 shell 命令标识符。                      |
| `read`                        | None                 | None                                              | 批准读取工具请求。 交互式 CLI 会话已自动批准读取，因此这通常是不必要的。 |
| `write`                       | None                 | None                                              | 批准创建和修改文件的工具请求。 路径提示仍可应用于允许的目录之外的路径。    |
| `mcp`                         |                      |                                                   |                                         |
| `serverName`、`toolName`       | None                 | 批准一个 MCP 工具，或者在 `toolName` 为 `null` 时批准服务器上的所有工具。 |                                         |
| `mcp-sampling`                | `serverName`         | None                                              | 批准针对单个服务器的 MCP 采样请求。                    |
| `memory`                      | None                 | None                                              | 批准内存写入和投票请求。                            |
| `custom-tool`                 | `toolName`           | None                                              | 按确切名称批准自定义工具。                           |
| `extension-management`        | None                 | `operation`                                       | 批准扩展管理。 如果 `operation` 省略，则所有扩展管理操作都匹配。 |
| `extension-permission-access` | `extensionName`      | None                                              | 批准扩展对权限门控功能的访问。                         |

对于 MCP 审批， `serverName` 必须与配置的 MCP 服务器名称完全匹配。 使用 MCP 配置中的原始服务器名称，而不是经过规范化处理的工具名称前缀。

#### Shell命令匹配

`permissions-config.json` 不支持正则表达式或常规 glob 模式。 字符串值按字面意义进行匹配，但在 shell 的 `:*` 值中，末尾的 `commandIdentifiers` 会匹配 `:*` 前的文本，既可以仅匹配该文本本身，也可以后跟一个空格及更多内容。 一个普通 `*` 没有特殊的含义，所以 `git*` 不匹配 `git status`。

| 图案                                  | Matches        | 不匹配                  |
| ----------------------------------- | -------------- | -------------------- |
| `git status`                        | `git status`   | `git status --short` |
| `git:*`                             |                |                      |
| `git`、`git status`、`git push`       | `gitea`        |                      |
| `gh pr:*`                           |                |                      |
| `gh pr`、`gh pr view`、`gh pr create` | `gh repo view` |                      |

#### 目录匹配

`allowed_directories` 条目允许 Copilot CLI 在没有单独的路径提示的情况下访问这些目录中的路径。 他们并不批准该工具本身的操作。 例如，在允许的目录中编辑文件仍需要 `write` 审批。

每个 `allowed_directories` 条目必须是绝对的、非空的可访问目录。 CLI 在比较路径之前解析符号链接，阻止 UNC 网络路径，除非它们是扩展长度的本地路径，在 Windows 上不区分大小写地比较路径，在其他平台上区分大小写。 如果无法应用条目，CLI 会记录警告并跳过该条目。

#### Examples

允许所有 Git 子命令并访问额外的本地目录：

```json copy
{
  "locations": {
    "C:\\src\\my-repo": {
      "tool_approvals": [
        {
          "kind": "commands",
          "commandIdentifiers": ["git:*"]
        }
      ],
      "allowed_directories": ["C:\\src\\shared-docs"]
    }
  }
}
```

允许在文件写入前仍询问所选命令：

```json copy
{
  "locations": {
    "/Users/YOUR-USER/src/my-repo": {
      "tool_approvals": [
        {
          "kind": "commands",
          "commandIdentifiers": [
            "git status",
            "git diff",
            "git log",
            "npm test",
            "npm run build"
          ]
        }
      ]
    }
  }
}
```

批准文件写入和存储库的一个 MCP 服务器：

```json copy
{
  "locations": {
    "/home/YOUR-USER/src/my-repo": {
      "tool_approvals": [
        {
          "kind": "write"
        },
        {
          "kind": "mcp",
          "serverName": "github-mcp-server",
          "toolName": null
        }
      ]
    }
  }
}
```

批准一个 MCP 工具、内存写入和扩展权限访问：

```json copy
{
  "locations": {
    "C:\\src\\my-repo": {
      "tool_approvals": [
        {
          "kind": "mcp",
          "serverName": "github-mcp-server",
          "toolName": "search_code"
        },
        {
          "kind": "memory"
        },
        {
          "kind": "extension-permission-access",
          "extensionName": "my-extension"
        }
      ]
    }
  }
}
```

### `session-state/`

包含按子目录中的会话 ID 组织的会话历史记录数据。 每个会话目录存储事件日志（`events.jsonl`）和工作区项目（计划、检查点、跟踪的文件）。 此数据启用会话恢复（`--resume` 或 `--continue`）。

从此目录中删除文件只会删除本地副本。 如果已将会话同步到 GitHub 账户，则同步的数据将单独存储，不受删除本地文件的影响。 您可以从 GitHub.com 删除或隐藏已同步的会话。 有关详细信息，请参阅“[关于 GitHub Copilot 会话数据](/zh/copilot/concepts/security-governance-and-network-settings/session-data#deleting-session-data)”。

### `command-history-state/`

包含用于反向搜索（<kbd>Ctrl</kbd>+<kbd>R</kbd>）和交互式界面中的历史记录导航的命令历史记录数据。 此目录是自动管理的，不应对其进行编辑。

### `session-store.db`

CLI 使用的 SQLite 数据库，用于存储跨会话数据，例如检查点索引和搜索。 此文件是自动管理的，不应对其进行编辑。

如果删除此文件，可以使用命令重新生成该文件 `/chronicle reindex` 。 重新编入索引还会将您的会话数据同步到您的账户。

### `logs/`

包含 CLI 会话的日志文件。 每个会话创建一个名为`process-{timestamp}-{pid}.log`的文件。 这些文件可用于调试问题。

CLI 还可能在 `logs/extensions/` 下创建扩展专用日志。

这与 `~/.copilot/extensions/`存储用户创作的扩展代码不同。

> [!TIP]
> 若要查找当前会话的日志文件，请在交互式会话中输入 `/session` 。 输出包括日志文件的完整路径，以及其他会话详细信息，例如会话 ID、持续时间和工作目录。

### `installed-plugins/`

包含已安装的插件的文件。 从市场安装的插件存储在 `installed-plugins/{marketplace-name}/{plugin-name}/`以下位置。 直接安装的插件存储在 `installed-plugins/_direct/`. 使用 `copilot plugin` 命令管理插件，而不是直接编辑此目录。

有关详细信息，请参阅“[GitHub Copilot CLI 插件参考](/zh/copilot/reference/copilot-cli-reference/cli-plugin-reference)”。

### `plugin-data/`

包含已安装插件的持久性数据，按市场和插件名称进行组织。 此数据由插件本身管理，不应手动编辑。

### `ide/`

包含 IDE 集成相关的锁定文件和状态（例如，当Copilot CLI与Visual Studio Code连接时）。 此目录会自动管理。

### `mcp-oauth-config/`

包含 MCP OAuth 令牌、注册信息以及在密钥链存储不可用时的 PKCE 备用文件。 此目录会自动管理。

### `mcp-secrets/`

包含备用文件存储以及在密钥链存储不可用时 MCP 密钥占位符的索引。 此目录会自动管理。

## 更改配置目录的位置

若要替代默认 `~/.copilot` 位置，请将 `COPILOT_HOME` 环境变量设置为要使用的目录的路径。

```bash copy
export COPILOT_HOME=/path/to/my/copilot-config
```

### 要注意的事项

* `COPILOT_HOME` 替换整个 `~/.copilot` 路径。 设置的值应该是要用于配置文件和子目录的目录的完整路径。
* 更改目录意味着不会在新位置找到现有的配置、会话历史记录、已安装的插件和已保存的权限。 如果您想要保留`~/.copilot`的内容，请将其复制或移动到新位置。
* **缓存目录**（用于市场缓存、自动更新包和其他临时数据）遵循平台约定，不受影响`COPILOT_HOME`。 它位于：

  * **macOS**：`~/Library/Caches/copilot`
  * **Linux**： `$XDG_CACHE_HOME/copilot` 或 `~/.cache/copilot`
  * **Windows**：`%LOCALAPPDATA%/copilot`

  若要单独替代缓存目录，请设置 `COPILOT_CACHE_HOME`。

## 可以安全地删除的内容

| 物品                                        | 删除是否安全？ | Effect                                                      |
| ----------------------------------------- | ------- | ----------------------------------------------------------- |
| `agents/`、`skills/`、`hooks/`              | 不推荐     | 你将丢失个人自定义项。 首先备份。                                           |
| `config.json`                             | 谨慎      | 重置应用程序状态，包括身份验证。 需要重新进行身份验证，CLI 将在下次启动时重新检测内部状态。            |
| `copilot-instructions.md`、`instructions/` | 不推荐     | 你将丢失个人自定义说明。 首先备份。                                          |
| `extensions/`                             | 不推荐     | 您将丢失个人扩展。 首先备份。                                             |
| `installed-plugins/`                      | 不推荐     | 请改用 `copilot plugin uninstall` ，确保插件元数据 `config.json` 保持准确。 |
| `logs/`                                   | 是的      | 日志文件在每次会话中会被重新创建。 删除它们不会影响功能。                               |
| `lsp-config.json`                         | 不推荐     | 你将失去用户级 LSP 服务器定义。 首先备份。                                    |
| `mcp-config.json`                         | 不推荐     | 你将失去用户级 MCP 服务器定义。 首先备份。                                    |
| `mcp-oauth-config/`                       | 谨慎      | 清除本地 MCP OAuth 回退状态。 可能需要重新对 MCP 服务器进行身份验证。                 |
| `mcp-secrets/`                            | 谨慎      | 清除本地 MCP 机密的后备状态和映射。 机密支持的 MCP 服务器可能需要重新配置。                 |
| `permissions-config.json`                 | 谨慎      | 重置所有已保存的权限。 CLI 将再次提示你进行工具和目录审批。                            |
| `plugin-data/`                            | 是的      | 插件持久数据会根据需要重新创建。                                            |
| `providers.json`                          | 不推荐     | 你将丢失 BYOK 提供程序和模型配置。 首先备份。                                  |
| `session-state/`                          | 谨慎      | 删除会话将清除历史记录。 你将无法再恢复过去的会话。                                  |
| `command-history-state/`                  | 谨慎      | 删除会清除命令历史记录。 你将无法再使用 <kbd>Ctrl</kbd>+<kbd>R</kbd> 搜索以前的命令。  |
| `session-store.db`                        | 谨慎      | 删除操作会移除跨会话数据。 该文件会自动重新创建。                                   |
| `settings.json`                           | 谨慎      | 将所有用户首选项重置为默认值。 需要重新配置设置。                                   |

## 配置文件设置

设置按此顺序应用（稍后将替代前面）：

<!-- markdownlint-disable MD029 -->

1. 内置默认值
2. 移动设备管理（MDM）托管设置
3. 用户设置 （`~/.copilot/settings.json`）
4. 存储库设置 （`.github/copilot/settings.json`）
5. 本地设置 （`.github/copilot/settings.local.json`）
6. 环境变量
7. 命令行标志

<!-- markdownlint-enable MD029 -->

MDM 托管设置会在启动时加载，并作为策略基线与用户设置合并。 对于大多数密钥，用户设置可以替代该基线。 对于 `permissions.disableBypassPermissionsMode`，MDM 值 `"disable"` 始终获胜。 受管理的 `sandbox` 设置是另一个例外。 每个托管的 `sandbox` 值都不可覆盖，而是设置一个无法放宽的下限。 如果自己的设置更宽松，则托管值将获胜。 该 `sandbox.failIfUnavailable` 设置只能由管理员设置。 有关详细信息，请参阅 [MDM 托管设置](#mdm-managed-settings)。

用户、存储库或本地设置也不能放宽托管 `strictPluginOnlyCustomization` 限制。

| Scope | Location                              | Purpose                                    |
| ----- | ------------------------------------- | ------------------------------------------ |
| 用户    | `~/.copilot/settings.json`            | 所有存储库的全局默认值。 使用 `COPILOT_HOME` 环境变量指定备用路径。 |
| 资料库   | `.github/copilot/settings.json`       | 共享存储库配置（提交到存储库）。                           |
| Local | `.github/copilot/settings.local.json` | 个人覆盖（将此添加到 `.gitignore`）。                  |

CLI 还会读取 `.claude/settings.json` 和 `.claude/settings.local.json`，以获取存储库设置中供各工具共享的那部分子集（例如 `companyAnnouncements`、`disableAllHooks`、`enabledPlugins`、`extraKnownMarketplaces` 和 `hooks`）。

存储库默认值是可选的：在存储库本地设置中将 `false` 条目设为 `enabledPlugins`，以覆盖存储库默认值。 托管的必需或阻止的插件条目始终优先。 请参阅“[查找并安装插件适用于GitHub Copilot CLI](/zh/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing#turn-off-a-repository-default)”。

### 用户设置 （`~/.copilot/settings.json`）

这些设置适用于所有会话和存储库。 可以使用 `/settings` 斜杠命令运行交互式对话，或使用特定的斜杠命令来更新单个值，或直接编辑此文件。

只有具有公开说明的设置才能通过 `/settings KEY VALUE` 更改。 数组和记录设置以及某些安全敏感的密钥（如 `statusLine.command`）必须通过对话框或直接在 `settings.json`对话框中进行编辑。

| 密钥                                                                                                                                                                                                | 类型                                        | Default                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 说明                                                                                                                                                                                                                                                                                                                                    |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `allowedUrls`                                                                                                                                                                                     | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 无需提示即允许的 URL 或域。 支持确切的 URL、域模式和通配符子域（例如）。 `"*.github.com"`                                                                                                                                                                                                                                                                            |
| `askUser`                                                                                                                                                                                         | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 允许代理提出澄清问题。 设置为 `false` 可实现完全自主运作。 还可以使用 `--no-ask-user`.                                                                                                                                                                                                                                                                             |
| `autoTier`                                                                                                                                                                                        |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `"efficiency"`                                                                                                                                                                                    |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| \| `"balance"` \| `"intelligence"`                                                                                                                                                                | 取消设置                                      | 当所选模型为 `auto` 时，新对话的默认自动路由层级。 请参阅`/model`斜杠命令。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                       |
| `"fast"` 不再可选；如果已设置，则会回退到 `"balance"`，并发出警告。                                                                                                                                                      |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `autoUpdate`                                                                                                                                                                                      | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 在每个会话开始时自动下载 CLI 更新和更新第一方插件。                                                                                                                                                                                                                                                                                                          |
| `autoUpdatesChannel`                                                                                                                                                                              |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `"stable"`                                                                                                                                                                                        |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| \| `"prerelease"`                                                                                                                                                                                 | `"stable"`                                | 更新通道。 将`"prerelease"`设置为接收预发布更新。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |                                                                                                                                                                                                                                                                                                                                       |
| `/update stable` 或 `/update prerelease` 保存所选通道以供将来更新。                                                                                                                                             |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `banner`                                                                                                                                                                                          |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `"always"`                                                                                                                                                                                        |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| \| `"once"` \| `"never"`                                                                                                                                                                          | `"once"`                                  | 动画横幅显示频率。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |                                                                                                                                                                                                                                                                                                                                       |
| `bashEnv`                                                                                                                                                                                         | `boolean`                                 | `false`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 启用 `BASH_ENV` 对 bash shell 的支持。 可以用 `--bash-env` 或 `--no-bash-env` 设置。                                                                                                                                                                                                                                                                |
| `beep`                                                                                                                                                                                            | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 需要注意时播放一声哔哔音。                                                                                                                                                                                                                                                                                                                         |
| `beepOnSchedule`                                                                                                                                                                                  | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 在预定的 `/every` 或 `/after` 运行完成后发出蜂鸣提示音。                                                                                                                                                                                                                                                                                                |
| `colorMode`                                                                                                                                                                                       |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `"default"`                                                                                                                                                                                       |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| \| `"github"` \|`"dim"` \| `"high-contrast"`\| `"colorblind"`                                                                                                                                     | `"github"`                                |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `theme` 的已弃用别名。 首选 `theme`。                                                                                                                                                                       | <!-- markdownlint-disable-line GHD046 --> |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `commandHistoryMaxSize`                                                                                                                                                                           | `number`                                  | `50`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 为输入历史记录和反向搜索保留的最新命令的最大数目。 必须是介于 `1` 和 `1000` 之间的整数。                                                                                                                                                                                                                                                                                   |
| `compactPaste`                                                                                                                                                                                    | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 将大块粘贴内容（超过 10 行）折叠成紧凑的标记。 在 shell 模式或前导斜杠命令之后，粘贴将全部插入。                                                                                                                                                                                                                                                                                |
| `companyAnnouncements`                                                                                                                                                                            | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 启动时随机显示的自定义消息。 每次启动 CLI 时，都会随机选择一条消息。 适用于团队公告或提醒。                                                                                                                                                                                                                                                                                     |
| `connectors`                                                                                                                                                                                      | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 在可用时启用 Copilot 连接器。 设置为 `false`，禁用。                                                                                                                                                                                                                                                                                                   |
| `continueOnAutoMode`                                                                                                                                                                              | `boolean`                                 | `false`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 当达到每个模型、每周或集成的速率限制时，自动切换到自动模式并重试。 同样适用于没有特定代码的 Copilot 速率限制错误。 不适用于全局速率限制或 BYOK 提供程序。                                                                                                                                                                                                                                                 |
| `copyOnSelect`                                                                                                                                                                                    | `boolean`                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `true` （macOS）、 `false` （其他）                                                                                                                                                                      | 自动将鼠标选择的文本复制到系统剪贴板。                       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `customAgents.defaultLocalOnly`                                                                                                                                                                   | `boolean`                                 | `false`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 仅使用本地自定义代理（无远程组织或企业代理）。                                                                                                                                                                                                                                                                                                               |
| `defaultMode`                                                                                                                                                                                     |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `"interactive"`                                                                                                                                                                                   |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| \| `"plan"` \| `"autopilot"`                                                                                                                                                                      | `"interactive"`                           | 新交互式会话开始时使用的代理模式。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                                                       |
| `--mode`、`--autopilot`和`--plan`选项优先。 恢复的会话保持其自己的模式，并且该设置对`-p``--server`/、`--prompt`和`--acp`运行无效。                                                                                                  |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `defaultPermissionMode`                                                                                                                                                                           |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `"manual"`                                                                                                                                                                                        |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| \| `"assisted"` \| `"allow-all"`                                                                                                                                                                  | 多种多样                                      | 新交互式会话的首选权限模式。 受管理的 `permissions.defaultMode` 设置优先于此首选项。 如果两个默认值均未设置，会话可以在手动或辅助模式下启动。 设置为 `"manual"` 以提示处理尚未允许的请求，设置为 `"assisted"` 以对符合条件的请求使用模型评审，或设置为 `"allow-all"` 以授予等效于 `--allow-all` 的广泛权限。 拒绝规则和企业限制仍适用。 请参阅“[允许安全命令在未经手动批准的情况下运行](/zh/copilot/concepts/customizations/allowing-safe-commands)”。 恢复的会话保持其自己的模式。 该设置不适用于非交互式运行，且`--allow-all`或`--yolo`优先。 辅助启动的默认设置不适用于远程会话。 如果已配置的模式不可用或被企业策略阻止，CLI 将从手动批准开始，并告知你原因。 将 `"assisted"` 或 `"allow-all"` 与 `defaultMode: "autopilot"` 配合使用，以便在可应用已配置的权限模式时跳过 autopilot 权限确认。 |                                                                                                                                                                                                                                                                                                                                       |
| `deniedUrls`                                                                                                                                                                                      | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 始终被拒绝的 URL 或域。 拒绝规则优先于允许规则。                                                                                                                                                                                                                                                                                                           |
| `disableAllHooks`                                                                                                                                                                                 | `boolean`                                 | `false`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 禁用所有钩子（包括存储库级别和用户级别）。                                                                                                                                                                                                                                                                                                                 |
| `disabledMcpServers`                                                                                                                                                                              | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 要禁用的 MCP 服务器名称。 列出的服务器已配置，但未启动。                                                                                                                                                                                                                                                                                                       |
| `disabledSkills`                                                                                                                                                                                  | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 要禁用的技能名称。 列出的技能已被发现，但未能加载。                                                                                                                                                                                                                                                                                                            |
| `dynamicRetrieval`                                                                                                                                                                                | `{ skills?: boolean }`                    | 取消设置                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 按类别控制基于嵌入的动态指令检索。 将 `skills` 设置为 `false` 以禁用技能的检索。                                                                                                                                                                                                                                                                                    |
| `editorMode`                                                                                                                                                                                      |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `"normal"`                                                                                                                                                                                        |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| \| `"vim"`                                                                                                                                                                                        | `"normal"`                                | 输入作曲家编辑模式。 通过切换 `/vim` 斜杠命令进行设置。 请参阅“[GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#slash-commands-in-the-interactive-interface)”。                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `effortLevel`                                                                                                                                                                                     | `string`                                  | 依赖模型（通常 `"medium"`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 扩展思维的推理工作量。 有效值为 `"none"`、`"minimal"`、`"low"`、`"medium"`、`"high"`、`"xhigh"` 和 `"max"`。 可用级别取决于模型。 未设置时，将应用模型自己的默认值。 更高的级别使用更多的计算。                                                                                                                                                                                                     |
| `enabledMcpServers`                                                                                                                                                                               | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 启用默认禁用的内置 MCP 服务器。                                                                                                                                                                                                                                                                                                                    |
| `enabledPlugins`                                                                                                                                                                                  | `Record<string, boolean>`                 | `{}`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 声明性插件自动安装。 密钥是插件规格; `true` 值为 （enabled） 或 `false` （disabled）。                                                                                                                                                                                                                                                                         |
| `experimental`                                                                                                                                                                                    | `boolean`                                 | `false`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 启用实验性功能。 还可以使用 `--experimental` 命令行选项或 `/experimental` 斜杠命令启用。                                                                                                                                                                                                                                                                        |
| `extraKnownMarketplaces`                                                                                                                                                                          | `Record<string, {...}>`                   | `{}`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 其他插件市场。 每个键都是一个市场名称；其值指定了必需的 `source`（`"directory"`、`"git"` 或 `"github"`）。 在条目上设置 `autoUpdate: true`，可将该应用市场中已安装的插件设为在会话启动时自动更新，与第一方插件相同。 此选项仅适用于交互式和 `-p` 会话 — SDK 和服务器会话不会自动更新。 当在您的用户设置或受管（MDM/服务器）设置中设置此选项时，该选项将被生效。 若出现同名冲突，优先级顺序为：内置的第一方市场项、受管条目（该条目将替换整个同名用户条目，因此未包含 `"autoUpdate": true` 的受管条目会移除用户的选项）、最后是用户自己的条目。           |
| `footer`                                                                                                                                                                                          | `object`                                  | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 控制状态行中显示的项。 子键包括`showModelEffort`、`showDirectory`、`showBranch`、`showContextWindow`、`showQuota`、`showAgent`、`showAiUsed`、`showCodeChanges`、`showUsername`、`showSandbox`、`showYolo`和`showCustom`（均为`boolean`）。 由 `/statusline` 斜杠命令管理。                                                                                                  |
| `hooks`                                                                                                                                                                                           | `object`                                  | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 内联用户级挂钩定义，按事件名称进行键控。 使用与 `.github/hooks/*.json` 文件相同的架构。 请参阅“[与 GitHub Copilot CLI 一起使用挂钩](/zh/copilot/how-tos/copilot-cli/customize-copilot/use-hooks)”。                                                                                                                                                                             |
| `ide.autoConnect`                                                                                                                                                                                 | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 启动时自动连接到 IDE 工作区。 当 `false` 时，你仍然可以使用 `/ide` 命令手动连接。                                                                                                                                                                                                                                                                                  |
| `ide.openDiffOnEdit`                                                                                                                                                                              | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 在连接的 IDE 中打开文件编辑差异以供批准。 如果为 `false`，文件编辑审批仅显示于终端中。                                                                                                                                                                                                                                                                                    |
| `ignoredSkillsLocations`                                                                                                                                                                          | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 从发现中排除的技能目录（及其所有下级内容），无论原本会通过哪个位置发现它们。 支持相对于 `~` 的路径。 请参阅“[GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#skill-locations)”。                                                                                                                                                              |
| `includeCoAuthoredBy`                                                                                                                                                                             | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 将 `Co-authored-by` 尾部添加到代理进行的 git 提交。                                                                                                                                                                                                                                                                                                 |
| `inlineImages`                                                                                                                                                                                    | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 使用 Kitty 图形协议内联呈现图像。 需要受支持的终端（Ghostty、kitty、WezTerm，或已启用图形渲染器的 herdr 窗格，将自动检测）。 禁用后，图像附件将显示文本占位符。                                                                                                                                                                                                                                     |
| `keepAlive`                                                                                                                                                                                       |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `"on"`                                                                                                                                                                                            |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| \| `"off"` \| `"busy"`                                                                                                                                                                            | `"off"`                                   | 启动 CLI 时应用保持活动模式。               `"on"` 始终防止系统进入休眠状态，`"busy"` 仅在智能体运行时防止休眠，而 `"off"` 禁用保持活动状态。 也可以使用 `/keep-alive` 斜杠命令进行配置。                                                                                                                                                                                                                                                                                                                                                                                                    |                                                                                                                                                                                                                                                                                                                                       |
| `logLevel`                                                                                                                                                                                        |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `"none"`                                                                                                                                                                                          |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| \| `"error"` \|`"warning"` \| `"info"`\| `"debug"` \|`"all"` \| `"default"`                                                                                                                       | `"default"`                               | 日志记录详细程度。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |                                                                                                                                                                                                                                                                                                                                       |
| `mergeStrategy`                                                                                                                                                                                   |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `"rebase"`                                                                                                                                                                                        |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| \| `"merge"`                                                                                                                                                                                      | —                                         |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `/pr fix conflicts`、`/pr fix all`、`/pr auto` 和 `/pr agentmerge` 如何将基础分支引入您的拉取请求分支。  使用  进行变基并强制推送。                                                                                                |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `"merge"` 推送合并提交。 取消设置时，`/pr fix` 命令会每次询问，而 `/pr auto` 让代理自行选择。                                                                                                                                   |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `model`                                                                                                                                                                                           | `string`                                  | 变化                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 要使用的 AI 模型。 设置为 `"auto"` 允许 Copilot 自动选取最佳可用模型。 由 `/model` 斜杠命令管理。                                                                                                                                                                                                                                                                    |
| `mouse`                                                                                                                                                                                           | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 启用鼠标支持。 可以用 `--mouse` 或 `--no-mouse` 设置。                                                                                                                                                                                                                                                                                              |
| `permissions.disableBypassPermissionsMode`                                                                                                                                                        | `string`                                  | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 设置为`"disable"`以阻止所有“全部允许”选项（`--allow-all-tools`、`--allow-all-paths`、`--allow-all-urls`、`--allow-all`、`--yolo`）。 此设置不会阻止assisted permissions，它们受单独控制。 其他值被视为 `"disable"` 的别名，警告将写入日志。 请参阅“[GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#restricting-the-allow-all-options)”。             |
| `pinnedPrompts`                                                                                                                                                                                   | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 滚动时间线时，将当前区段的用户请求固定在顶部栏下方，以便始终清楚当前可见的输出对应的是哪个请求。 仅限 CLI 界面 — 对发送到模型的提示词无效。                                                                                                                                                                                                                                                            |
| `powershellFlags`                                                                                                                                                                                 | `string[]`                                | `["-NoProfile", "-NoLogo"]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 启动时传递给 PowerShell 的标志。 在Windows上，CLI 首选 PowerShell 7+ （`pwsh`），并在 `powershell.exe` 不可用时回退到 Windows PowerShell（`pwsh`）。 仅适用于Windows。                                                                                                                                                                                                   |
| `proxyKerberosServicePrincipal`                                                                                                                                                                   | `string`                                  | 取消设置                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 用于 Kerberos/Negotiate 代理身份验证的服务主体名称 (SPN)，会覆盖派生的 `HTTP/<proxy-host>`。                                                                                                                                                                                                                                                                 |
| `proxyUrl`                                                                                                                                                                                        | `string`                                  | 取消设置                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | HTTP（S） 请求的代理 URL（例如 `http://proxy.corp.example:3128`）。 必须使用 `http`、`https` 或 SOCKS 方案，包含主机，并使用 1 到 65535 之间的端口。 保存时会拒绝无效值。 可由 `HTTP_PROXY` 或 `HTTPS_PROXY` 环境变量覆盖（不区分大小写）。                                                                                                                                                           |
| `remoteSessions`                                                                                                                                                                                  | `boolean`                                 | `false`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 当远程控制可用时，默认为交互式会话启用远程控制。 使用 `/remote on` 或 `/remote off` 更改当前会话的远程控制。 这与 `remoteExport` 会话同步的设置不同。                                                                                                                                                                                                                                    |
| `renderHexColors`                                                                                                                                                                                 | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 将以内联代码形式编写的六位十六进制颜色代码（例如 `` `#FF0000` ``）显示为颜色色块。                                                                                                                                                                                                                                                                                     |
| `renderMarkdown`                                                                                                                                                                                  | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 在终端输出中呈现 Markdown。                                                                                                                                                                                                                                                                                                                    |
| `remoteExport`                                                                                                                                                                                    | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 会话同步可用时，将会话历史记录同步到帐户。 设置为 `false` 以默认选择退出。 通过 `remoteSessions: true` 启用远程控制还可以启用导出，而不考虑此设置。 同步历史记录本身不会启用远程控制。 使用 `--sync-session=on` 或 `--sync-session=off` 覆盖某次运行的历史记录同步设置。 当组织的云会话存储策略关闭或无法确定时，将拒绝同步。                                                                                                                               |
| `respectGitignore`                                                                                                                                                                                | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 从 `@` 文件提及选取器中排除 gitignored 文件。 当 `false`，选取器包含通常被 `.gitignore`排除的文件。                                                                                                                                                                                                                                                                 |
| `sandbox.allowBypass`                                                                                                                                                                             | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 允许沙盒中的命令为特定操作请求绕过限制（会显示权限提示），以便 `grep` 和 `glob` 之类的工具在原本会被沙盒阻止时仍能继续工作。 如果生效的策略允许绕过，该提示还允许你在当前会话的剩余时间内禁用沙盒机制。 将其设置为 `false` 以选择退出。                                                                                                                                                                                                     |
| `sandbox.enabled`                                                                                                                                                                                 | `boolean`                                 | `false`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 将 shell 命令、MCP/LSP 服务器和内置文件/Web 工具限制为具有有限文件系统和网络访问权限的沙盒环境。 可在 `/sandbox` 对话框中启用它，或使用 `/sandbox enable`。                                                                                                                                                                                                                               |
| `sandbox.auth.git`                                                                                                                                                                                | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 将 Git 凭据注入沙盒，以便其内部运行的命令可以使用 Git 进行身份验证。                                                                                                                                                                                                                                                                                               |
| `false`设置为选择退出。已从`sandbox.gitAuth`中重命名;旧密钥没有迁移，无论在何处显示，都将被忽略。                                                                                                                                     |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `sandbox.auth.gh`                                                                                                                                                                                 | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 将 GitHub CLI（`gh`）凭据注入沙盒中，以便在其中运行的命令能够与 GitHub CLI 进行身份验证。                                                                                                                                                                                                                                                                            |
| `false`设置为选择退出。已从`sandbox.ghAuth`中重命名;旧密钥没有迁移，无论在何处显示，都将被忽略。                                                                                                                                      |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `sandbox.credentials`                                                                                                                                                                             | `object`                                  | 取消设置                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 屏蔽沙盒进程中选定的环境变量。 包含一个以 `envVars` 变量名为键的对象，其中每个条目都有一个非空的 `injectHosts` 数组。 进程接收占位符，本地代理仅在 HTTPS 请求标头中向这些主机提供实际值。 存储变量名称和主机规则，而不是机密值。 需要启用沙盒。 从 `/sandbox` 对话框的“凭据”\*\*\*\* 选项卡下的“掩码环境变量”\*\*\*\* 进行配置。 请参阅“[配置本地沙盒设置](/zh/copilot/how-tos/cloud-and-local-sandboxes/configuring-local-sandbox-settings#masking-environment-variables)”。 |
| `sandbox.userPolicy.network.allowOutbound`                                                                                                                                                        | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 允许连接到公共和专用网络，但受主机规则的约束。 主机本地访问由 `allowLocalNetwork` 单独控制。 CIDR 授权不会覆盖这些控制措施。                                                                                                                                                                                                                                                          |
| `sandbox.userPolicy.network.allowLocalNetwork`                                                                                                                                                    | `boolean`                                 | `false`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 控制主机本地访问，例如与本地开发服务器的连接。 私有 IP 地址范围遵循出站和主机规则，而不是授予 localhost 访问权限。 对沙盒化命令的影响取决于操作系统。 在受支持的Windows主机上，启用此设置还允许连接到主机的 localhost。 旧版 Windows 即使启用此设置，也会使 localhost 仍处于被阻止状态。 Windows 代理和主机规则要求此值为 `true`。                                                                                                                                 |
| `sandbox.userPolicy.network.proxy`                                                                                                                                                                | `object`                                  | 取消设置                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 通过 HTTP（S） 代理路由沙盒网络流量。 字段： `url` （必需）、 `username` （可选）、 `password` （可选）。 URL 不得包含凭据。 在 `/sandbox` 对话框的“网络”\*\*\*\* 选项卡中配置凭据，该选项卡会掩码密码字段。 文字密码在可用时使用 OS 凭据存储，并回退到本地文件。               `settings.json` 保存机密引用。 密码可以是整个字段 `${VAR}` 或 `$VAR` 环境变量引用。 代理强制执行因平台而异，如下所述。                                                                     |
| `sandbox.userPolicy.network.allowedHosts`                                                                                                                                                         | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 允许沙盒命令访问的目标。 条目是精确的主机名、IP 地址、IPv4 或 IPv6 CIDR 块（例如 `10.0.0.0/8` 或 `*.example.com`），或者使用 `*` 表示子域，但不表示根域（`fd00::/8` 匹配每个主机）。 请勿包含 URL 或端口。 空列表不添加任何限制。 非空列表会阻止不匹配的目标，但当同时启用出站和本地网络访问时，`localhost`、`127.0.0.1` 和 `::1` 除外。 这些自动条目不会更改您保存的列表。 显式拒绝规则和设备管理的允许列表仍适用。 在`/sandbox`“**主机规则**”下的对话框的 **“网络**”选项卡中进行配置。                         |
| `sandbox.userPolicy.network.blockedHosts`                                                                                                                                                         | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 沙箱命令被禁止访问的目标。 接受主机名、IP 地址、IPv4 或 IPv6 CIDR 块以及通配符，如 `allowedHosts` 中所述。 拒绝规则优先，包括针对允许的主机名解析地址的 CIDR 拒绝。 拒绝某个域名也会拒绝其子域名。 在`/sandbox`“**主机规则**”下的对话框的 **“网络**”选项卡中进行配置。                                                                                                                                                                 |
| `sandbox.userPolicy.filesystem.readonlyPaths`                                                                                                                                                     | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 沙盒命令可以读取但不能修改的其他文件或目录路径。                                                                                                                                                                                                                                                                                                              |
| `sandbox.userPolicy.filesystem.readwritePaths`                                                                                                                                                    | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 沙盒命令可以读取和修改的其他文件或目录路径。                                                                                                                                                                                                                                                                                                                |
| `sandbox.userPolicy.filesystem.deniedPaths`                                                                                                                                                       | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 沙盒化命令无法访问的路径。 Windows 需要支持拒绝路径的版本。 如果主机无法强制实施它们，命令将失败，而不是以较弱的限制运行。 缺少的拒绝路径及其父级在启动前作为目录创建，并且不会自动删除，即使对于诸如 `.env` 之类的名称也是如此。 准备错误会停止启动。 只读 `/sandbox policy` 预览不会创建任何内容，并在 Linux 上忽略缺少的拒绝路径。                                                                                                                                            |
| `sandbox.userPolicy.seatbelt.keychainAccess`                                                                                                                                                      | `boolean`                                 | `false`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 仅限 macOS。 授予沙盒命令对系统密钥链的访问权限。 只能在中配置，不能通过或。                                                                                                                                                                                                                                                                                            |
| `screenReader`                                                                                                                                                                                    | `boolean`                                 | `false`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 启用屏幕阅读器优化。 更改需要重启。                                                                                                                                                                                                                                                                                                                    |
| `--screen-reader` 选项仅在一个会话中启用此模式，并提供将其保存到设置中的选项。                                                                                                                                                  |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `scrollbar`                                                                                                                                                                                       | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 在可滚动视图中显示滚动条。 将其设置为 `false` 以将其隐藏，并使用终端的全部宽度。                                                                                                                                                                                                                                                                                         |
| `shellShortcut`                                                                                                                                                                                   | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 允许在提示符处单独输入 `$`，然后按下 <kbd>Enter</kbd>，即可打开一个以该会话工作目录为根目录的交互式 shell（仅当会话是在真实 TTY 上的本地、受信任且当前空闲的会话时才会启用）。 仅限用户或受管范围 — 无法被仓库覆盖。                                                                                                                                                                                                          |
| `showReasoning`                                                                                                                                                                                   | `boolean`                                 | None                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 在时间线中显示模型推理。 可以使用 <kbd></kbd> 或 + 进行设置，或使用 `/settings`<kbd></kbd>`/config` 进行切换。 您的首选项会在不同会话之间保留。                                                                                                                                                                                                                                     |
| `showTimestamps`                                                                                                                                                                                  | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 在时间线中显示消息旁边的较暗的 `HH:mm` 时间戳。 助理回复和工具调用不会获得时间戳。                                                                                                                                                                                                                                                                                        |
| `showTipsOnStartup`                                                                                                                                                                               | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 在 CLI 启动时显示随机命令提示。                                                                                                                                                                                                                                                                                                                    |
| `sidebar`                                                                                                                                                                                         | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 启用当前会话边栏。 将其设为 `false` 可将其完全禁用，隐藏编辑器提示和 <kbd>←</kbd> 打开手势。 请参阅“[GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#sidebar-and-sessions-tab-shortcuts)”。                                                                                                                                      |
| `skillDirectories`                                                                                                                                                                                | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 用于搜索自定义技能定义的其他目录（除了 `~/.copilot/skills/`）。                                                                                                                                                                                                                                                                                            |
| `statusLine`                                                                                                                                                                                      | `object`                                  | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 自定义状态行显示。                                                                                                                                                                                                                                                                                                                             |
| `type`：必须是 `"command"`。                                                                                                                                                                           |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `command`：用于接收 stdin 上的会话 JSON 的可执行脚本的路径，并将状态内容输出到 stdout。               `padding`：可选数量的左填充空格。                                                                                                    |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `refreshInterval`：可选的整数秒数（`1`–`2147483`）以在计时器上重新运行命令，而不是仅在事件上运行;仅当会话状态发生更改时，省略它以刷新。 如果命令无法启动、退出时返回非零状态，或无法通过标准输入接收状态 JSON，CLI 会在每次连续失败期间记录一次警告，并将状态行留空，而不是静默失败。 使用 `--log-level all` 运行以查看底层错误详情。 |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `stayInAutopilot`                                                                                                                                                                                 | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 在每个任务完成之后，保持 Autopilot 模式。 启用后，在任务完成之后输入的下一个提示也会在 autopilot 模式下进行处理。 有关详细信息，请参阅“[在 GitHub Copilot CLI 中使用 Autopilot 模式](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/use-autopilot-mode)”。                                                                                                                                         |
| `storeTokenPlaintext`                                                                                                                                                                             | `boolean`                                 | `false`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 允许在系统密钥链不可用时以纯文本 `config.json` 形式存储身份验证令牌。                                                                                                                                                                                                                                                                                            |
| `stream`                                                                                                                                                                                          | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 启用流响应。                                                                                                                                                                                                                                                                                                                                |
| `streamerMode`                                                                                                                                                                                    | `boolean`                                 | `false`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 隐藏预览模型名称、配额详细信息、提示词时间戳以及“有更新可用”的通知。 演示 Copilot CLI 或屏幕共享时非常有用。                                                                                                                                                                                                                                                                        |
| `subagents.agents`                                                                                                                                                                                | `object`                                  | `{}`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 各代理的模型配置，以代理名称为键。 每个值都是具有可选`model`（字符串）、 `modelPolicy` （或`"required"`）、 `effortLevel` （`"preferred"`字符串）和`contextTier`（`"default"`、或`"long_context"``"inherit"`）字段的对象。 将`model`、`effortLevel`或`contextTier`设置为`"inherit"`，以便在调度时使用父会话的值。 当代理定义本身设置了 `modelPolicy: "required"` 时，`modelPolicy` 不起作用——这里无法覆盖这一锁定设置。                     |
| `/subagents`使用斜杠命令以交互方式配置这些设置。                                                                                                                                                                    |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `subagents.agents["rubber-duck"].autoInvoke`                                                                                                                                                      | `boolean`                                 | `false`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 允许Copilot主动咨询橡皮鸭代理，而无需被要求。 若要更改此项，请运行 `/subagents`，选择 `rubber-duck`，按 **Enter**，然后切换 **主动触发**。                                                                                                                                                                                                                                        |
| `subagents.disabledSubagents`                                                                                                                                                                     | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 已关闭的子代理的名称。 使用交互式会话中的 \*\*\*\* 选取器中每个代理的 `/subagents` 控件管理此列表。                                                                                                                                                                                                                                                                        |
| `subagents.maxConcurrency`                                                                                                                                                                        | `number`                                  | 基于计划的                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | 此会话的最大并发子代理数。 仅对按使用量计费用户生效；对所有其他套餐均不生效。 上限为 `32`。 请参阅“[GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#subagent-limits)”。                                                                                                                                                                  |
| `subagents.maxDepth`                                                                                                                                                                              | `number`                                  | `6`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 最大子代理嵌套深度。 仅对按使用量计费用户生效；对所有其他套餐均不生效。 上限为 `256`。 请参阅“[GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#subagent-limits)”。                                                                                                                                                                    |
| `tabs.enabled`                                                                                                                                                                                    | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 显示主选项卡栏。 将其设为 `false` 以将其完全隐藏。                                                                                                                                                                                                                                                                                                        |
| `tabs.hide`                                                                                                                                                                                       | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 要隐藏的选项卡标识符。 接受的值：`"copilot"`、`"agents"`、`"issues"`、`"pull-requests"`、`"gists"`（匹配时不区分大小写）。                                                                                                                                                                                                                                            |
| `tabs.sort`                                                                                                                                                                                       | `string[]`                                | `[]`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 选项卡的显示顺序。 未列出的选项卡排在已列出的选项卡之后，并保持其默认的相对顺序。 忽略未知标识符。                                                                                                                                                                                                                                                                                    |
| `taskbarPresence`                                                                                                                                                                                 | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 在Windows任务栏上显示实时Copilot会话（代理图标和悬停卡）。 将其设置为 `false` 以选择退出。仅在启动时生效；在下次启动时生效。 仅适用于Windows。                                                                                                                                                                                                                                               |
| `terminalNotifications`                                                                                                                                                                           | `boolean`                                 | `false`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 启用桌面通知时，优先在受支持的终端（Ghostty、WezTerm）中使用由终端处理的 OSC 777 通知；如果不受支持或发送失败，则回退到操作系统原生通知。                                                                                                                                                                                                                                                      |
| `terminalProgress`                                                                                                                                                                                | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 在代理工作时发送 OSC 9;4 终端进度指示器。 支持的终端包括 Windows 终端、iTerm2、Ghostty 和 ConEmu。                                                                                                                                                                                                                                                                 |
| `theme`                                                                                                                                                                                           |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `"default"`                                                                                                                                                                                       |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| \| `"github"` \|`"dim"` \| `"high-contrast"`\| `"colorblind"`                                                                                                                                     | `"github"`                                | 终端输出的调色板。 由`/settings``/theme`斜杠命令管理。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |                                                                                                                                                                                                                                                                                                                                       |
| `colorMode` 是此设置已弃用的别名。                                                                                                                                                                           | <!-- markdownlint-disable-line GHD046 --> |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `toolSearch`                                                                                                                                                                                      | `boolean`                                 | 取决于模型和功能                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 控制工具搜索（延迟的工具加载）。 将 `toolSearch: false` 设为不参与工具搜索。                                                                                                                                                                                                                                                                                     |
| `transcriptView`                                                                                                                                                                                  |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `"default"`                                                                                                                                                                                       |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| \| `"concise"`                                                                                                                                                                                    | `"default"`                               | 将其设置为 `"concise"`，以便将工具活动归入时间线中可展开的工作摘要。 将其设置为 `"default"` 以显示完整的原语言转录文本。                                                                                                                                                                                                                                                                                                                                                                                                                                                      |                                                                                                                                                                                                                                                                                                                                       |
| `updateTerminalTitle`                                                                                                                                                                             | `boolean`                                 | `true`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 在终端选项卡或窗口标题中显示当前意向。                                                                                                                                                                                                                                                                                                                   |
| `worktreeBaseRef`                                                                                                                                                                                 |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| `"head"`                                                                                                                                                                                          |                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                       |
| \| `"defaultBranch"`                                                                                                                                                                              | `"head"`                                  | 由 `/worktree`、`/worktree new`、`/new worktree`、`/move` 和 `--worktree` 创建的新工作树的起始点。               `"defaultBranch"` 从远程默认分支开始，而不是当前检出的分支。 `/fork worktree` 总是从 `HEAD` 创建分支，不受此设置影响。                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                                                       |
| `worktreePathTemplate`                                                                                                                                                                            | `string`                                  | 取消设置                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 其中`/worktree`，`/move`以及`/new``--worktree`创建工作树，例如`~/src/worktrees/{repo}/{branch}`。 支持 `{repoPath}`、`{repo}`、`{branch}` 和 `{branchSlug}` 占位符。 未设置时，将使用默认布局 `<repo>.worktrees/`，并将分支名称中的斜杠转换为短横线。                                                                                                                                      |

> [!TIP]
> 运行 `copilot help sandbox` 以查看完整的沙盒参考文档，其中包括受支持的主机和所有 `sandbox` 设置键。

对话框将 `/sandbox` Git 身份验证、 `gh` 身份验证和掩码环境变量分组到专用 **凭据** 选项卡下，并显示 `settings.json` 存储当前沙盒配置的路径。 在“文件系统”\*\*\*\* 选项卡上，配置的路径列表按权限汇总（例如，`2 read/write, 1 read-only`），位于“用户配置的路径”\*\*\*\* 行后面。 在该行按下 <kbd>Enter</kbd> 键可打开完整列表，该列表会占用光标和标签栏，直到你按下 <kbd>Esc</kbd> 键。配置的路径显示为绝对路径，而不是 `./` 相对形式或 `~` 缩略形式。 添加路径时输入 `~/path`，仍会将其扩展为你的主目录路径。 在`/sandbox`对话框中按<kbd>Ctrl</kbd>+<kbd>E</kbd>，可保存所有待处理的更改，并在编辑器（`VISUAL`、`EDITOR`或`settings.json`）中打开`COPILOT_EDITOR`，与`/settings`中的相同快捷键保持一致。 编辑并保存文件后，对话框会从磁盘重新加载其状态。

主机规则和 `sandbox.userPolicy.network.proxy` 使用内置本地代理。 配置两者后，本地代理会在将流量转发到上游代理之前应用主机规则。 上游凭据位于沙盒化子进程之外。 关闭出站访问会禁用上游代理，但主机规则仍适用于允许的本地连接。

CIDR 前缀范围从 `/0` 到 `/32`（IPv4），从 `/0` 到 `/128`（IPv6）。 CIDR 必须使用网络地址，且主机位为零。 例如，`10.1.2.3/16` 会被拒绝，建议使用 `10.1.0.0/16`。

当本地代理解析主机名时，匹配的主机名、IP 地址或 CIDR 可作为每个允许列表中的替代性放行条件。 每个解析的地址必须满足每个非空用户和设备托管的允许列表，并且任何匹配的拒绝规则都会阻止请求。 例如，用户主机名授权可以与受管理的 CIDR 限制组合使用，列表中无需存在相同条目。

可以在用户设置或设备管理的设置中配置主机规则。
在服务器管理的企业设置文件中，不支持 `allowedHosts` 和 `blockedHosts`。 CIDR 支持不适用于 `sandbox.credentials` 中的凭据注入目标。

上游代理会自行解析主机名。 仅限 CIDR 的允许规则无法允许使用未解析主机名的请求，IP 或 CIDR 拒绝规则不能限制该代理选择的地址。 对上游代理强制实施这些地址限制。

当沙盒设置中未设置代理时，本地代理会按以下顺序从主机上的第一个非空环境变量中选择其上游代理：`HTTPS_PROXY`、`HTTP_PROXY`、`ALL_PROXY`。 仅支持 `http://` 和 `https://` 代理，不支持 `socks5`。

与主机 `NO_PROXY` 匹配的目标仅绕过此继承的上游代理。 沙盒的本地代理仍处理这些连接并应用其主机规则。 沙盒设置中配置的代理会忽略 `NO_PROXY`。

在 macOS 和 Linux 上，沙盒会限制直接连接，以便程序无法避免代理。 在 Windows 上，沙盒依赖于会遵循代理设置的程序。 因此，在 Windows 上忽略代理设置的程序可以直接连接并绕过你的主机规则。 Windows 代理和主机规则还需要受支持的主机和 `allowLocalNetwork: true`，它允许专用网络访问。 在 Linux 上，代理设置拒绝除 `[::]` 双堆栈通配符以外的 IPv6 地址字面量。 使用 IPv4 终结点或支持 IPv4 的主机名。

在 macOS 上，沙盒命令可以打开到本地端口的直接 TCP 连接，例如它们启动的生成守护程序或测试服务器，仅当允许出站连接且不应用任何主机规则（`allowedHosts` 或 `blockedHosts`）时。 当主机规则适用时，localhost 只能通过本地代理作为 HTTP 请求访问。 到 localhost 的直接 TCP 连接会被阻止。

沙盒设置是用户级或企业管理的。 它们不是存储库可重写的。 有关配置步骤和网络限制，请参阅 [配置本地沙盒设置](/zh/copilot/how-tos/cloud-and-local-sandboxes/configuring-local-sandbox-settings)。

沙盒由[Microsoft eXecution 容器（MXC）](https://github.com/microsoft/mxc?utm_source=cli-config-directory-reference-article-microsoft-mxc\&utm_medium=docs\&utm_campaign=universe-2026)提供支持，该容器提供特定于平台的包含后端。
Copilot CLI 在 macOS 上使用 Seatbelt，在 Linux 上使用 Bubblewrap，在 Windows 上使用 ProcessContainer。

#### 代理客户端证书

当通过`proxyUrl`、`HTTPS_PROXY`或`HTTP_PROXY`配置的`https://`代理请求客户端证书时，CLI 会自动为相互 TLS（mTLS）选择操作系统托管标识。 无需证书路径、私钥或密码短语设置，私钥将保留在平台存储中。

| Platform           | 身份源                                    |
| ------------------ | -------------------------------------- |
| Windows操作系统        | 当前用户的 `MY` 证书存储                        |
| macOS              | 用户密钥链搜索列表，包括代理主机的首选身份                  |
| Linux （glibc）      | 与 Chromium 兼容的 NSS 数据库及其配置的 PKCS#11 模块 |
| Linux （musl） 和其他平台 | 不支持。 普通代理行为保持不变。                       |

客户端标识选择仅适用于 `https://` 代理，不适用于直接请求、 `NO_PROXY` 匹配或 `http://` 代理。 CLI 会在每个请求中读取平台存储，因此证书轮换或智能卡插入不需要重启。

#### PowerShell 启动标志

设置 `powershellFlags` 控制在运行时自己的标志之前传递的标志。 例如，通过设置 `-NoProfile` 来删除 `["-NoLogo"]` 会加载你的 PowerShell 配置文件，包括其中的别名、模块和函数。 这可能会导致启动速度变慢、产生意外输出或更改 shell 行为。

空数组加载配置文件并显示 PowerShell 版本横幅。 还可以添加 `-Sta` 以启用用于 COM 互操作的单线程单元模式，或添加 `-ExecutionPolicy`，后跟 `Bypass`，以更改执行策略。

不包括与运行时的命令执行、生命周期或输出处理冲突的标志：

| Flags                                     | 冲突                   |
| ----------------------------------------- | -------------------- |
| `-Command`、`-c`、`-CommandWithArgs`、`-cwa` | 替换或与运行时的命令冲突         |
| `-File`、`-f`                              | 执行脚本文件而不是运行时的命令      |
| `-EncodedCommand`、`-e`                    | 将命令源替换为 Base64 编码的输入 |
| `-NoExit`、`-noe`                          | 阻止运行时托管关闭            |
| `-NonInteractive`、`-noni`                 | 抑制运行时管理的提示           |
| `-InputFormat`、`-OutputFormat`            | 更改序列化并破坏基于文本的输出解析    |
| `-ServerMode`、`-SSHServerMode`            | 启动远程处理终结点而不是 shell   |
| `-Help`、`-?`、`-Version`                   | 打印信息和退出，而不是运行命令      |

运行时在交互式会话中使用 `-NoExit -Command`，并使用 `-Command` 进行一次性执行。

### 存储库设置 （`.github/copilot/settings.json`）

存储库设置适用于在存储库中工作的每个人。 它们将提交到存储库并与协作者共享。

> [!NOTE]
> 存储库配置文件（`enabledPlugins` 和 `extraKnownMarketplaces`）中与插件相关的键也会被 Copilot in the cloud 读取，而不只是被 Copilot CLI 读取。 这样，便可以从单个文件中为两个客户端启用相同的插件。 有关插件的详细信息，请参阅 [用于 GitHub Copilot 的插件](/zh/copilot/concepts/customizations/plugins)。

存储库级别仅支持下表中列出的密钥。 将无提示地忽略任何其他密钥（包括用户配置文件中有效的密钥）。 每个受支持的键都有一个方向性合并策略，可确保覆盖操作保持“失败时关闭”且安全。

| 密钥                                                                                                    | 类型                        | 合并行为                | 说明                                                                                                                       |
| ----------------------------------------------------------------------------------------------------- | ------------------------- | ------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| `companyAnnouncements`                                                                                | `string[]`                | 已替换 — 存储库优先         | 启动时随机显示的消息。                                                                                                              |
| `contextTier`                                                                                         |                           |                     |                                                                                                                          |
| `"default"`                                                                                           |                           |                     |                                                                                                                          |
| \| `"long_context"`                                                                                   | 已替换 — 存储库优先               | 固定默认上下文层级。          |                                                                                                                          |
| `deniedUrls`                                                                                          | `string[]`                | 并集 — 仓库可以添加条目，但绝不删除 | URL 或域名已被阻止。                                                                                                             |
| `disableAllHooks`                                                                                     | `boolean`                 | 存储库优先               | 禁用所有挂钩。                                                                                                                  |
| `disabledMcpServers`                                                                                  | `string[]`                | 并集 — 仓库可以添加条目，但绝不删除 | MCP 服务器已配置但未启动。                                                                                                          |
| `disabledSkills`                                                                                      | `string[]`                | 并集 — 仓库可以添加条目，但绝不删除 | 已发现但未加载的技能                                                                                                               |
| `effortLevel`                                                                                         | `string`                  | 已替换 — 存储库优先         | 固定默认推理工作量。 接受`none`、`minimal`、`low`、`medium`、`high`、`xhigh`或`max`，具体取决于模型。 未设置时，将采用模型的默认值；对于大多数模型，该值为 `medium`。          |
| `enabledPlugins`                                                                                      | `Record<string, boolean>` | 已合并 — 存储库覆盖用户的相同密钥  | 声明性插件自动安装。                                                                                                               |
| `extraKnownMarketplaces`                                                                              | `Record<string, {...}>`   | 已合并 — 存储库覆盖用户的相同密钥  | 此存储库中提供的插件市场。 每个条目的 `source` 均为必填项。 在条目上设置 `autoUpdate: true` 在仓库级别会被接受，但目前会被忽略 — 自动更新选项仅在用户自己的设置或托管（MDM/服务器）设置中设置时才会生效。 |
| `hooks`                                                                                               | `object`                  | 已合并 — 存储库覆盖用户的相同密钥  | 范围限定到此存储库的挂钩定义。 请参阅“[与 GitHub Copilot CLI 一起使用挂钩](/zh/copilot/how-tos/copilot-cli/customize-copilot/use-hooks)”。         |
| `includeCoAuthoredBy`                                                                                 | `boolean`                 | 已替换 — 存储库优先         | 在提交中添加 `Co-authored-by` 尾注。                                                                                              |
| `mergeStrategy`                                                                                       |                           |                     |                                                                                                                          |
| `"rebase"`                                                                                            |                           |                     |                                                                                                                          |
| \| `"merge"`                                                                                          | 已替换 — 存储库优先               |                     |                                                                                                                          |
| `/pr fix conflicts`、`/pr fix all`、`/pr auto` 和 `/pr agentmerge` 如何将基础分支引入您的拉取请求分支。                    |                           |                     |                                                                                                                          |
| `rebase` 使用 `--force-with-lease`强制推送，同时 `merge` 推送合并提交。 取消设置时，`/pr fix` 命令会每次询问，而 `/pr auto` 让代理自行选择。 |                           |                     |                                                                                                                          |
| `model`                                                                                               | `string`                  | 已替换 — 存储库优先         | 将此仓库的默认模型置顶。                                                                                                             |
| `respectGitignore`                                                                                    | `boolean`                 | 仅收紧 — 仓库可以启用，但无法禁用  | 从 `@` 文件提及选取器中排除 gitignored 文件。                                                                                          |

`model`、`effortLevel` 和 `contextTier` 覆盖仅在工作目录为[受信任](/zh/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools)时生效。

仅通过存储库启用的 `enabledPlugins` 插件的范围限定为该存储库：它在声明存储库中自动安装和激活，但全局保持禁用状态，因此它永远不会在无关项目中激活。 离开存储库，或者存储库禁用该插件时，会关闭其 MCP 服务器，并停用该会话中的代理和技能。

### 仓库级模型允许列表 (`.github/allowed_models.txt`)

通过位于 `.github/allowed_models.txt` 的纯文本允许列表（从当前工作目录的仓库根目录（或位于仓库之外的工作目录本身）解析而来）来限制仓库可使用的内置模型。

每一行都是与模型 ID 匹配的 glob 模式，或者是一条 `fallback:` 指令，用于指定当已配置或请求的模型不被允许时应使用的模型：

```text
# .github/allowed_models.txt
fallback: gpt-6-astra
gpt-6-astra
gpt-6-sol
claude-sonnet-*
```

| 规则                   | 说明                                         |
| -------------------- | ------------------------------------------ |
| `*`                  | 允许所有模型（不存在文件时的默认设置）。                       |
| `MODEL-ID`           | 允许指定精确的模型 ID。                              |
| `GLOB-PATTERN`       | 允许与 glob 模式匹配的模型 ID（例如，`claude-sonnet-*`）。 |
| `fallback: MODEL-ID` | 必须且仅需指定一次。 当活动模型不被允许时，Copilot 将使用此模型。      |
| `#`                  | 注释行。                                       |

不支持否定模式 (`!pattern`)，备用模型必须是精确的 ID（而非通配符），且备用模型本身必须匹配已配置的通配符之一。               Copilot CLI 会重新评估 `/cd` 上的策略，并在运行前以错误信息拒绝无效文件。

允许列表仅适用于 Copilot 的内置模型。 它无法筛选出使用自带 API 密钥 （BYOK） 方法添加的自定义模型。 无论配置的模式如何，BYOK 模型都会保持列出和可选择状态，并且 `fallback:` 指令永远不会应用于它们。 有关详细信息，请参阅 [在企业中为 GitHub Copilot 启用自定义模型](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/enable-custom-models) 和 [在你的组织中为 GitHub Copilot 启用自定义模型](/zh/copilot/how-tos/administer-copilot/manage-for-organization/enable-custom-models)。

### 本地设置 （`.github/copilot/settings.local.json`）

在存储库中创建 `.github/copilot/settings.local.json`，用于存放那些不应被提交的个人覆盖。 将此文件添加到 `.gitignore`.

本地配置文件使用与存储库配置文件 （`.github/copilot/settings.json`） 相同的架构，并优先于它。

## MDM 托管设置

IT 管理员可以通过移动设备管理（MDM）托管设置下发基线策略，而不是要求按用户逐一配置。 这些设置对受支持的密钥应用设备级默认值，并在用户设置之前加载。

托管设置在每个会话托管模式（交互式、`-p`、`--acp`、以及`--ahp-host``--server`）中统一应用，因此，通过不同的入口点启动会话，无法绕过企业 MCP、权限和插件策略。

Copilot CLI 在启动时除了加载 MDM 外，还会加载由服务器管理的设置。 除了具有严格组合规则的键外，MDM 和服务器管理的设置 **按键**解析：MDM 的值对于它设置的任何键都胜出，服务器的值会填充 MDM 未设置的键。 这样，组织就可以通过 MDM 设置一些策略，同时仍从服务器接收其他托管默认值，例如 `model`。

对于 `strictPluginOnlyCustomization`，限制会综合自本机 MDM、管理员部署的 `managed-settings.json` 文件、服务器管理的设置和策略帮助程序设置。 受任何源限制的类别将保持受限。 将该键设置为 `false` 或在另一个源中设置为更窄的数组，都不能移除该限制。

长时间运行的会话每小时都会重新获取并重新应用托管设置，因此策略更改（例如某个组织启用 `permissions.disableBypassPermissionsMode`）无需重启会话即可生效。

### MDM 托管设置源

Copilot CLI 从平台特定的 MDM 或基于文件的位置中读取托管设置。

| Platform    | 源类型      | Location                                                           |
| ----------- | -------- | ------------------------------------------------------------------ |
| macOS       | MDM 属性列表 | `com.github.copilot`                                               |
| macOS       | File     | `/Library/Application Support/GitHubCopilot/managed-settings.json` |
| Windows操作系统 | MDM 注册表  | `HKLM\SOFTWARE\Policies\GitHubCopilot`                             |
| Windows操作系统 | File     | `%ProgramFiles%\GitHubCopilot\managed-settings.json`               |
| Linux       | File     | `/etc/github-copilot/managed-settings.json`                        |

> [!NOTE]
> 在 POSIX 系统上， Copilot CLI 拒绝基于文件的托管设置，这些设置是符号链接，不是根拥有的，也不是世界可写的。

### 文件格式

将基于文件的托管设置编写为 JSON。

```json
{
    "model": "auto",
    "permissions": {
        "disableBypassPermissionsMode": "disable"
    }
}
```

> [!NOTE]
> `model` 是顶级密钥。 将其嵌套为 `permissions.model` 的旧配置仍然有效——当缺少顶层 `model` 键时，运行时会回退到该位置——但新配置应将 `model` 写在顶层。

### 支持的密钥

MDM 托管设置中仅支持以下密钥。

| 密钥                                                                                                                                                                                                                                                               | 说明                                                                                                                                                                                                                                                                                                                                                           |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `allowedMcpServers`                                                                                                                                                                                                                                              | 用户可加载的 MCP 服务器允许列表，通过 `serverUrl`、`serverCommand` 或 `serverName` 进行匹配。 受信任的第一方服务器（例如内置 GitHub MCP 服务器）始终是豁免的。 将此键留空会允许所有非默认服务器；空数组会拒绝所有这些服务器。 请参阅 [托管 MCP 服务器允许/拒绝列表](#managed-mcp-server-allowdeny-list)。                                                                                                                                                   |
| `allowManagedMcpServersOnly`                                                                                                                                                                                                                                     |                                                                                                                                                                                                                                                                                                                                                              |
| 将其设置为 `true`，以阻止用户或工作区允许列表扩大托管 MCP 服务器允许列表。 托管插件或强制启用插件的服务器以及任何固定托管 MCP 部署仍符合条件。 拒绝规则仍适用，受信任的第一方服务器仍然豁免。                                                                                                                                                         |                                                                                                                                                                                                                                                                                                                                                              |
| `autoTier`                                                                                                                                                                                                                                                       | 为将`"intelligence"`设置为`model`的会话设置默认自动路由层级（`auto`、`"efficiency"` 或 `"balance"`）。 纯字符串会严格锁定该层级，覆盖用户和仓库设置，并对 `/settings` 隐藏该层级。 请改用 `{"overridable": "TIER"}` 来设置组织默认值，用户和存储库仍可覆盖该默认值。                                                                                                                                                                          |
| `"fast"` 不再可选，并会发出警告并回退到 `"balance"`。                                                                                                                                                                                                                            |                                                                                                                                                                                                                                                                                                                                                              |
| `communication.support.url`                                                                                                                                                                                                                                      | 组织帮助页的绝对 `http` 或 `https` URL。 仅提供信息。 客户端可以在原本会告知用户联系其管理员的任何地方添加指向此处的链接。 整个 `communication` 块是从提供它的最高优先级通道中获取的。                                                                                                                                                                                                                                              |
| `deniedMcpServers`                                                                                                                                                                                                                                               | 绝不能加载的 MCP 服务器阻止列表，其匹配方式与 `allowedMcpServers` 相同。 无论允许列表如何，匹配的非默认服务器均会被阻止 — 拒绝规则始终优先。 请参阅 [托管 MCP 服务器允许/拒绝列表](#managed-mcp-server-allowdeny-list)。                                                                                                                                                                                                           |
| `enabledPlugins`                                                                                                                                                                                                                                                 | 启用或禁用特定插件                                                                                                                                                                                                                                                                                                                                                    |
| `extraKnownMarketplaces`                                                                                                                                                                                                                                         | 添加可信的插件市场                                                                                                                                                                                                                                                                                                                                                    |
| `forceLoginOrgs`                                                                                                                                                                                                                                                 | 将登录限制为经批准的 GitHub组织集合（组织登录名数组，匹配时不区分大小写）。                                                                                                                                                                                                                                                                                                                    |
| Copilot 仅适用于属于至少一个所列组织的账户；个人账户、仅属于其他企业的账户，或使用 BYOK/API 密钥进行身份验证的情况都会被拒绝，并返回可操作的错误提示。 设置一个空数组以关闭引脚而不删除密钥。 通过设备通道（MDM plist/registry 或 `managed-settings.json`）部署此密钥，因为它必须能够重定向开发人员的第一个登录 - 服务器管理的通道仅到达已向组织进行身份验证的帐户。 此密钥关闭失败：不可用的值或无法在已知托管设备上读取的托管策略，阻止所有登录，直到修复。 |                                                                                                                                                                                                                                                                                                                                                              |
| `forceRemoteSettingsRefresh`                                                                                                                                                                                                                                     | 即使存在最新的缓存策略，也要求在启动时重新获取由服务器管理的设置。 已缓存的策略无法满足新鲜度要求。 如果提取失败，则在确认当前策略之前，受影响的操作将保持受限。 设备 （MDM） 值优先于缓存的服务器值。                                                                                                                                                                                                                                                      |
| `model`                                                                                                                                                                                                                                                          | 为所有用户设置默认模型（可由 `--model` 标志或恢复的会话所使用的模型覆盖）。                                                                                                                                                                                                                                                                                                                  |
| `effortLevel` 和 `contextTier` 与 `model` 一同设置时，会应用与相应的 [存储库设置](#repository-settings-githubcopilotsettingsjson) 键相同的托管推理强度和上下文层级，但前提是托管模型支持显式的推理强度/上下文选项。                                                                                                          |                                                                                                                                                                                                                                                                                                                                                              |
| `permissions`                                                                                                                                                                                                                                                    | 设置托管权限，包括 `disableBypassPermissionsMode`、`deny` / `ask` / `allow` 规则数组和 `limitTo` 域边界数组。 请参阅[托管权限规则](#managed-permission-rules)和[域边界 (`limitTo`)](#domain-boundary-limitto)。                                                                                                                                                                                 |
| `policyHelper`                                                                                                                                                                                                                                                   | 注册提供最低优先级托管设置层的可执行文件。 字段： `path` （必需），外加可选 `args`、 `timeoutMs`和 `refreshIntervalMs`。 如果设备（MDM）和服务器策略都注册了 `policyHelper`，则以设备注册为准。                                                                                                                                                                                                                            |
| `remoteControl`                                                                                                                                                                                                                                                  | 控制此设备上的会话是否可以从其他设备进行控制。                                                                                                                                                                                                                                                                                                                                      |
| `mode` 是 `"enabled"`， `"disabled"`或 `"requireSSO"` （在设置时需要 `githubDotComOrganizations` ）。                                                                                                                                                                        |                                                                                                                                                                                                                                                                                                                                                              |
| `requireBase64ImageAttachments`                                                                                                                                                                                                                                  | 当 `true` 时，需要 base64 编码的图像附件，而不是附件 URL。                                                                                                                                                                                                                                                                                                                      |
| `false` 或未设置保留现有行为。                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                                                                              |
| `sandbox`                                                                                                                                                                                                                                                        | 设置一个用户无法放宽的沙盒策略下限。 支持的设置包括 `allowBypass`、`sandboxLspServers`、`auth.gh`、`addCurrentWorkingDirectory`、`learningMode`、`sandboxMcpServers`、`allowDevToolAccess`、`auth.git`、`userPolicy.*`、`failIfUnavailable`，以及 `enabled` 文件系统和网络规则。 在更安全的方向上，托管值始终优先于用户自己的值。 启用沙盒、要求其必须成功，以及将 MCP 和 LSP 服务器置于沙盒中运行，这些设置都无法关闭。 禁用绕过功能或凭据注入后，将无法重新启用。 文件系统允许列表只能缩小，拒绝的路径只能添加到其中。 |
| `failIfUnavailable` 只能在无法建立沙盒时由管理员设置并阻止会话。 对于用户可以自行设置的设置，请参阅 [“用户设置](#user-settings-copilotsettingsjson) ”或“运行 `copilot help sandbox`”。                                                                                                                          |                                                                                                                                                                                                                                                                                                                                                              |
| `sandbox.sandboxLspServers`                                                                                                                                                                                                                                      | 布尔值，默认值为 `true`. 启用沙盒后，语言服务器在会话的沙盒策略下启动。 将其设置为 `false` 以在沙盒外运行语言服务器，但仍受托管沙盒策略下限的约束。                                                                                                                                                                                                                                                                          |
| `shellShortcut`                                                                                                                                                                                                                                                  | 为所有用户强制启用或强制禁用 `$` 交互式 shell 的快捷方式。 托管值始终替代用户自己的 `shellShortcut` 设置。                                                                                                                                                                                                                                                                                         |
| `strictKnownMarketplaces`                                                                                                                                                                                                                                        | 将插件限制为已知市场的允许列表（市场规格的 JSON 数组）。 允许列表一旦设置，也会适用于内置市场——空数组（`[]`）会隐藏并阻止所有市场，包括内置市场，而不仅仅是用户或代码仓库添加的市场。                                                                                                                                                                                                                                                            |
| `strictPluginOnlyCustomization`                                                                                                                                                                                                                                  | 要求所选自定义类别来自符合条件的插件或托管设置。 来自各托管来源的限制会叠加，且不能由用户或存储库设置放宽。 请参阅 [`strictPluginOnlyCustomization`](/zh/copilot/reference/enterprise-administrators/enterprise-managed-settings#strictpluginonlycustomization)。                                                                                                                                                     |
| `allowManagedHooksOnly`                                                                                                                                                                                                                                          | 将挂钩来源限制为企业管理的挂钩，以及来自托管策略要求的插件的挂钩。 有关特定于挂钩的限制，请参阅 [GitHub Copilot 挂钩参考](/zh/copilot/reference/hooks-reference#managed-hook-restrictions)。                                                                                                                                                                                                                     |
| `telemetry`                                                                                                                                                                                                                                                      | 推送基线 OpenTelemetry 导出配置：`enabled`、`endpoint`、`protocol`、`headers`、`resourceAttributes`、`captureContent`、`lockCaptureContent`、`headersProvider` 和 `serviceName`。 请参阅“[OpenTelemetry reference](/zh/copilot/reference/enterprise-administrators/opentelemetry-reference)”。                                                                                     |

> [!NOTE]
>
> * ```
>             `policyHelper.path` 接受绝对路径、相对于主目录的路径 (`~/...`) 或从 `PATH` 解析出的纯程序名。 其他相对形式均不被接受。 注册请求已被接受并验证，但运行时尚未调用辅助程序 — 辅助程序的执行功能将在未来版本中提供。
>   ```
> * 当 `remoteControl.mode` 为 `"requireSSO"` 时，在 `remoteControl.githubDotComOrganizations` 中列出允许的组织。 客户端必须对至少一个列出的 GitHub.com 组织进行 SSO 授权，因此不再需要对所有组织进行授权。
> * 在 MDM 托管设置中将`permissions.disableBypassPermissionsMode`设置为`"disable"`，以在设备级别阻止“全部允许”选项。 帐户切换无法替代此策略。 如果设置了无法识别的值，CLI 会记录该问题，并将 `"disable"` 强制设为故障关闭（fail-closed）的默认值。 请参阅“[GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#restricting-the-allow-all-options)”。
> * 大多数受管理的键会锁定整行：本地编辑会在下次加载时被受管理的值悄然覆盖。               `enabledPlugins` 和 `extraKnownMarketplaces` 是例外 — 托管层会逐字段将这些映射与您的条目合并，而不是直接替换它们。 这意味着该锁是应用于 **每个条目** 的，而不是应用于整个键：由托管策略固定的插件或市场项无法在本地重新启用、禁用或重新指定指向，但同一映射中的其他条目仍完全由用户控制。
> *

`sandbox.learningMode` 仅适用于 Windows，只能通过原生 MDM（例如，通过 Intune 或注册表）设置——`managed-settings.json` 文件值将被忽略。 在具有拒绝捕获的主机上，将其设置为 `"allow"`，以在记录和允许模式下启动沙盒 shell 命令，而不是默认的记录和拒绝模式，记录每个文件系统或进程访问并允许它，而不是拒绝它（仍强制执行网络策略）。 这允许管理员在锁定队列的命令之前观察它们需要什么；这不是一种遏制模式。 状态行显示 `sandbox relaxed` ，shell 调用在应用时显示 `(sandbox relaxed)` 。
`deny` 值（默认值）或删除键会将队列返回到普通的强制沙盒，并且来自任何托管通道的 `deny` 始终优先于 `allow`。 用户设置和 SDK 主机无法设置此密钥。

### 受管理的权限规则

在托管`permissions`密钥下添加`deny`和`ask``allow`规则列表，以强制每个人实施权限策略。 无论是否设置了 `permissions.disableBypassPermissionsMode`，这都能正常工作。

```json
{
    "permissions": {
        "deny": ["Shell(rm -rf *)", "Domain(*.evil.example)"],
        "ask": ["Shell(git push *)"],
        "allow": ["Read(**)"]
    }
}
```

| 规则族                      | Matches                                                                                                             |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------- |
| `Bash(...)`、`Shell(...)` | Shell 命令。 使用 `<command> *`（例如 `git push *`）来匹配命令前缀；否则，该规则匹配精确文本。                                                    |
| `PowerShell(...)`        | PowerShell 命令，匹配方式与 `Shell(...)` 相同。                                                                                |
| `Read(...)`              | 文件读取/查看路径。 支持 glob 模式：`/` 表示工作区根目录，`~/` 表示用户主目录，`./` 表示当前工作目录。                                                      |
| `Edit(...)`、`Write(...)` | 文件写入/编辑路径，匹配方式与 `Read(...)` 相同。                                                                                     |
| `Domain(...)`            | URL 主机名，与 [URL 规则](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#tool-permission-patterns)一样匹配。 |

来自受管源的规则会按固定优先级合并：拒绝始终优先，然后是询问，最后是允许——如果匹配到 `deny` 规则，请求就会被阻止，即使同时也匹配了 `allow` 规则。
`deny` 和 `ask` 会在所有托管来源（服务器、MDM）中合并。               `allow` 要求每个声明 `allow` 列表的源都必须允许该操作 — 这是交集，而非并集。 如果设置了 `deny`、`ask` 或 `allow` 中的任意一个，则与它们均不匹配的操作将默认使用 `ask`，而不是静默穿透。

`Edit(...)` 和 `Write(...)` 规则适用于多个内置文件工具。 它们还涵盖由 shell 命令直接编写的文件。
Copilot CLI 可识别一组固定的这类写入操作。 它涵盖 Bash 输出重定向（`>`、`>>`、`>|`、`&>>`、`&>`）、PowerShell 输出重定向（`>`、`>>`、`*>`、`*>>`），以及少量原地 `sed` 编辑（`sed -i` 或 `--in-place`，以及 BSD 形式 `-i ''` 和 `-I ''`）。 当 Copilot CLI 可以从命令中识别出目标文件时，匹配的 `deny` 规则会阻止写入，而匹配的 `ask` 规则会先提示你。 即使像 `Shell(*)` 这样的宽泛规则原本会允许该命令，这一点也同样适用。 有时无法预先确定目标文件，例如，当路径来自某个变量时。 在这种情况下，这些路径规则不适用，并且命令由普通 shell 命令规则检查。

### 域边界 （`limitTo`）

在托管的`permissions`键下，与`deny`、`ask`和`allow`一起添加一个`limitTo`数组，以强制实施封闭式域允许列表：

```json
{
    "permissions": {
        "limitTo": ["github.com", "*.github.com"]
    }
}
```

`limitTo` 中仅支持 `Domain(...)` 条目。 在未提示的情况下，任何对列表外域名的代理网络请求都会被拒绝，并且用户规则、保存的审批和允许所有模式都无法放宽这一范围。 在 shell 请求中检测到的 URL 被视为 `Domain` 请求，并且还必须满足边界。
`limitTo`不会自行限制`shell`、`read`或`write`操作。

空 `limitTo` 列表拒绝每个域请求。 无效的列表或无效的条目将作为空列表强制执行（并报告为配置错误），而不是丢弃托管策略的其余部分。

`deny` 仍然优先于 `limitTo`。
`ask` 和 `allow` 仅进一步限定已位于边界内的请求。 同样 `allow`， `limitTo` 是跨托管源的交集，每个声明 `limitTo` 列表的托管源都必须允许该请求。

## 托管 MCP 服务器允许/拒绝列表

管理员可以直接通过 MDM 托管设置（独立于 [企业 MCP 允许列表）来管理 MCP](/zh/copilot/reference/copilot-cli-reference/cli-command-reference#enterprise-mcp-allowlist) 服务器。

在托管设置源中设置 `allowedMcpServers` 和/或 `deniedMcpServers` ：

```json
{
    "allowedMcpServers": [
        { "serverUrl": "https://mcp.example.com/*" },
        { "serverCommand": ["npx", "-y", "@example/mcp-server"] }
    ],
    "deniedMcpServers": [
        { "serverName": "untrusted-server" }
    ]
}
```

每个条目通过以下匹配器中的恰好一种来标识服务器。

| 匹配器             | Matches                  | 备注                                                                                              |
| --------------- | ------------------------ | ----------------------------------------------------------------------------------------------- |
| `serverUrl`     | 按 URL 指定的远程（HTTP/SSE）服务器 | 支持 `*` 通配符；方案和主机匹配不区分大小写，路径匹配区分大小写。               `${VAR}` 引用在匹配前展开。                            |
| `serverCommand` | 按精确命令和参数顺序排列的 stdio 服务器  | `${VAR}` 引用在匹配前展开。                                                                              |
| `serverName`    | 按分配的标签排序的服务器             | 允许列表条目限制为 `[A-Za-z0-9_./-]+`（区分大小写，无通配符；接受注册表名称，例如 `microsoft/playwright-mcp`），拒绝列表条目接受任何非空字符串。 |

规则：

* **受信任的第一方服务器** （例如，内置 GitHub MCP 服务器）始终免除这两个列表。 帐户的 Copilot MCP 策略仍适用。 如果该策略禁用 MCP，则内置 GitHub MCP 服务器不会启动。
* **未设置 `allowedMcpServers`** 时允许所有非默认服务器；**空数组** 会阻止所有非默认服务器（全部拒绝）。
* **未设置或为空的 `deniedMcpServers`** 不会阻止任何内容。
* ```
            **“拒绝”规则始终优先** — 只要也匹配 `allowedMcpServers`，服务器匹配 `deniedMcpServers` 就会被阻止。
  ```
* 对于远程服务器，匹配结果必须来自 `serverUrl` 条目；仅在不存在 `serverName` 条目的情况下，`serverUrl` 才算有效。 对于 stdio 服务器，匹配必须来自条目 `serverCommand` ; `serverName` 仅当不存在 `serverCommand` 条目时才会进行计数。

## 延伸阅读

* [GitHub Copilot CLI](/zh/copilot/how-tos/copilot-cli)
* [GitHub Copilot CLI 命令参考](/zh/copilot/reference/copilot-cli-reference/cli-command-reference)
* [GitHub Copilot 命令行界面编程参考](/zh/copilot/reference/copilot-cli-reference/cli-programmatic-reference)
* [GitHub Copilot CLI 插件参考](/zh/copilot/reference/copilot-cli-reference/cli-plugin-reference)
* [GitHub Copilot 挂钩参考](/zh/copilot/reference/hooks-reference)