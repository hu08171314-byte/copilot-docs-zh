# 通过 Azure 平台进行 GitHub Copilot 计费

了解连接到 Azure 订阅后，GitHub Copilot 的按使用量计费如何运作，包括计费周期、开票和使用情况跟踪。

可以将Azure订阅连接到组织或企业帐户，并通过 Azure 支付 Copilot 费用。

Copilot 计费遵循与通过Azure计费的其他 GitHub 产品相同的规则，包括计费周期、发票和使用情况报告。 有关详细信息，请参阅 [通过Azure订阅计费](/zh/billing/reference/azure-billing)。

## Copilot 特定用法

* Copilot 许可证使用情况按 **活动席位数**进行度量。
* 如果您的企业超出了所含的AI credits配额，则任何额外用量的费用均已包含在内。
* 使用情况数据每天发送到Azure。
* 日历月的费用显示在下个月开始时Azure发票上。

若要连接Azure订阅，请参阅 [连接 Azure 订阅](/zh/billing/how-tos/set-up-payment/connect-azure-sub)。

## Copilot激活故障排除

如果企业已连接到 Azure 订阅，但“**启用**”按钮处于禁用状态，或者你看到“GitHub Copilot 当前无法用于通过 Azure 计费的帐户”，则企业可能无法进行自助启用。 此警告并不总是意味着对于 Copilot 不支持 Azure 计费。

请勿仅根据此警告断开 Azure 或切换为直接GitHub计费。 联系[GitHub 支持](https://support.github.com)，以便他们可以查看你的帐户，并在你同时保留 Azure 计费的情况下帮助激活。