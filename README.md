# GitHub Copilot 官方文档中文版（存档）

本项目是 [GitHub Copilot 官方文档](https://docs.github.com/zh/copilot) **简体中文版**的 Markdown 存档副本，由 GitHub 官方翻译并维护，此处仅作离线阅读与备份用途。

## 数据来源

- 官方站点：<https://docs.github.com/zh/copilot>
- 抓取方式：官方提供的 LLM 友好 Markdown 端点 `https://docs.github.com/zh/<路径>.md`
- 文章路径清单来源：`github/docs` 仓库 `content/copilot/**/*.md`
- 抓取日期：2026-12-11

## 许可证与署名

原始文档版权归 GitHub, Inc. 所有，采用 [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) 许可。

- 原文仓库：<https://github.com/github/docs>（LICENSE: CC BY 4.0）
- 本项目为**未修改的转载存档**，未对正文做翻译或改写。
- 中文译文由 GitHub 官方提供，未作修改。
- 保留原始版权与许可声明，参见 [`LICENSE`](./LICENSE)。

根据 CC BY 4.0 要求：转载须署名原作者、提供许可证链接、并说明是否作了修改。本项目即以此方式满足署名义务。

## 免责声明

- 本仓库是**非官方**存档，与 GitHub, Inc. 无关联，未获其背书。
- 文档内容可能随官方更新而过时；如需最新信息，请访问 <https://docs.github.com/zh/copilot>。
- "GitHub"、"GitHub Copilot" 及相关标识为 GitHub, Inc. 的商标，此处仅用于指明文档来源。

## 目录结构

```
docs-zh/copilot/          官方中文文档正文（按官方目录组织）
  get-started/            入门
  concepts/               概念
  how-tos/                操作指南
  reference/              参考
  tutorials/              教程
  responsible-use/        负责任使用
  copilot-on-ghes/        GitHub Enterprise Server 上的 Copilot
copilot_paths.json        文章路径清单
fetch_zh_docs.py          抓取脚本（可重跑以更新）
fetch_failures.json       抓取失败清单（如有）
```

## 更新

重新抓取最新官方中文文档：

```bash
python fetch_zh_docs.py
```

脚本支持断点续传：已成功抓取的文件会跳过。
