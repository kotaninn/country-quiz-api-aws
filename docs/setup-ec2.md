# EC2版の構築手順

AWSマネジメントコンソールで、次の順に作成しました。

## 1. ネットワーク
1. VPC `handson-vpc`（10.0.0.0/16）を作成し、DNSホスト名を有効化
2. サブネット `handson-public-1a`（10.0.1.0/24）を作成し、パブリックIPの自動割り当てを有効化
3. インターネットゲートウェイ `handson-igw` を作成し、VPCにアタッチ
4. ルートテーブル `handson-public-rt` に 0.0.0.0/0 → IGW のルートを追加し、サブネットに関連付け

> 「パブリックサブネット」という設定項目はなく、IGWへのルートを持つルートテーブルが関連付けられたサブネットをそう呼ぶ。

## 2. セキュリティ
5. セキュリティグループ `handson-web-sg`：インバウンドは HTTP 80 のみ許可（SSH 22 は開けない）
6. IAMロール `handson-ec2-role`：`AmazonSSMManagedInstanceCore` を付与（Session Manager 接続用）

## 3. サーバー
7. EC2 `handson-web`（Amazon Linux 2023、t3.micro、キーペアなし）を起動
8. 「接続」→「SSM セッションマネージャー」で接続

## 4. アプリのデプロイ
```bash
sudo dnf install -y docker
sudo systemctl enable --now docker

mkdir ~/quiz-api && cd ~/quiz-api
# app.py / Dockerfile / requirements.txt を配置（このリポジトリの app/ と同じ内容）

sudo docker build -t quiz-api .
sudo docker run -d --name quiz-api -p 80:8000 --restart always quiz-api
```

ブラウザで `http://<パブリックIP>/quiz` にアクセスして動作を確認。

## 5. 監視
9. SNSトピック `handson-alert` を作成し、メールアドレスをサブスクライブ
10. CloudWatchアラーム `handson-web-cpu-high`（CPUUtilization 平均 > 70%、5分）を作成し、通知先に `handson-alert` を指定
11. `stress-ng` で負荷をかけ、メール通知が届くことを確認

```bash
sudo dnf install -y stress-ng
cd ~   # カレントディレクトリに書き込み権限がないと失敗する
stress-ng --cpu 2 --timeout 600s
```

## 後片付け
- 作業が終わったらEC2を停止する（停止・起動でパブリックIPが変わる）
- NATゲートウェイ・Elastic IPは置いているだけで課金されるため作成しない
