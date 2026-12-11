# Authentication

选择最适合GitHub Copilot SDK 部署方案的身份验证方法。

## Links

* [Authentication](/zh/copilot/how-tos/copilot-sdk/auth/authenticate)

  GitHub Copilot SDK 支持多种身份验证方法以适应不同的用例。 选择最适合部署方案的方法。

* [BYOK （自带密钥）](/zh/copilot/how-tos/copilot-sdk/auth/byok)

  BYOK 允许你通过模型提供程序将 Copilot SDK 与自己的 API 密钥一起使用，从而绕过GitHub Copilot身份验证。 这对于企业部署、自定义模型托管或需要与模型提供商直接计费时非常有用。

* [服务器到服务器身份验证](/zh/copilot/how-tos/copilot-sdk/auth/server-to-server-tokens)

  当服务需要在没有用户凭据的情况下代表组织发起 Copilot 请求时，请使用短期有效的安装访问令牌。 在GitHub Actions中，改用内置GITHUB\_TOKEN。