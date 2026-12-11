# 管理组织或企业的云沙盒

确定哪些成员可以使用在云沙盒中运行的 Copilot 功能，并控制云沙盒支出。

## 关于管理云沙盒

云沙盒没有自己的访问设置，你不能单独选择退出云沙盒；它们不能与 Copilot 策略分开退出。
Copilot 会在成员从任何 Copilot 客户端启动云会话时使用云沙盒。 若要管理云沙盒，可以使用 Copilot 策略控制对这些功能的访问，并使用预算控制支出。

有关云沙盒的详细信息，请参阅 [关于 GitHub Copilot 的云沙盒](/zh/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes)。

## 控制谁可以使用云沙盒

如果成员通过你的组织或企业获得Copilot，**Copilot in the cloud** 策略将控制他们是否可以从任何Copilot客户端在由GitHub管理的云环境中运行Copilot代理。 默认情况下，策略处于启用状态。 禁用策略后， Copilot 无法为这些成员创建云沙盒。

* 若要为组织设置策略，请参阅 [在云中管理组织的GitHub Copilot](/zh/copilot/how-tos/administer-copilot/manage-for-organization/manage-copilot-in-the-cloud)。
* 若要为企业设置策略，请参阅 [为企业或组织管理云中的GitHub Copilot](/zh/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-agents/manage-copilot-in-the-cloud)。

## 控制云沙盒支出

若要监视和限制云沙盒支出，请为云沙盒使用情况设置预算。 可以为所有云沙盒使用情况或特定云沙盒 SKU 创建预算。 请参阅“[适用于 GitHub Copilot 的云和本地沙盒的计费](/zh/billing/concepts/product-billing/cloud-and-local-sandboxes#managing-your-budget-for-cloud-sandboxes)”。