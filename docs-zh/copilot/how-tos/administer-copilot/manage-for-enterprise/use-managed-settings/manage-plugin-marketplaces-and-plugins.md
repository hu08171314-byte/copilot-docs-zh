# 使用企业管理的设置管理插件市场和插件

选择企业成员获取自定义项的位置，并通过共享插件市场分发已批准的工具。

作为企业管理员，你可以要求所选的 Copilot 自定义项来自符合条件的插件或托管设置。 这可以防止用户通过独立用户或项目配置提供这些自定义项。 结合市场限制，通过共享插件库分发批准的 MCP 工具和可执行画布，而无需完全禁用这些功能。

使用`managed-settings.json`文件配置这些控件，使插件市场可用，并要求安装或阻止特定插件。 有关企业托管设置的概述，请参阅 [企业管理设置入门](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/get-started)。

托管设置始终优先于存储库默认值和成员首选项。

## 为企业成员添加市场平台

使用 `extraKnownMarketplaces` 键来启用其他市场。 每个条目都有一个市场名称和一个 `source` 对象。 例如：

```json copy
{
  "extraKnownMarketplaces": {
    "engineering-tools": {
      "source": {
        "source": "github",
        "repo": "ORG/REPOSITORY"
      }
    }
  }
}
```

将 `ORG/REPOSITORY` 替换为包含该市场的存储库。 此设置中的市场名称必须与其`name`文件中的`marketplace.json`匹配。

成员需要对每个市场存储库具有 GitHub 读取访问权限。 对于专用市场，将其托管在其用户所属的组织中。

（可选）配置其他属性：

* 若要控制客户端是否刷新市场并更新其已安装的插件，请配置可选 `autoUpdate` 属性。
* 若要将应用市场安装限制为列出的源，也可以使用 `strictKnownMarketplaces`。 这还会禁用内置应用商店。

有关支持的源行为、配置详细信息和客户端支持，请参阅 [企业管理设置](/zh/copilot/reference/enterprise-administrators/enterprise-managed-settings)。

## 要求启用或阻止特定插件

使用 `enabledPlugins` 可要求或阻止特定插件。 每个键都使用格式 `PLUGIN-NAME@MARKETPLACE-NAME`。

* 将该值设置为 `true`，以要求启用该插件。
* 将该值设置为 `false`，以要求禁用该插件。

例如：

```json copy
{
  "enabledPlugins": {
    "PLUGIN-NAME@MARKETPLACE-NAME": true,
    "ANOTHER-PLUGIN@MARKETPLACE-NAME": false
  }
}
```

市场名称是市场的 `marketplace.json` 文件中的 `name`。 使用稳定的 kebab-case 名称，因为插件标识符使用它。

你可以通过 `team-mappings.json` 为企业团队要求启用或阻止其他插件。 请参阅“[为企业团队覆盖企业托管设置](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/override-settings-for-teams)”。

## 限制独立自定义

仅批准市场不会阻止用户在该市场之外配置独立自定义项。 使用 `strictPluginOnlyCustomization` 来要求所选类别来自符合条件的插件或托管设置。 将其与 `strictKnownMarketplaces` 结合使用，以限制符合条件的市场源。

要在限制独立 MCP 服务器和可执行 Copilot 扩展的情况下分发已批准的库：

1. 将以下配置添加到 `managed-settings.json` 文件，保留所需的任何其他设置：

   ```json copy
   {
     "extraKnownMarketplaces": {
       "engineering-tools": {
         "source": {
           "source": "github",
           "repo": "ORG/REPOSITORY"
         }
       }
     },
     "strictKnownMarketplaces": [
       {
         "source": "github",
         "repo": "ORG/REPOSITORY"
       }
     ],
     "enabledPlugins": {
       "REQUIRED-PLUGIN@engineering-tools": true,
       "BLOCKED-PLUGIN@engineering-tools": false
     },
     "strictPluginOnlyCustomization": ["mcp", "extensions"]
   }
   ```

2. 替换示例值：

   * 将这两个 `ORG/REPOSITORY` 实例替换为您的 marketplace 存储库。
   * 将 `engineering-tools` 替换为市场名称。
   * 将 `REQUIRED-PLUGIN` 和 `BLOCKED-PLUGIN` 替换为来自该市场的插件名称。
   * 如果您不需要要求或阻止特定插件，请删除任一插件条目。

3. 部署设置并验证企业使用的受支持客户端中的行为。 确认允许的插件的自定义项加载，而等效的独立 MCP 服务器和可执行扩展则不会加载。

在此示例中，`extraKnownMarketplaces` 提供应用市场定义。
`strictKnownMarketplaces` 键限制符合条件的市场源，而 `enabledPlugins` 则要求或阻止单个插件。 允许的市场中的其他合格插件仍可用，无需企业要求。

该 `strictPluginOnlyCustomization` 数组会阻止独立的 MCP 服务器和可执行扩展，包括画布提供程序。 符合条件的插件或托管设置提供的自定义项仍符合条件，但须遵循其他策略。 技能、自定义代理和挂钩不受此密钥的限制。 若要限制所有受支持的类别，请使用 `true` 而不是数组。

有关类别名称、策略组合和 VS Code 会话范围，请参阅 [`strictPluginOnlyCustomization`](/zh/copilot/reference/enterprise-administrators/enterprise-managed-settings#strictpluginonlycustomization)。

若要让指定的企业团队在为其他用户保留限制的同时开发独立的 MCP 服务器，请参阅 [“允许 MCP 开发团队使用独立服务器](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/override-settings-for-teams#allow-an-mcp-development-team-to-use-standalone-servers)”。

已批准的市场是一种分发控制措施，并不保证其插件安全。 继续查看插件代码并应用相应的 MCP 服务器、权限和沙盒策略。

## 将 MCP 分发从注册表迁移到市场

如果企业已使用插件市场，则可以一起分发批准的 MCP 服务器配置和技能，而不是维护单独的 MCP 注册表。 插件打包连接到或启动服务器所需的配置。 它们不会替代对远程 MCP 服务器的托管，也不会免除身份验证要求。

在 Copilot 策略中保持 **MCP 服务器**处于启用状态。 当该策略禁用 MCP 时，插件设置无法启用 MCP。

1. 检查你打算迁移到的每种客户端和会话类型是否受支持。 每项必须支持插件提供的 MCP 服务器、市场限制和仅插件限制。 保留不支持替换的客户端的现有控件。

2. 将已批准的 MCP 服务器配置打包到插件中，并添加到您的市场。 可以在同一插件中包含相关技能。 有关支持的格式和组件位置，请参阅 [插件与应用市场参考](/zh/copilot/reference/plugin-and-marketplace-reference)。

3. 在 [“限制独立自定义”](#restrict-standalone-customizations)中应用配置。 使用 `extraKnownMarketplaces` 提供市场，使用 `strictKnownMarketplaces` 限制符合条件的源。 在 `strictPluginOnlyCustomization` 中包括 `mcp`，并保留您已限制的任何其他类别。 如果需要特定插件，请使用 `enabledPlugins` 。

4. 验证每个受影响的客户端和会话类型的替换：

   * 确认成员可以安装允许的插件并使用其 MCP 工具。
   * 确认已阻止等效的独立 MCP 配置。
   * 确认不允许的市场无法提供插件。

   使用注册表已允许的服务器进行测试。 这可确保注册表强制实施不会隐藏缺少的仅插件限制。

5. 等待替换控件对所有受影响的用户生效。 然后，将 **限制 MCP 对注册表服务器的访问** 设置为 **允许所有**，并重复检查。 （可选）如果不再将其用于发现，请清除 **MCP 注册表 URL** 。 这些更改会移除注册中心限制，而不是托管插件限制。 有关策略控制，请参阅 [限制 MCP 服务器对自定义注册表的访问](/zh/copilot/how-tos/administer-copilot/manage-mcp-usage/restrict-based-on-registry)。

保留所需的任何 `allowedMcpServers` 规则和 `deniedMcpServers` 规则。 插件提供的服务器也必须满足这些规则。 仅插件限制还允许托管 MCP 源，并且不排除内置默认服务器。 它们不会强制实施绝对的“仅来自此市场的服务器”规则。

## 将插件设为可选

企业管理的设置只能要求启用或阻止插件。 对于特定于项目的默认值，请使用存储库的 `.github/copilot/settings.json` 文件。 参与者可以在支持的情况下在本地替代这些默认设置，但须遵守受托管策略。 请参阅“[GitHub Copilot CLI 配置目录](/zh/copilot/reference/copilot-cli-reference/cli-config-dir-reference#repository-settings-githubcopilotsettingsjson)”。

## 监控插件使用情况

使用情况指标 API 在企业和组织报告中提供 Copilot CLI 自定义活动。 数组 `totals_by_plugin` 统计与插件关联的技能调用，而不是所有插件活动或安装它的用户数。

每个 `totals_by_*` 数组最多包含五个活动最多的条目。 客户定义的标识符可以归类到 `custom` 或 `other` 下。 这些事件计数并不能衡量准确的采用情况，且条目缺失并不意味着零使用。 不要一起添加插件和技能计数，因为插件交互已包含在技能总计中。

有关字段定义和访问要求，请参阅 [自定义字段](/zh/copilot/reference/copilot-usage-metrics/metrics-api-fields#customization-fields-api-only)。