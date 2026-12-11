# 为组织或企业配置 MCP 注册表

创建和托管开发人员可以access的 MCP 服务器列表。

> [!IMPORTANT] 此功能处于 公开预览，不是限制 MCP 服务器访问的推荐方法。 更安全的正式发布方法是在企业的 `managed-settings.json` 文件中定义设置。 请参阅“[为企业配置 MCP 服务器允许列表](/zh/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist)”。 如果已使用插件市场，请参阅 [将 MCP 分发迁移到插件市场](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/manage-plugin-marketplaces-and-plugins#move-mcp-distribution-from-a-registry-to-a-marketplace)。

## 先决条件

在创建模型上下文协议 （MCP） 注册表之前，应了解 MCP 管理为你的公司的功能和优势。 请参阅“[公司中的 MCP 服务器使用情况](/zh/copilot/concepts/mcp-management)”。

## 选项 1：自承载 MCP 注册表

MCP 注册表的核心是一组 HTTPS 终结点，用于提供有关包含的 MCP 服务器的详细信息。 可以使用以下任一选项创建注册表：

* 分叉和自行托管开源MCP注册表。 若要开始，请参阅 [MCP 注册表快速入门](https://github.com/modelcontextprotocol/registry/tree/main?tab=readme-ov-file#quick-start) 在 `modelcontextprotocol/registry` 存储库中。
* 使用 Docker 在本地运行开源注册表。
* 发布自己的自定义实现。

> [!NOTE]
> 如果您希望开发人员访问本地 MCP 服务器，请在注册表中包含这些服务器，并确保使用正确的服务器 ID。 有关详细信息，请参阅“[MCP 私有注册表强制要求](/zh/copilot/reference/enterprise-administrators/mcp-private-registry-enforcement)”。

若要创建可访问 GitHub Copilot的有效 MCP 注册表，注册表必须满足以下要求：

* [终结点和规范要求](#endpoint-and-specification-requirements)
* [跨域资源共享要求](#cross-origin-resource-sharing-requirements)

### 终结点和规范要求

有效的注册表必须支持 URL 路由，并遵循 v0.1 MCP 注册表规范，包括以下终结点：

* `GET /v0.1/servers`：返回包含的所有 MCP 服务器的列表
* `GET /v0.1/servers/{serverName}/versions/latest`：返回特定服务器的最新版本
* `GET /v0.1/servers/{serverName}/versions/{version}`：返回特定版本的服务器的详细信息

有关请求的更多详细信息和示例 JSON 响应，请参阅 [官方 MCP 注册表文档](https://registry.modelcontextprotocol.io/docs)。

#### 对 v0.1 规范的支持

虽然 MCP 注册表使用 v0 规范启动，但该版本现在被视为不稳定，不应实现。 而是根据 v0.1 规范创建注册表，该规范在以下图面中受支持：

| Surface       | v0.1 支持                                                                                                                                                                                                                                                                                                                  |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| VS Code 业内人士  | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-check" aria-label="Supported" role="img"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0Z"></path></svg> |
| VS Code       | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-check" aria-label="Supported" role="img"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0Z"></path></svg> |
| Visual Studio | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-check" aria-label="Supported" role="img"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0Z"></path></svg> |
| Eclipse       | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-check" aria-label="Supported" role="img"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0Z"></path></svg> |
| JetBrains IDE | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-check" aria-label="Supported" role="img"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0Z"></path></svg> |
| Xcode         | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-check" aria-label="Supported" role="img"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0Z"></path></svg> |
| Copilot CLI   | <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-check" aria-label="Supported" role="img"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0Z"></path></svg> |

### 跨域资源共享要求

为了确保 Copilot 可以在获取注册表时成功发出跨域请求，注册表或反向代理必须包含跨域资源共享 (CORS) 标头。 将以下标头添加到所有 `/v0.1/servers` 终结点：

```http copy
Access-Control-Allow-Origin: *
Access-Control-Allow-Methods: GET, OPTIONS
Access-Control-Allow-Headers: Authorization, Content-Type
```

## 选项 2：将 Azure API 中心用作 MCP 注册表

Azure API 中心提供了一个完全托管的 MCP 注册表，其中包含自动 CORS 配置、内置治理功能，并且没有其他 Web 服务器设置。

1. 若要完成注册表的初始设置，请参阅 Azure 文档中的 [Register 并发现 API 清单中的远程 MCP 服务器](https://learn.microsoft.com/azure/api-center/register-discover-mcp-server)。
2. 如果您希望开发人员访问本地 MCP 服务器，请在注册表中包含这些服务器，并确保使用正确的服务器 ID。 有关详细信息，请参阅“[MCP 私有注册表强制要求](/zh/copilot/reference/enterprise-administrators/mcp-private-registry-enforcement)”。
3. GitHub Copilot为了确保可以提取注册表，请在 API 中心的可见性设置中允许匿名访问。
4. 复制 API 中心终结点 URL。 在下一篇文章中，你将使用此 URL 使注册表在整个公司中可用。

### 定价和限制

Azure API 中心提供**免费层**，用于基本 API 目录和发现，包括 MCP 注册表管理。 如果需要高于免费层附带的限制，可以升级到标准计划。 有关详细限制和定价，请参阅 Azure 文档中的 [Azure API 中心限制](https://learn.microsoft.com/azure/azure-resource-manager/management/azure-subscription-service-limits#azure-api-center-limits)。

## 后续步骤

创建 MCP 注册表后，可以为公司设置 MCP 策略。 请参阅“[限制 MCP 服务器对自定义注册表的访问](/zh/copilot/how-tos/administer-copilot/manage-mcp-usage/restrict-based-on-registry)”。