# 市场学（market-learn）

给自己用的交易基础学习站。按九课顺序学，每课固定路径：要掌握什么 → 概念 → 图上验证 → 常见误判 → 练习。

界面是深色金融终端与现代学习产品的结合：炭黑画布、定制图标、绿涨红跌的教学配图。正文、配图和练习题已经写全。部署到自己的服务器放在后面，这一步先保证本地能跑。

## 本地启动

需要 Node.js 20 或以上，以及 npm。

```bash
npm install
cp .env.example .env   # 可选，本地开发可以不填
npm run dev
```

浏览器打开 [http://localhost:3000](http://localhost:3000)。

常用命令：

```bash
npm run lint
npm run typecheck
npm run build
npm run preview
```

## 环境变量

复制 `.env.example` 为 `.env`。密钥只放环境变量，不要提交到仓库。

| 变量 | 说明 |
| --- | --- |
| `RESEND_API_KEY` | 可选。Resend 的 API Key，用于发送登录验证码邮件。 |
| `RESEND_FROM` | 可选。发件人，例如 `Market Learn <learn@example.com>`。需要已在 Resend 验证的域名。 |
| `SESSION_SECRET` | 可选。用于哈希验证码。不填时会在 `.data/session-secret` 自动生成一份本地密钥。 |
| `DATABASE_PATH` | 可选。SQLite 文件路径，默认 `.data/market-learn.db`。 |

当前还没有域名和 Resend 密钥。本地开发不填这两项即可：验证码会打印到运行 `npm run dev` 的终端，也可以打开 [http://localhost:3000/dev/otp](http://localhost:3000/dev/otp) 查看。这个页面只在开发模式可用。

## 学习和进度

- 不登录也能完整看完全部课程并做练习。
- 未登录时，进度保存在浏览器 `localStorage`。
- 登录方式是邮箱验证码（6 位），没有密码，也没有第三方登录。
- 登录后会把本机进度和服务器进度合并，之后跨设备同步。

## 技术栈

- Nuxt 4（Vue + Nitro 全栈）+ TypeScript + Nuxt UI + Tailwind CSS 4
- SQLite（`better-sqlite3`），数据在 `.data/`，已加入 `.gitignore`
- 界面为深色金融终端 + 学习产品风格（见 `design-system/market-learn/MASTER.md`），配图统一绿涨红跌
- 教学配图在 `public/figures/`，课纲正文在 `shared/lessons/`

## 说明

这是基础认知学习材料，不保证收益，不构成交易建议。生产环境部署到自己的服务器会另做。
