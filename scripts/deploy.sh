#!/usr/bin/env bash
set -euo pipefail

SERVER="${DEPLOY_SERVER:-root@47.115.129.201}"
REMOTE_DIR="${DEPLOY_DIR:-/opt/market-learn}"

echo "1/3 本地构建生产产物 (.output)..."
npm run build

echo "2/3 同步 .output 到 ${SERVER}:${REMOTE_DIR}/.output/ ..."
rsync -avz --delete .output/ "${SERVER}:${REMOTE_DIR}/.output/"

echo "3/3 重启远程 market-learn.service 并检查状态..."
ssh "${SERVER}" "systemctl restart market-learn.service && sleep 2 && systemctl is-active market-learn.service"

echo "部署完成！访问：http://vega.doggylove.fun/"
