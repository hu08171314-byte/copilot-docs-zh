# GitHub企业版和Copilot计费发生的变化

比较访问和使用费，以确定企业是否以及何时将企业迁移到新的 Copilot 计费模型。

“Copilot 访问”是符合条件的企业向开发人员提供 Copilot 的新方式。 在此模型中，对于拥有Copilot许可证的用户，无需支付GitHub Enterprise Cloud席位费用。 对于没有该许可证的用户，Copilot Standalone 的费用为每位用户每月 $10 USD。 在这两种情况下，按量计费的用量单独计费。

如果已使用 Copilot Business 或 Copilot Enterprise，则可以保留当前计划。 进行转换是自愿的。

## 比较计费模型

使用 Copilot Enterprise 和 Copilot Business 时，每月座位费用包括一定的使用额度。 使用 Copilot 访问权限时，不包括包含的使用额度。 席位费用取决于每个用户是否拥有 GitHub Enterprise Cloud 许可证：

| 计费模式               | 按用户席位收费                                                                                                                | 包含 AI credits |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------- | ------------- |
| Copilot Business   |                                                                                                                        |               |
| $19 USD 每月         |                                                                                                                        |               |
| 1,900 每个用户每月，共享池   |                                                                                                                        |               |
| Copilot Enterprise |                                                                                                                        |               |
| $39 USD 每月         |                                                                                                                        |               |
| 3,900 每个用户每月，共享池   |                                                                                                                        |               |
| Copilot 访问         | 拥有 GitHub Enterprise Cloud 许可证的用户席位费用为 $0<br><br>$10 USD，对于没有Copilot Standalone许可证的用户，每位用户每月按GitHub Enterprise Cloud计费 | None          |

每个用户的费用 Copilot Standalone 涵盖身份、访问、策略、安全性和管理控制。 对于这两 Copilot 个访问选项，按流量计费的使用量从首次使用开始计费。

Copilot access 提供与 Copilot Enterprise 相同的功能和模型资格，但受管理员策略和支出控制的约束。 有关功能比较，请参阅 [GitHub Copilot计划](/zh/copilot/get-started/plans)。

### 是否可以合并这两个模型？

符合条件的企业可以同时使用这两 Copilot 种访问选项，一些开发人员通过其 GitHub Enterprise Cloud 许可证获得访问权限，而另一些开发人员则使用 Copilot Standalone。

但是，计费模型适用于整个企业。 不能在同一企业中（包括在单个组织中）将Copilot访问权限与Copilot Business或Copilot Enterprise席位合并在一起。

### 仍需要分配 Copilot 席位

使用 Copilot 访问权限时，开发人员不会自动获得对 Copilot 的访问权限。 企业所有者必须将席位分配给 Copilot 单个成员、企业团队或组织。 这也适用于拥有 GitHub Enterprise Cloud 许可证的用户。

## 谁有资格？

Copilot 访问权限将逐步开放。

<!-- expires 2026-12-31 -->

**如果你与某个GitHub或 Microsoft 帐户团队合作：** 从 2026 年 10 月 28 日开始可用。 请与销售团队讨论在此模式下设置新的企业帐户，或将现有企业帐户迁移到此模式。

**如果你管理自己的订阅：** 当前不可用。 我们正在分阶段向自助服务客户开放，并将在未来几周内公布具体日期。 当前订阅不受影响。

<!-- end expires 2026-12-31 -->

Copilot 以下对象也无法访问：

* 位于GitHub Free或GitHub Team上的组织
* 自助服务 GitHub Enterprise Cloud 试用版

进行转换是自愿的。 使用 Copilot Business 或 Copilot Enterprise 的企业不会自动转换。

## 估计您的每月费用

在决定是否转换之前，请使用同一月周期、用户和预期使用情况来比较成本：

1. 在计费记录中查找当前的 Copilot 许可证费用和按流量计费的使用费。 将它们加在一起，以确定您当前的每月成本。
2. 查看 AI 使用情况仪表板或使用情况导出中的总使用情况。 估算在未包含额度的情况下该使用量的成本。 包括当前共享额度涵盖的使用量，而不仅仅是当前的超额收费。 有关模型费率，请参阅 [GitHub Copilot 的模型和定价](/zh/copilot/reference/copilot-billing/models-and-pricing)。
3. 对将接收 Copilot Standalone 的用户进行计数，因为他们没有 GitHub Enterprise Cloud 许可证。 将该数字乘以 $10 USD。 拥有 GitHub Enterprise Cloud 许可证的用户每席位费用为 0 Copilot 美元。
4. 添加估计的按流量计费使用费和 Copilot Standalone 席位费用。 将总计与当前每月成本进行比较。

与帐户团队确认任何特定于帐户的定价和迁移条款。

## 准备自愿过渡

在迁移生效之前：

1. 以成本估算为基准设置支出控制。 将任何计划中的用户数或使用量增长考虑在内。 请参阅“[基于使用情况的计费预算](/zh/copilot/concepts/billing-and-usage/organizations-and-enterprises/budgets)”。
2. 检查企业 AI 控制设置中的**AI credits付费使用**策略。 默认情况下启用它，并且必须保持启用状态，用户才能使用使用额度的功能。
3. 查看防火墙允许列表。 在 GitHub.com 上，访问 Copilot 时使用 Copilot Enterprise 终结点。 这既适用于GitHub Enterprise Cloud，也适用于Copilot Standalone。

   如果允许列表只允许 `*.business.githubcopilot.com`，请添加 `*.enterprise.githubcopilot.com` 以避免中断访问。 请参阅“[管理 GitHub Copilot 对企业网络的访问](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-access/manage-network-access)”。

## 安排自愿过渡

具有 Copilot Business 或 Copilot Enterprise 的现有企业可以在其企业设置中安排过渡：

1. 在企业的 **许可** 页上，选择“**了解你的过渡**”。

2. 查看计费更改和建议的操作。

   > [!IMPORTANT]
   > 较低的座位费用并不意味着总账单更低。 如果没有包含的额度，根据 AI 使用情况，每月总成本可能会增加或减少。

3. 选择转换日期。 它必须是计费周期的第一天。

4. 查看转换详细信息，确认你了解计费影响，然后选择“ **计划转换**”。

当前 Copilot Business 或 Copilot Enterprise 计划将一直保留到计划日期。 在该日期，Copilot 访问权限将取代整个企业范围内的当前方案。 可以先重新安排或取消过渡。

如果企业设置中不提供自助计划，请联系GitHub或 Microsoft 帐户 团队以确认资格并协调过渡。