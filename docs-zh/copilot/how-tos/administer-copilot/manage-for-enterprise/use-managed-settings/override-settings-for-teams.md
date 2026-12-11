# 为企业团队覆盖企业托管设置

通过为特定企业团队覆盖默认设置，避免限制过严的配置。

使用服务器管理的部署，可以将企业 `managed-settings.json` 的文件配置为根据其企业团队成员身份将不同的治理设置应用于用户组。 企业在统一位置定义所有设置，企业团队成员身份决定哪些用户会收到一组给定的值。
**如果尚未创建 `managed-settings.json` 该文件，请参阅 [企业管理设置入门](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/get-started)。**

若要让企业团队替换企业默认值，请在 `managed-settings.json` 中将该键标记为 `overridable`。 可覆盖密钥在已设置时采用企业团队的值，或者如果企业团队未设置，则回退至企业默认值。

## 支持的密钥

`{ "overridable": <VALUE> }` 语法适用于 `model`、`autoTier`、`fusionTier`、`permissions.disableBypassPermissionsMode`、`allowedMcpServers`、`permissions.ask`、`deniedMcpServers`、`permissions.deny`、`permissions.allow`、`extraKnownMarketplaces`、`strictKnownMarketplaces`、`strictPluginOnlyCustomization` 和 `sandbox` 键。

`enabledPlugins` 以叠加方式起作用。 企业 `managed-settings.json` 设定基准，企业团队文件可以在此基础上添加更多插件。

有关这些键及其语法的完整说明，请参阅 [企业管理设置](/zh/copilot/reference/enterprise-administrators/enterprise-managed-settings)。

## 为特定企业团队覆盖设置

这些说明适用于**由服务器管理的部署**（托管在GitHub上的`managed-settings.json`）。 其他部署方法不支持企业团队替代，并且需要通过 MDM 平台将不同的设置部署到不同的用户组。

你将使用 `copilot/team-mappings.json` 和 `copilot/teams/` 目录来配置哪些企业团队应使用不同于默认值 `copilot/managed-settings.json` 的设置。

完成本部分后， `.github-private` 存储库将具有以下结构：

* **`.github-private/`**
  * **`copilot/`**
    ***

`managed-settings.json`
\*\*: `{ "model": { "overridable": "auto" } }`
\* \*\*
`team-mappings.json`
\*\*: `{ "no-auto.json": ["special-team"] }`
\* **`teams/`**
\* \*\*
`no-auto.json`
\*\*: `{ "model": "unmanaged" }`

## 步骤

1. 在企业 `copilot/managed-settings.json` 文件中，标记想要使用 `{ "overridable": <VALUE> }` 语法进行替代的每个密钥。 你映射到企业团队的`json`文件只能为标记为可重写的密钥发送不同的值。

   当企业团队文件未为给定密钥声明其他值时，你在`managed-settings.json`中提供的`overridable`值为默认值。

   例如，将 `model`、`disableBypassPermissionsMode` 和 `allowedMcpServers` 交由企业团队：

   ```json
   {
     "model": { "overridable": "auto" },
     "permissions": {
       "disableBypassPermissionsMode": { "overridable": "disable" }
     },
     "allowedMcpServers": {
       "overridable": [
         { "serverUrl": "https://mcp.company.com/*" }
       ]
     }
   }
   ```

2. 在企业的存储库`.github-private`中创建`copilot/team-mappings.json`。 将每个企业团队设置文件映射到一个或多个企业团队 slug。 键是设置文件名，该值是由企业团队 slug 组成的数组，因此你可以将一个文件应用于多个企业团队。

   ```json
   {
     "devs.json": ["developers-all", "finops-dev"],
     "ai-users.json": ["ai-baseline-trained"],
     "frontier.json": ["ai-pioneers"]
   }
   ```

3. 在 `copilot/teams/` 下创建企业团队设置文件。 你可以包含标记为可覆盖的任何键、`autoTier` 的更严格值，以及附加键 `enabledPlugins`。 其他每个密钥都受企业默认值的约束。

   ```json
   {
     "model": "unmanaged",
     "permissions": {
       "disableBypassPermissionsMode": "unmanaged"
     },
     "allowedMcpServers": [
       { "serverUrl": "https://team-specific-mcp.company.com/*" }
     ]
   }
   ```

4. 提交更改并将其推送到默认分支。

GitHub 评估企业团队成员身份并为每个人应用匹配设置。 如果用户属于多个企业团队，则其企业团队文件会对大多数键采用限制最少的值进行合并，然后在企业设置之下应用，其中平台端的决定始终优先。

对于`strictPluginOnlyCustomization`，将改为合并匹配的企业团队限制。 任何匹配团队限制的类别将受到限制。

## 允许 MCP 开发团队使用独立服务器

可以将大多数开发人员保留在插件提供的 MCP 服务器上，同时允许企业团队开发和测试独立的 MCP 配置。 使用可覆盖的企业默认值和仅移除 `mcp` 限制的团队设置。

本示例使独立的可执行扩展对所有人都受限。 它不会更改市场限制、MCP 启用、服务器允许列表和拒绝列表或更严格的仅限托管策略。 设备管理的限制也仍然有效。

1. 为 MCP 开发人员创建企业团队。 在此示例中，它的 slug 是 `mcp-developers`。 将需要开发和测试 MCP 服务器的人员添加到此团队。

2. 在 `copilot/managed-settings.json` 中，将源限制设置为可覆盖：

   ```json
   {
     "strictPluginOnlyCustomization": {
       "overridable": ["mcp", "extensions"]
     }
   }
   ```

   保留其他托管设置，包括定义已批准的插件源的市场限制。 保留已在企业默认值和以下团队值中限制的任何其他类别。

3. 在 `copilot/team-mappings.json`中，将设置文件映射到企业团队：

   ```json
   {
     "mcp-development.json": ["mcp-developers"]
   }
   ```

   保留任何现有映射。 将 `mcp-developers` 替换为您的企业团队 slug。

4. 创建 `copilot/teams/mcp-development.json`，并使用替换值：

   ```json
   {
     "strictPluginOnlyCustomization": ["extensions"]
   }
   ```

   团队值将替换整个可重写的默认值。 包括应保持受限的每个类别。 将值设置为 `false` 从此层的此键中删除所有限制。

5. 提交并推送文件，然后在受支持的客户端中，分别验证团队成员和非成员的实际行为：

   * 如果其他策略允许这些配置，请确认团队成员可以使用独立的 MCP 配置。
   * 确认非成员不能使用相同的独立 MCP 配置。
   * 确认独立可执行扩展对两类用户均保持被阻止状态。

   没有适用替换的用户将保留企业默认值。

如果开发人员还属于其设置限制 `mcp`的团队，该限制仍适用。 若要允许独立 MCP 开发，请确保没有其他适用的团队或托管策略施加限制。