# 个性化设置云端会话

使用 dotfiles 存储库将个人说明、技能和自定义代理带到使用 Copilot in the cloud 的会话中。

## 关于个性化云会话

可以使用 dotfiles 存储库跨存储库为 Copilot in the cloud 提供你首选的说明、可重用技能和专用代理。 你还可以使用个人自定义说明，并将其应用于你在 GitHub.com 和 GitHub Mobile 上进行的每次对话。 这些个人自定义适用于你的会话，而不是为在其中工作的每个人配置存储库。

Dotfiles 个性化仅在 **云沙盒**中有效。 它不适用于运行于 GitHub Actions的会话。

Copilot 使用与 GitHub Codespaces 相同的点文件设置。 可以在个人 **Copilot** > **Cloud** 设置或您的 Codespaces 设置中对其进行配置。 无需创建代码空间即可配合 Copilot 使用 dotfiles。

个人自定义说明适用于你与 Copilot in the cloud 的每个对话，因此 Copilot 始终以你首选的语言、语气和风格做出响应。

可以添加的自定义说明示例：

* `Always respond in Spanish.`
* `Use a helpful, collegial tone. Keep explanations brief, but provide enough context to understand the code.`
* `Always provide examples in TypeScript.`

多种类型的自定义指令可以应用于发送到 Copilot的请求。 个人指令采用最高优先级。 接下来是存储库说明，然后组织说明将优先安排在最后。 但是，向 Copilot提供了所有相关指令集。

尽可能避免提供冲突的指令集。 如果担心响应质量，可以暂时禁用存储库说明。 请参阅“[为GitHub Copilot添加存储库自定义说明](/zh/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions?tool=webui)”。

## 准备 dotfiles 存储库

你的 dotfiles 存储库必须在其根目录中包含 `.copilot` 目录。 如果此目录不存在， Copilot 则不安装存储库的 dotfiles。

将你想要使用的个人自定义添加到此目录。 例如：

```text
.copilot/
  copilot-instructions.md
  skills/
    release-notes/
      SKILL.md
  agents/
    reviewer.agent.md
```

这些文件使用与 GitHub Copilot CLI 的个人自定义相同的格式和主目录中的位置。 使用以下指南编写其内容：

| Customization | dotfiles 存储库中的位置                      | Guidance                                                                                                                                      |
| ------------- | ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| 个人说明信息        | `.copilot/copilot-instructions.md`    | 编写适用于各个存储库的指南，例如首选的编码约定或响应样式。 请参阅“[为 GitHub Copilot CLI 添加自定义说明](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)”。 |
| 个人技能          | `.copilot/skills/SKILL-NAME/SKILL.md` | 使用说明、脚本和资源定义可重复的工作流。 请参阅“[为 GitHub Copilot CLI 添加代理技能](/zh/copilot/how-tos/copilot-cli/customize-copilot/add-skills)”。                        |
| 个人自定义代理       | `.copilot/agents/AGENT-NAME.agent.md` | 定义具有各自说明和工具的专家代理。 请参阅“[为 GitHub Copilot CLI 创建和使用自定义智能体](/zh/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli)”。    |

将 `SKILL-NAME` 和 `AGENT-NAME` 替换为你的技能和代理的描述性名称。 链接指南还介绍了特定于 CLI 的命令，这些命令不是设置 dotfiles 存储库所必需的。

不要将机密或凭据提交到 dotfiles 存储库。

## 为云会话启用 dotfiles

1. 在 GitHub 上创建一个你拥有的 dotfiles 存储库，或使用现有存储库。

2. 在存储库的根目录中添加一个 `.copilot` 目录，其中包含上文所述的你的个人自定义文件。

3. 提交更改并将其推送到存储库。

4. 在个人 GitHub 设置中，在 **Copilot** 下，单击“**云**”。 启用 dotfiles 并选择存储库。

   或者，在[Codespaces你的设置](https://github.com/settings/codespaces?utm_source=personalize-cloud-sessions-codespaces-dotfiles\&utm_medium=docs\&utm_campaign=universe-2026)中配置 dotfiles。 这两个设置页共享相同的所选项，因此更改它也会更改用于代码空间的 dotfiles 存储库。

5. 在云沙盒中启动会话，或恢复现有的云沙盒会话。 可在其中选择环境时，选择 **Cloud**，而不是 **Actions**。 有关详细信息，请参阅“[关于 GitHub Copilot 的云沙盒](/zh/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes)”。

创建或恢复云沙盒后，Copilot 将 dotfiles 存储库的内容复制到沙盒的主文件夹中，使个人自定义项在 `~/.copilot` 下可用。

## 如何应用点文件

如果 dotfiles 存储库包含根 `.copilot` 目录，Copilot 则复制整个存储库的内容，而不仅仅是 `.copilot`。

与 GitHub Codespaces 不同，Copilot 不运行点文件安装脚本，例如 `install.sh` 或 `bootstrap.sh`。 将自定义文件直接包含在存储库中，而不是依赖脚本创建它们。

下次创建或恢复云沙盒时，对 dotfiles 存储库所做的更改将生效。 在沙盒运行期间，不会将其应用到该沙盒。

## 添加个人自定义说明

若要在 GitHub 上为 Copilot in the cloud 添加个人自定义说明：

1. [
   Copilot
   ](https://github.com/copilot?ref_product=copilot\&ref_type=engagement\&ref_style=text\&utm_source=personalize-cloud-sessions-start-session-cta\&utm_medium=docs\&utm_campaign=universe-2026)打开会话。

2. 在左下角菜单中，单击 **<svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-gear" aria-label="The Gear icon" role="img"><path d="M8 0a8.2 8.2 0 0 1 .701.031C9.444.095 9.99.645 10.16 1.29l.288 1.107c.018.066.079.158.212.224.231.114.454.243.668.386.123.082.233.09.299.071l1.103-.303c.644-.176 1.392.021 1.82.63.27.385.506.792.704 1.218.315.675.111 1.422-.364 1.891l-.814.806c-.049.048-.098.147-.088.294.016.257.016.515 0 .772-.01.147.038.246.088.294l.814.806c.475.469.679 1.216.364 1.891a7.977 7.977 0 0 1-.704 1.217c-.428.61-1.176.807-1.82.63l-1.102-.302c-.067-.019-.177-.011-.3.071a5.909 5.909 0 0 1-.668.386c-.133.066-.194.158-.211.224l-.29 1.106c-.168.646-.715 1.196-1.458 1.26a8.006 8.006 0 0 1-1.402 0c-.743-.064-1.289-.614-1.458-1.26l-.289-1.106c-.018-.066-.079-.158-.212-.224a5.738 5.738 0 0 1-.668-.386c-.123-.082-.233-.09-.299-.071l-1.103.303c-.644.176-1.392-.021-1.82-.63a8.12 8.12 0 0 1-.704-1.218c-.315-.675-.111-1.422.363-1.891l.815-.806c.05-.048.098-.147.088-.294a6.214 6.214 0 0 1 0-.772c.01-.147-.038-.246-.088-.294l-.815-.806C.635 6.045.431 5.298.746 4.623a7.92 7.92 0 0 1 .704-1.217c.428-.61 1.176-.807 1.82-.63l1.102.302c.067.019.177.011.3-.071.214-.143.437-.272.668-.386.133-.066.194-.158.211-.224l.29-1.106C6.009.645 6.556.095 7.299.03 7.53.01 7.764 0 8 0Zm-.571 1.525c-.036.003-.108.036-.137.146l-.289 1.105c-.147.561-.549.967-.998 1.189-.173.086-.34.183-.5.29-.417.278-.97.423-1.529.27l-1.103-.303c-.109-.03-.175.016-.195.045-.22.312-.412.644-.573.99-.014.031-.021.11.059.19l.815.806c.411.406.562.957.53 1.456a4.709 4.709 0 0 0 0 .582c.032.499-.119 1.05-.53 1.456l-.815.806c-.081.08-.073.159-.059.19.162.346.353.677.573.989.02.03.085.076.195.046l1.102-.303c.56-.153 1.113-.008 1.53.27.161.107.328.204.501.29.447.222.85.629.997 1.189l.289 1.105c.029.109.101.143.137.146a6.6 6.6 0 0 0 1.142 0c.036-.003.108-.036.137-.146l.289-1.105c.147-.561.549-.967.998-1.189.173-.086.34-.183.5-.29.417-.278.97-.423 1.529-.27l1.103.303c.109.029.175-.016.195-.045.22-.313.411-.644.573-.99.014-.031.021-.11-.059-.19l-.815-.806c-.411-.406-.562-.957-.53-1.456a4.709 4.709 0 0 0 0-.582c-.032-.499.119-1.05.53-1.456l.815-.806c.081-.08.073-.159.059-.19a6.464 6.464 0 0 0-.573-.989c-.02-.03-.085-.076-.195-.046l-1.102.303c-.56.153-1.113.008-1.53-.27a4.44 4.44 0 0 0-.501-.29c-.447-.222-.85-.629-.997-1.189l-.289-1.105c-.029-.11-.101-.143-.137-.146a6.6 6.6 0 0 0-1.142 0ZM11 8a3 3 0 1 1-6 0 3 3 0 0 1 6 0ZM9.5 8a1.5 1.5 0 1 0-3.001.001A1.5 1.5 0 0 0 9.5 8Z"></path></svg>**。

3. 向文本框添加自然语言说明。

   使用任何格式。 例如，单个文本块、新行上的每个指令或用空白行分隔的说明。

4. 单击“ **保存**”。

您的指令已激活，并会一直维持激活状态，直到您进行更改或移除。

有关个人自定义说明示例的特选集合，请参阅 [自定义说明](/zh/copilot/tutorials/customization-library/custom-instructions)。

<div class="border rounded-2 p-3">

是否已成功个性化云会话？

<a href="https://docs.github.io/success-test/yes.html" target="_blank" class="btn btn-outline mt-3 mr-3 no-underline">
<span>是</span></a><a href="https://docs.github.io/success-test/no.html" target="_blank" class="btn btn-outline mt-3 mr-3 no-underline"><span>否</span></a>

</div>