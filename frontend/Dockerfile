# Node.js公式イメージ (LTS版)
FROM node:lts-alpine

# 作業ディレクトリ
WORKDIR /app

# package.jsonとpackage-lock.jsonをコピー
COPY package*.json ./

# 依存関係のインストール
RUN npm install

# コードのコピー
COPY . .

# ポート公開
EXPOSE 3000

# 開発サーバーの起動コマンド（docker-composeで上書き可能）
CMD ["npm", "run", "dev"]