#!/bin/bash
set -e

echo "🔧 Docker Network 恒久対応を実行します..."

# daemon.json を作成
sudo mkdir -p /etc/docker

cat << 'DAEMON_EOF' | sudo tee /etc/docker/daemon.json > /dev/null
{
  "bip": "172.31.0.1/16",
  "default-address-pools": [
    {
      "base": "172.31.0.0/16",
      "size": 24
    }
  ],
  "fixed-cidr": "172.31.0.0/24",
  "log-driver": "json-file",
  "log-opts": {
    "max-size": "10m",
    "max-file": "3"
  }
}
DAEMON_EOF

echo "🔄 Docker を再起動します..."
sudo systemctl stop docker || true
sudo ip link set docker0 down 2>/dev/null || true
sudo ip link delete docker0 2>/dev/null || true
sudo systemctl start docker

echo "⏳ 5 秒待機..."
sleep 5

echo "✅ Docker bridge 設定:"
docker network inspect bridge | grep -A2 "IPAM"

echo ""
echo "🎉 完了。以下で Gitea 接続を確認してください:"
echo "  ping -c 4 zjp-cms-git03.zuiko.co.jp"
echo "  curl -I http://zjp-cms-git03.zuiko.co.jp:3000/"
