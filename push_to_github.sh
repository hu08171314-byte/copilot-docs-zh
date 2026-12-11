#!/usr/bin/env bash
# 一键推送 583 篇 Copilot 官方中文文档到 GitHub
# 用法：
#   GITHUB_TOKEN="你的token" bash push_to_github.sh
# Token 只从环境变量读取，不会写入脚本或提交到仓库。

set -euo pipefail

TOKEN="${GITHUB_TOKEN:-}"
if [ -z "$TOKEN" ]; then
  echo "错误：请设置环境变量 GITHUB_TOKEN"
  echo '示例：GITHUB_TOKEN="ghp_xxx" bash push_to_github.sh'
  exit 1
fi

OWNER="hu08171314-byte"
REPO="copilot-docs-zh"
DIR="$(cd "$(dirname "$0")" && pwd)"

cd "$DIR"

# 初始化 git（若尚未初始化）
if [ ! -d .git ]; then
  git init
fi
git config user.name "WorkBuddy"
git config user.email "workbuddy@local"

# 设置带凭据的远程地址（token 不落到 .git/config 以外的明文文件）
git remote remove origin 2>/dev/null || true
git remote add origin "https://${TOKEN}@github.com/${OWNER}/${REPO}.git"

git add -A
if git diff --cached --quiet; then
  echo "没有新的变更需要提交"
else
  git commit -m "推送 583 篇 GitHub Copilot 官方中文文档（官方中文站存档，CC BY 4.0）"
fi

git branch -M main
# 远端仅有建仓库时生成的占位 README/LICENSE，本地正式版覆盖之，故用 --force
git push -u origin main --force

echo "推送完成：https://github.com/${OWNER}/${REPO}"
echo "提醒：推送成功后请到 GitHub 设置页撤销该 Token。"
