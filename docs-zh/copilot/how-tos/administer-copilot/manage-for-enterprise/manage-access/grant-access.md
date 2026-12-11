# 为您的企业用户提供 GitHub Copilot

为整个组织启用 Copilot 或直接向特定用户授予访问权限。

## 先决条件

确认企业使用的是哪种Copilot计划或计费模式。 有关企业选项的比较，请参阅 [GitHub Copilot计划](/zh/copilot/get-started/plans#organization-and-enterprise-plans)。

在分配席位之前，请配置策略、预算和网络要求。 请参阅“[为你的企业设置 GitHub Copilot](/zh/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-enterprise)”。

## 用于分配的选项 GitHub Copilot

无论计费模型如何，用户都必须获得分配的 Copilot 席位。

可用的分配方法取决于企业的计划或计费模型。

## 直接分配席位

通过 Copilot 访问或 Copilot Business，企业所有者可以直接将席位分配给单个成员或企业团队。 通过 Copilot 访问，还可以将席位分配给组织的所有成员。 有关在分配之前组织成员的指导，请参阅 [在企业中组织工作的最佳做法](/zh/enterprise-cloud@latest/admin/concepts/enterprise-best-practices/organize-work)。

将席位分配给企业团队时，每个成员都会收到一个席位。 用户被添加到团队后会立即获得访问权限。 当他们被移除时，其席位将被取消分配，但可以继续使用 Copilot，直到计费周期结束。 如果使用 Enterprise Managed Users，则可以将团队与标识提供者（IdP）组同步，并管理来自 IdP 的许可。

### 先决条件

* **设置企业分配用户的策略**，以定义设置为“让组织决定”的策略对于直接分配的用户默认是启用还是禁用。 请参阅“[管理企业中 GitHub Copilot 的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies#defining-policies-for-your-enterprise)”。
* 如果要将席位分配给企业中尚未加入的用户，请先邀请用户（个人帐户）或从您的 IdP 预配这些用户（Enterprise Managed Users）。 对于个人帐户，请参阅 [将用户添加到您的企业中](/zh/enterprise-cloud@latest/admin/managing-accounts-and-repositories/managing-users-in-your-enterprise/add-users)。
* 如果要将席位分配给企业团队，请先创建团队。 请参阅“[创建企业团队](/zh/enterprise-cloud@latest/admin/managing-accounts-and-repositories/managing-users-in-your-enterprise/create-enterprise-teams)”。

### 分配座位

拥有Copilot访问权限时，没有GitHub Enterprise Cloud许可证的成员可按每月Copilot Standalone的价格获得$10 USD。 在确认任务之前查看访问费用。

1. 导航到您的企业。 例如，从 GitHub.com 上的 [公司](https://github.com/settings/enterprises?ref_product=ghec\&ref_type=engagement\&ref_style=text) 页面。

2. 在页面顶部，单击“ **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-credit-card" aria-label="credit-card" role="img"><path d="M10.75 9a.75.75 0 0 0 0 1.5h1.5a.75.75 0 0 0 0-1.5h-1.5Z"></path><path d="M0 3.75C0 2.784.784 2 1.75 2h12.5c.966 0 1.75.784 1.75 1.75v8.5A1.75 1.75 0 0 1 14.25 14H1.75A1.75 1.75 0 0 1 0 12.25ZM14.5 6.5h-13v5.75c0 .138.112.25.25.25h12.5a.25.25 0 0 0 .25-.25Zm0-2.75a.25.25 0 0 0-.25-.25H1.75a.25.25 0 0 0-.25.25V5h13Z"></path></svg> 计费”和“许可**”。

3. 在左侧边栏中，单击“Licensing”\*\*\*\*。

4. 为您的计费模型启用席位管理：

   * 具有Copilot访问权限时，单击“\*\*\*\* 访问”部分中的“Copilot”。
   * 在Copilot Business中，单击“Copilot”旁边的“**管理**”。

5. 开始任务：

   * 拥有 Copilot 访问权限后，在“**所有成员**”选项卡上，单击“**分配访问权限**”。
   * 使用 Copilot Business，单击“**所有成员**”或“**企业 Teams**”选项卡，然后单击“**分配许可证**”。

6. 选择收件人并确认分配：

   * 拥有 Copilot 访问权限后，搜索并选择成员，然后单击“**审阅访问权限**”。 查看所选成员、任何 Copilot Standalone 费用和每月访问总成本。 使用情况按用量计量并单独计费。 若要确认，请单击“ **分配访问权限**”。
   * 使用 Copilot Business，搜索用户或团队，然后单击“ **添加许可证**”。

此外 Copilot Business，还可以通过禁用组织的访问权限来阻止组织所有者分配许可证。 请参阅“[为企业中的组织禁用 Copilot](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-access/disable-for-organizations)”。

## 为组织启用 Copilot

Copilot Enterprise或者Copilot Business，企业所有者可以为组织启用访问权限，以便组织所有者可以为其成员分配席位。

如果您的企业有Copilot Enterprise计划，则可以为Copilot Enterprise或Copilot Business分配许可证。

1. 导航到您的企业。 例如，从 GitHub.com 上的 [公司](https://github.com/settings/enterprises?ref_product=ghec\&ref_type=engagement\&ref_style=text) 页面。

2. 在页面顶部，单击“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-credit-card" aria-label="credit-card" role="img"><path d="M10.75 9a.75.75 0 0 0 0 1.5h1.5a.75.75 0 0 0 0-1.5h-1.5Z"></path><path d="M0 3.75C0 2.784.784 2 1.75 2h12.5c.966 0 1.75.784 1.75 1.75v8.5A1.75 1.75 0 0 1 14.25 14H1.75A1.75 1.75 0 0 1 0 12.25ZM14.5 6.5h-13v5.75c0 .138.112.25.25.25h12.5a.25.25 0 0 0 .25-.25Zm0-2.75a.25.25 0 0 0-.25-.25H1.75a.25.25 0 0 0-.25.25V5h13Z"></path></svg> Billing and licensing”\*\*\*\*。

3. 在“计费和许可”边栏中，单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-law" aria-label="law" role="img"><path d="M8.75.75V2h.985c.304 0 .603.08.867.231l1.29.736c.038.022.08.033.124.033h2.234a.75.75 0 0 1 0 1.5h-.427l2.111 4.692a.75.75 0 0 1-.154.838l-.53-.53.529.531-.001.002-.002.002-.006.006-.006.005-.01.01-.045.04c-.21.176-.441.327-.686.45C14.556 10.78 13.88 11 13 11a4.498 4.498 0 0 1-2.023-.454 3.544 3.544 0 0 1-.686-.45l-.045-.04-.016-.015-.006-.006-.004-.004v-.001a.75.75 0 0 1-.154-.838L12.178 4.5h-.162c-.305 0-.604-.079-.868-.231l-1.29-.736a.245.245 0 0 0-.124-.033H8.75V13h2.5a.75.75 0 0 1 0 1.5h-6.5a.75.75 0 0 1 0-1.5h2.5V3.5h-.984a.245.245 0 0 0-.124.033l-1.289.737c-.265.15-.564.23-.869.23h-.162l2.112 4.692a.75.75 0 0 1-.154.838l-.53-.53.529.531-.001.002-.002.002-.006.006-.016.015-.045.04c-.21.176-.441.327-.686.45C4.556 10.78 3.88 11 3 11a4.498 4.498 0 0 1-2.023-.454 3.544 3.544 0 0 1-.686-.45l-.045-.04-.016-.015-.006-.006-.004-.004v-.001a.75.75 0 0 1-.154-.838L2.178 4.5H1.75a.75.75 0 0 1 0-1.5h2.234a.249.249 0 0 0 .125-.033l1.288-.737c.265-.15.564-.23.869-.23h.984V.75a.75.75 0 0 1 1.5 0Zm2.945 8.477c.285.135.718.273 1.305.273s1.02-.138 1.305-.273L13 6.327Zm-10 0c.285.135.718.273 1.305.273s1.02-.138 1.305-.273L3 6.327Z"></path></svg> 许可**。

4. 在“Copilot”部分中，单击“ **管理**”。

5. 在“组织访问”旁边，选择是为所有组织启用 Copilot 还是允许特定组织。

   ![“组织访问”部分的屏幕截图，其中突出显示了下拉菜单。](/assets/images/help/copilot/organization-access-menu.png)

6. 如果选择“**允许特定组织**”：
   1\.
   \*\* <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-organization" aria-label="organization" role="img"><path d="M1.75 16A1.75 1.75 0 0 1 0 14.25V1.75C0 .784.784 0 1.75 0h8.5C11.216 0 12 .784 12 1.75v12.5c0 .085-.006.168-.018.25h2.268a.25.25 0 0 0 .25-.25V8.285a.25.25 0 0 0-.111-.208l-1.055-.703a.749.749 0 1 1 .832-1.248l1.055.703c.487.325.779.871.779 1.456v5.965A1.75 1.75 0 0 1 14.25 16h-3.5a.766.766 0 0 1-.197-.026c-.099.017-.2.026-.303.026h-3a.75.75 0 0 1-.75-.75V14h-1v1.25a.75.75 0 0 1-.75.75Zm-.25-1.75c0 .138.112.25.25.25H4v-1.25a.75.75 0 0 1 .75-.75h2.5a.75.75 0 0 1 .75.75v1.25h2.25a.25.25 0 0 0 .25-.25V1.75a.25.25 0 0 0-.25-.25h-8.5a.25.25 0 0 0-.25.25ZM3.75 6h.5a.75.75 0 0 1 0 1.5h-.5a.75.75 0 0 1 0-1.5ZM3 3.75A.75.75 0 0 1 3.75 3h.5a.75.75 0 0 1 0 1.5h-.5A.75.75 0 0 1 3 3.75Zm4 3A.75.75 0 0 1 7.75 6h.5a.75.75 0 0 1 0 1.5h-.5A.75.75 0 0 1 7 6.75ZM7.75 3h.5a.75.75 0 0 1 0 1.5h-.5a.75.75 0 0 1 0-1.5ZM3 9.75A.75.75 0 0 1 3.75 9h.5a.75.75 0 0 1 0 1.5h-.5A.75.75 0 0 1 3 9.75ZM7.75 9h.5a.75.75 0 0 1 0 1.5h-.5a.75.75 0 0 1 0-1.5Z"></path></svg>
   \*\*单击“组织”选项卡。
   1. 找到要为其启用 Copilot的组织。
   2. 在组织名称的右侧，选择 **Copilot** 下拉菜单。
      * 如果您的企业有Copilot Business套餐，请单击“**已启用**”。
      * 如果企业具有 Copilot Enterprise 计划，请单击 **Copilot：Enterprise** 或 **Copilot：Business** 将特定Copilot计划分配给组织。

为企业中的组织启用 Copilot 后，组织的所有者可以向组织的部分或所有成员授予访问权限。 请参阅“[为组织成员授予对GitHub Copilot的访问权限](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-access/grant-access)”。

## 删除成员席位

拥有 Copilot 访问权限时，成员级 **移除访问权限** 操作会移除成员的席位许可，包括继承自默认设置、企业团队或组织设置的分配。 无需从这些团队或组织中删除该成员。 该成员仍然可以使用 Copilot，直至计费周期结束。

1. 导航到您的企业。 例如，从 GitHub.com 上的 [公司](https://github.com/settings/enterprises?ref_product=ghec\&ref_type=engagement\&ref_style=text) 页面。
2. 在页面顶部，单击“ **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-credit-card" aria-label="credit-card" role="img"><path d="M10.75 9a.75.75 0 0 0 0 1.5h1.5a.75.75 0 0 0 0-1.5h-1.5Z"></path><path d="M0 3.75C0 2.784.784 2 1.75 2h12.5c.966 0 1.75.784 1.75 1.75v8.5A1.75 1.75 0 0 1 14.25 14H1.75A1.75 1.75 0 0 1 0 12.25ZM14.5 6.5h-13v5.75c0 .138.112.25.25.25h12.5a.25.25 0 0 0 .25-.25Zm0-2.75a.25.25 0 0 0-.25-.25H1.75a.25.25 0 0 0-.25.25V5h13Z"></path></svg> 计费”和“许可**”。
3. 在左侧边栏中，单击“Licensing”\*\*\*\*。
4. 在“Copilot 访问”部分中，单击“ **管理**”。
5. 在“ **所有成员** ”选项卡上，找到要删除其席位的成员。
6. 对于该成员，请使用 **移除访问权限**。

有关计费和访问影响，请参阅 [对 GitHub Copilot 许可证进行更改](/zh/copilot/reference/copilot-billing/license-changes#copilot-access)。

## 后续步骤

分配访问权限后，请让开发人员使用其企业提供的许可证的帐户登录。 请参阅“[在 IDE 中使用GitHub Copilot快速入门](/zh/copilot/get-started/quickstart-for-using-github-copilot-in-your-ide)”。

> [!TIP]
> 若要在整个企业中规划策略、防护措施和功能推出，请参阅 [在企业中采用GitHub Copilot](/zh/copilot/get-started/enterprise-ai-governance)。