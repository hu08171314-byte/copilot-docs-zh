# 保护您的仓库

Copilot Chat 可以帮助你保护存储库和代码。

## 配置基本安全功能

### 示例方案

假设你最近为一个新的 Web 应用程序创建了一个仓库，你想要保护它，但不知道从哪里开始。

Copilot Chat 可以指导你配置最重要的安全功能，以确保存储库保持安全。

### 示例提示

```copilot copy prompt
Provide step-by-step instructions on how to enable the following essential security features in my GitHub repository:

* Secret scanning
* Push protection
* Dependabot alerts
* Dependabot security updates
* Branch protection rules, including enforced code reviews before merging

Explain why each feature is important and how it helps secure my repository.
```

### 示例响应

Copilot Chat 提供有关每个安全功能的信息，并说明如何启用该功能。

```markdown
Why it's important:

Secret scanning automatically detects accidentally committed secrets (API keys, credentials, etc.) in your repository.

How it helps:

Leaked secrets can allow attackers to access systems, steal data, or cause other harm. Early detection prevents misuse.

How to Enable:

1. Go to your repository on GitHub.
1. Click on Settings.
1. In the left sidebar, click Code security.
1. Scroll to Secret scanning.
1. Ensure "Secret scanning" and "Push protection" are both enabled.
1. If not, click Enable.
```

## 使用安全策略鼓励安全贡献和最佳做法

### 示例方案

假设你想要公开共享project，并希望制定明确的安全策略，指导用户如何安全地报告存储库中发现的漏洞。

Copilot Chat 可以为存储库编写安全策略。

### 示例提示

```copilot copy prompt
Write a GitHub security policy (SECURITY.md) for my repository. The policy should include:

* A clear description of how users can report security vulnerabilities.
* A response timeline for security issues.
* Guidelines for responsible disclosure.
* Supported versions of the software.

Format it as a well-structured Markdown document.
```

### 示例输出

Copilot Chat
`SECURITY.md`生成可提交到存储库的文件。

```markdown
# Security Policy

Thank you for helping to keep this project and its users secure! This document outlines the security policy and responsible disclosure guidelines for this repository.

## Reporting a Vulnerability

If you discover a security vulnerability, please report it by emailing **security@yourdomain.com** or by using the GitHub [security advisories](https://github.com/octocat/octocat-repo/security/advisories) feature.
**Do not** report security vulnerabilities via public GitHub issues or pull requests.

When reporting a vulnerability, please include as much information as possible to help us understand and reproduce the issue:
- A clear description of the vulnerability.
- Steps to reproduce the issue.
- Any relevant logs, screenshots, or proof-of-concept code.
- Your assessment of the potential impact.

## Response Timeline

We take security issues seriously and will respond according to the following guidelines:
- **Acknowledgment:** We will acknowledge receipt of your report within **3 business days**.
- **Investigation:** We will investigate and assess the report as quickly as possible, usually within **7 business days**.
- **Resolution:** Once a fix is identified, we will work to release a security update promptly. We will coordinate with you as needed, especially if you are the reporter.
- **Disclosure:** We will notify the community of the vulnerability and fix via a GitHub security advisory, and credit the reporter as appropriate.

## Responsible Disclosure Guidelines

To protect users of this project, we ask that you:
- Avoid public disclosure of the vulnerability until it has been investigated and patched.
- Allow us a reasonable amount of time to resolve the issue before any public disclosure.
- Provide relevant details privately (see "Reporting a Vulnerability" above).
- Act in good faith and avoid exploiting the vulnerability beyond what is necessary for your report.

We are committed to working with security researchers and the community to ensure a safe and secure software ecosystem.
```

## 延伸阅读

* [GitHub Copilot的提示工程](/zh/copilot/concepts/prompting-and-context/prompt-engineering)
* [使用 GitHub Copilot 的最佳做法](/zh/copilot/get-started/best-practices)