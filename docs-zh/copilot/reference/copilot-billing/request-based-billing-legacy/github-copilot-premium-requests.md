# 基于请求的计费概述（旧版）

了解Copilot中高级请求的工作原理，包括使用情况度量和管理预算。

> [!IMPORTANT] 本文仅适用于现有年度计划中在 2026 年 6 月 1 日之后仍使用旧版基于高级请求计费方式的 Copilot Pro 和 Copilot Pro+ 订阅者。

Copilot使用情况通过许可证和每月使用情况跟踪的组合来衡量。 有关许可证成本在Copilot中的运作方式的详细信息，请参阅 [GitHub Copilot许可证](/zh/billing/concepts/product-billing/github-copilot-licenses)。

## 什么是高级请求？

某些 Copilot 功能使用高级请求。
高级请求可让你访问高级模型和其他 AI 功能。

示例包括：

* 与高级模型一起使用Copilot Chat
* 大型上下文窗口或高级推理模型
* Copilot cloud agent 等功能
* Spark 应用创建

每个产品的高级请求使用情况都归咎于高级请求 SKU：

* **Copilot 高级请求** - 聊天、CLI、代码评审、扩展和空格
* **Spark 高级请求** - Spark 应用创建
* **Copilot cloud agent 高级请求** - Copilot cloud agent 会话

有关哪些模型和功能使用高级请求及其 SKU 属性的详细信息，请参阅 [GitHub Copilot中的请求（旧版）](/zh/copilot/reference/copilot-billing/request-based-billing-legacy/copilot-requests) 。

> [!NOTE]
> 从 2025 年 11 月 1 日开始，针对Spark和Copilot cloud agent的高级请求将在专用 SKU 中进行跟踪。 这为每个 AI 产品提供更好的成本可见性和预算控制。

## 如何衡量高级请求的使用情况

每月跟踪高级请求的使用情况，并基于以下因素。

### 每月津贴

* 每个计划包括每个用户每月固定数量的高级请求。
* 津贴因计划而异。
* 津贴在每月 1 日 00：00：00 UTC 重置。

### 按高级模型排列的使用情况

* 使用高级模型的每个交互都会从您的配额中消耗。
* 某些模型使用 **乘数**，这意味着单个交互可以算作多个高级请求。
* 例如，高级推理模型可能消耗 5× 或 20×标准速率。
* 如果您超出了限额并且已启用超量功能，超出的使用量将按标准费率计费。

### 按 Copilot cloud agent 划分的使用情况

当使用 Copilot cloud agent时（包括任何 Copilot custom agents请求）时，会同时使用 **GitHub Actions 计算** 和 **高级请求**：

* 对于 **GitHub Actions 计算**，所计算的运行器成本将从您帐户每月包含的计算使用量中扣除。 此项包含的额度与其他符合条件的 GitHub Actions 和云沙盒使用情况共用。 请参阅“[GitHub Actions计费](/zh/billing/concepts/product-billing/github-actions#included-compute-usage-and-storage)”。
* **高级请求** 来自与 Copilot 许可证关联的每月津贴。 此津贴与其他功能（例如 Copilot Chat）共享。

每个云代理 **会话** 使用一个高级请求。 当你执行以下操作时，会话开始：

* 指示 Copilot 执行任务。
* 将 Copilot 分配到问题上

如果已用完所有包含的计算额度或所有高级请求，并且\_尚未\_设置计费，则会显示一条消息，说明为何Copilot无法处理该任务。

Copilot cloud agent 使用专用 Copilot cloud agent 高级请求 SKU。 此 SKU 仍使用你每月高级请求的配额，但允许更精细的预算控制和监控。

有关 Copilot cloud agent 和 Copilot custom agents的详细信息，请参阅 [GitHub.com 和 GitHub Mobile 上的GitHub Copilot](/zh/copilot/concepts/copilot-surfaces/copilot-on-github) 和 [自定义代理](/zh/copilot/concepts/customizations/custom-agents)。

## 使用超过你已包含的高级请求数

如果你超出了限额，请为额外的高级请求设定预算或升级到更高的计划。

## 为高级请求付费

额外使用将按为你的 GitHub 帐户配置的付款方式收费。

如果通过 Azure 计费，高级请求使用情况将显示在 Azure 发票上。 请参阅“[连接 Azure 订阅](/zh/billing/how-tos/set-up-payment/connect-azure-sub)”。

## 管理高级请求的预算

可以在个人计费设置中设置预算，以在达到预算的 75%、90%或 100 个% 时接收警报。 设置高级请求预算取决于你需要的详细程度：

* **合并的高级请求预算** - 将所有高级请求合并为单个预算（建议大多数用户使用）
* **单个 SKU 预算** - 为每个 AI 产品设置单独的预算 （Copilot， Spark， Copilot cloud agent）

若要防止付费高级请求超额，同时继续您的年度 Copilot 订阅：

1. 打开计费概述页： [https://github.com/settings/billing](https://github.com/settings/billing?ref_product=github\&ref_type=engagement\&ref_style=text)。

2. 单击“预算和警报”\*\*\*\*。

3. 创建或编辑涵盖所有高级请求 SKU 的组合高级请求预算，或涵盖每个适用高级请求 SKU 的单个 SKU 预算。

4. 将每个预算设置为 **0 美元**，启用 **“达到预算限制时停止使用”**，并保存更改。

这会在包含的每月额度耗尽后阻止额外的付费高级请求，而无需取消您的订阅。

> [!NOTE]
> 删除预算不能替代此配置，并且可能会移除支出限制。

有关配置步骤，请参阅 [设置预算以控制按流量计费的产品的支出](/zh/billing/how-tos/set-up-budgets#managing-budgets-for-your-personal-account)。

## 监视使用情况

* 在 IDE 中、在 Copilot 上的 GitHub 设置中，或通过下载使用报告来跟踪每月使用情况。
* 使用情况报告显示所有高级请求，无论是在限额内还是超出限额，都可用于识别高使用率用户。
* 高级请求分析展示专用 SKU 的使用情况，提供哪种 AI 产品消耗配额的详细见解。

有关监视使用情况的详细信息，请参阅 [监控 GitHub Copilot 的使用情况和权益（旧版）](/zh/copilot/reference/copilot-billing/request-based-billing-legacy/monitor-premium-requests)。