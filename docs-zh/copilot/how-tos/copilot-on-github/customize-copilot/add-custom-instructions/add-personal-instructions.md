# 为 GitHub Copilot 添加个人自定义说明

自定义 GitHub Copilot Chat 响应以匹配个人首选项。

> [!NOTE] GitHub Copilot Chat in GitHub仅支持个人自定义说明。

可以对多种类型的自定义指令进行分层以调整 GitHub Copilot Chat 响应。 有关概述，请参阅“[GitHub Copilot的自定义说明](/zh/copilot/concepts/prompting-and-context/custom-instructions)”。

## 关于 Copilot Chat 的个人化自定义说明

个人自定义说明适用于网站上的 GitHub 每个对话，因此 Copilot 始终以首选语言、语气和风格做出响应。

可以添加的说明示例：

* `Always respond in Spanish.`
* `Use a helpful, collegial tone. Keep explanations brief, but provide enough context to understand the code.`
* `Always provide examples in TypeScript.`

多种类型的自定义指令可以应用于发送到 Copilot的请求。 个人指令采用最高优先级。 接下来是存储库说明，然后组织说明将优先安排在最后。 但是，向 Copilot提供了所有相关指令集。

尽可能避免提供冲突的指令集。 如果担心响应质量，可以暂时禁用存储库说明。 请参阅“[为GitHub Copilot添加存储库自定义说明](/zh/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions?tool=webui)”。

## 添加个人自定义说明

若要在 GitHub 上添加个人自定义说明：

1. 打开 [Copilot Chat](https://github.com/copilot?ref_product=copilot\&ref_type=engagement\&ref_style=text)。

2. 在左下角，单击个人资料图片。
   \*\* <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-note" aria-label="note" role="img"><path d="M0 3.75C0 2.784.784 2 1.75 2h12.5c.966 0 1.75.784 1.75 1.75v8.5A1.75 1.75 0 0 1 14.25 14H1.75A1.75 1.75 0 0 1 0 12.25Zm1.75-.25a.25.25 0 0 0-.25.25v8.5c0 .138.112.25.25.25h12.5a.25.25 0 0 0 .25-.25v-8.5a.25.25 0 0 0-.25-.25ZM3.5 6.25a.75.75 0 0 1 .75-.75h7a.75.75 0 0 1 0 1.5h-7a.75.75 0 0 1-.75-.75Zm.75 2.25h4a.75.75 0 0 1 0 1.5h-4a.75.75 0 0 1 0-1.5Z"></path></svg>然后单击“个人指令”\*\*。

3. 向文本框添加自然语言说明。

   使用任何格式。 例如，单个文本块、新行上的每个指令或用空白行分隔的说明。

4. （可选）使用模板获取常见说明。 单击 <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-light-bulb" aria-label="The light-bulb icon" role="img"><path d="M8 1.5c-2.363 0-4 1.69-4 3.75 0 .984.424 1.625.984 2.304l.214.253c.223.264.47.556.673.848.284.411.537.896.621 1.49a.75.75 0 0 1-1.484.211c-.04-.282-.163-.547-.37-.847a8.456 8.456 0 0 0-.542-.68c-.084-.1-.173-.205-.268-.32C3.201 7.75 2.5 6.766 2.5 5.25 2.5 2.31 4.863 0 8 0s5.5 2.31 5.5 5.25c0 1.516-.701 2.5-1.328 3.259-.095.115-.184.22-.268.319-.207.245-.383.453-.541.681-.208.3-.33.565-.37.847a.751.751 0 0 1-1.485-.212c.084-.593.337-1.078.621-1.489.203-.292.45-.584.673-.848.075-.088.147-.173.213-.253.561-.679.985-1.32.985-2.304 0-2.06-1.637-3.75-4-3.75ZM5.75 12h4.5a.75.75 0 0 1 0 1.5h-4.5a.75.75 0 0 1 0-1.5ZM6 15.25a.75.75 0 0 1 .75-.75h2.5a.75.75 0 0 1 0 1.5h-2.5a.75.75 0 0 1-.75-.75Z"></path></svg> 并选择模板。

   选择模板时，将显示占位符文本。 将占位符 `{format}` 替换为您自己的首选项。

5. 单击“ **保存**”。

您的指令已激活，并会一直维持激活状态，直到您进行更改或移除。

<div class="border rounded-2 p-3">

是否已成功添加个人自定义指令？

<a href="https://docs.github.io/success-test/yes.html" target="_blank" class="btn btn-outline mt-3 mr-3 no-underline">
<span>是</span></a><a href="https://docs.github.io/success-test/no.html" target="_blank" class="btn btn-outline mt-3 mr-3 no-underline"><span>否</span></a>

</div>

## 延伸阅读

* [自定义说明](/zh/copilot/tutorials/customization-library/custom-instructions) — 精选的示例集合