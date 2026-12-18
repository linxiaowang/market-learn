# 市场学（Market Learn）

系统化的个人交易认知、图表训练与 AI 复盘学习站。基于「大卫资本」全套讲义、图集与经典交易著作精髓重构为 **6 大阶段 × 22 节循序渐进课程**，统一采用 **绿涨红跌** 口径，零原生数据库依赖，原生适配 **Vercel** 一键部署（免备案、自动 HTTPS、高速直连 Google Gemini API）。

## 核心特性

- **6 大类 22 节循序渐进课程** + 首页可交互 K 线模拟终端视窗
- **全套 29 张高清矢量 SVG 教学图**（点击放大 Lightbox + 一键让 AI 讲图）
- **三大交互式实战工具**：黄金分割回调/扩展动态测算器、威科夫四阶段交互周期图、以损定仓与盈亏比滑块计算器
- **全站 AI 助教体系**（`markstream-vue` 流式 Markdown 渲染）：
  - 支持 **Google Gemini 原生协议** 与 **OpenAI 兼容协议**
  - 随课上下文 AI 抽屉（宽屏切换、停止生成、粘贴截图）、错题/重点一键深挖、K 线截图四维拆解（`/ai-lab`）、跨阶段 AI 模拟考
- **实用学习模块**：形态与术语速查图鉴（`/cheatsheet`）、全局快速搜索（`⌘K`）、错题本与学习笔记（`/review`，支持 JSON 一键导出/导入备份）

## 本地启动

```bash
npm install
cp .env.example .env   # 填入 GEMINI_API_KEY 或 AI_API_KEY
npm run dev
```

打开 [http://localhost:3000](http://localhost:3000)。

## 一键部署到 Vercel（免备案 + 直连 Gemini）

1. 将仓库推送到 GitHub，打开 [Vercel](https://vercel.com/new) 导入该仓库（Framework 自动识别为 Nuxt，无需修改构建命令）。
2. 在 Vercel 项目的 **Settings → Environment Variables** 中添加以下环境变量：
   - `AI_PROVIDER` = `gemini`
   - `AI_MODEL` = `gemini-3.5-flash-lite`
   - `GEMINI_API_KEY` = `你的 AIza... 密钥`
3. 点击 **Deploy** 部署完成后，在 **Settings → Domains** 绑定 `vega.doggylove.fun`，按 Vercel 提示在域名 DNS 处添加一条 `CNAME` 记录即可自动签发 HTTPS 证书并上线。

或直接使用 CLI 部署：

```bash
npx vercel --prod
```

## 说明

本站点为个人交易认知与复盘学习工具，强调结构失效位、概率期望与仓位风控，不保证收益，不构成投资建议。
