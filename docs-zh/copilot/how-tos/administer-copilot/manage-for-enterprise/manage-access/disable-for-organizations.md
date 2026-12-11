# 为企业中的组织禁用 Copilot

对企业中的部分或所有组织禁用 GitHub Copilot 。

此过程适用于 Copilot Business 和 Copilot Enterprise。 为组织禁用访问权限时，组织所有者无法为其成员分配许可证。 企业所有者仍然可以在企业设置中直接将 Copilot Business 席位分配给用户和团队。

有关座位分配如何与Copilot无障碍访问配合使用，请参阅[组织和企业的 GitHub Copilot 席位和计费周期](/zh/copilot/concepts/billing-and-usage/organizations-and-enterprises/seats-and-billing-cycles#seat-assignment)。

1. 导航到您的企业。 例如，从 GitHub.com 上的 [公司](https://github.com/settings/enterprises?ref_product=ghec\&ref_type=engagement\&ref_style=text) 页面。

2. 在页面顶部，单击“<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-credit-card" aria-label="credit-card" role="img"><path d="M10.75 9a.75.75 0 0 0 0 1.5h1.5a.75.75 0 0 0 0-1.5h-1.5Z"></path><path d="M0 3.75C0 2.784.784 2 1.75 2h12.5c.966 0 1.75.784 1.75 1.75v8.5A1.75 1.75 0 0 1 14.25 14H1.75A1.75 1.75 0 0 1 0 12.25ZM14.5 6.5h-13v5.75c0 .138.112.25.25.25h12.5a.25.25 0 0 0 .25-.25Zm0-2.75a.25.25 0 0 0-.25-.25H1.75a.25.25 0 0 0-.25.25V5h13Z"></path></svg> Billing and licensing”\*\*\*\*。

3. 在“计费和许可”边栏中，单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-law" aria-label="law" role="img"><path d="M8.75.75V2h.985c.304 0 .603.08.867.231l1.29.736c.038.022.08.033.124.033h2.234a.75.75 0 0 1 0 1.5h-.427l2.111 4.692a.75.75 0 0 1-.154.838l-.53-.53.529.531-.001.002-.002.002-.006.006-.006.005-.01.01-.045.04c-.21.176-.441.327-.686.45C14.556 10.78 13.88 11 13 11a4.498 4.498 0 0 1-2.023-.454 3.544 3.544 0 0 1-.686-.45l-.045-.04-.016-.015-.006-.006-.004-.004v-.001a.75.75 0 0 1-.154-.838L12.178 4.5h-.162c-.305 0-.604-.079-.868-.231l-1.29-.736a.245.245 0 0 0-.124-.033H8.75V13h2.5a.75.75 0 0 1 0 1.5h-6.5a.75.75 0 0 1 0-1.5h2.5V3.5h-.984a.245.245 0 0 0-.124.033l-1.289.737c-.265.15-.564.23-.869.23h-.162l2.112 4.692a.75.75 0 0 1-.154.838l-.53-.53.529.531-.001.002-.002.002-.006.006-.016.015-.045.04c-.21.176-.441.327-.686.45C4.556 10.78 3.88 11 3 11a4.498 4.498 0 0 1-2.023-.454 3.544 3.544 0 0 1-.686-.45l-.045-.04-.016-.015-.006-.006-.004-.004v-.001a.75.75 0 0 1-.154-.838L2.178 4.5H1.75a.75.75 0 0 1 0-1.5h2.234a.249.249 0 0 0 .125-.033l1.288-.737c.265-.15.564-.23.869-.23h.984V.75a.75.75 0 0 1 1.5 0Zm2.945 8.477c.285.135.718.273 1.305.273s1.02-.138 1.305-.273L13 6.327Zm-10 0c.285.135.718.273 1.305.273s1.02-.138 1.305-.273L3 6.327Z"></path></svg> 许可**。

4. 在“Copilot”部分中，单击“ **管理**”。

5. 在“组织访问”旁边，选择是为所有组织禁用 Copilot，还是仅允许特定组织使用。

   ![“组织访问”部分的屏幕截图，其中突出显示了下拉菜单。](/assets/images/help/copilot/organization-access-menu.png)

6. 如果选择“**允许特定组织**”：

   1. 单击“ **组织** ”选项卡。
   2. 找到要为其禁用 Copilot的组织。
   3. 在组织名称的右侧，选择 **Copilot** 下拉菜单。
      * 如果您的企业拥有Copilot Business计划，请单击**禁用**。
      * 如果企业有计划 Copilot Enterprise ，请单击“ **删除访问权限**”。

Copilot 一旦被禁用，当前通过该组织授予的许可证将在计费周期结束时被撤销。 如果用户在此期间也从企业收到许可证，则 **不会** 进行双重计费。

## 其他阅读材料

* [GitHub Copilot许可证](/zh/billing/concepts/product-billing/github-copilot-licenses)
* [管理企业中 GitHub Copilot 的策略和功能](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies)