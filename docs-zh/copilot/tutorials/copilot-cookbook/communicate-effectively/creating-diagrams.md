# 创建关系图

GitHub Copilot 对话助手 可以帮助你创建图表，以便更好地了解数据并传达见解。

GitHub Copilot Chat on GitHub.com 可以帮助你创建美人鱼图来可视化数据，从而更轻松地理解和传达见解。 可以要求 Copilot Chat 基于数据或代码生成关系图，并为你提供创建这些关系图所需的代码。

## 示例方案

你想要创建甘特图来可视化project的时间线。 可以要求Copilot ChatGitHub.com为甘特图生成美人鱼代码，其中包含有关项目阶段及其工期的特定详细信息。 然后，您就可以在任何支持 Mermaid 语法的 Markdown 文件中使用此代码，例如在 GitHub 上的议题、讨论或拉取请求中。

## 示例提示

```copilot copy prompt
Create a Mermaid Gantt diagram that covers the period August 1st 2025 until January 31st, 2025. Include 5 phases, each taking 6 weeks, and overlapping equally.
```

## 示例响应

> [!NOTE] 以下响应是示例。 Copilot Chat 的回答是不确定的，因此你可能会得到与这里所显示的不同的回答。

Copilot 将提供美人鱼代码来创建流程图。 你可以复制 Copilot Chat 提供的代码，并将其粘贴到 GitHub 上任何支持 Markdown 的地方，例如议题或讨论。

确保在代码块前后使用正确的 Mermaid 语法 ` ```mermaid ` 和 ` ``` `，以便图表正确渲染。

````text
```mermaid
gantt
    title Project Timeline: Aug 2025 - Jan 2026
    dateFormat  YYYY-MM-DD
    axisFormat  %b %d

    section Phase 1
    Phase 1           :a1, 2025-08-01, 42d

    section Phase 2
    Phase 2           :a2, 2025-09-07, 42d

    section Phase 3
    Phase 3           :a3, 2025-10-13, 42d

    section Phase 4
    Phase 4           :a4, 2025-11-18, 42d

    section Phase 5
    Phase 5           :a5, 2025-12-24, 42d
```
````

该 Mermaid 代码将生成如下图表：

![Mermaid 甘特图的渲染截图。](/assets/images/help/copilot/mermaid-gantt-chart-example.png)

## 延伸阅读

* [Mermaid 文档](https://mermaid-js.github.io/mermaid/#/)
* [聊天 Copilot](/zh/copilot/how-tos/copilot-in-your-ide/chat-with-copilot)