# 🚀 云端部署指南

## 方式一：Vercel 部署（推荐）

### 步骤 1：准备 GitHub 仓库

```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/你的用户名/doc-classifier.git
git push -u origin main
```

### 步骤 2：部署到 Vercel

1. 访问 [vercel.com](https://vercel.com)
2. 使用 GitHub 账号登录
3. 点击 "New Project"
4. 导入你的 GitHub 仓库
5. 配置环境变量：
   - 添加 `ANTHROPIC_API_KEY`
   - 值为你的 Anthropic API Key
6. 点击 "Deploy"

### 步骤 3：获取链接

部署完成后，Vercel 会提供一个链接，例如：
```
https://doc-classifier-xxx.vercel.app
```

---

## 方式二：Railway 部署

### 步骤 1：准备代码

确保项目根目录有 `railway.json`

### 步骤 2：部署

1. 访问 [railway.app](https://railway.app)
2. 连接 GitHub 仓库
3. 添加环境变量 `ANTHROPIC_API_KEY`
4. 自动部署

---

## 方式三：Render 部署

1. 访问 [render.com](https://render.com)
2. 创建新的 Web Service
3. 连接 GitHub 仓库
4. 设置：
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python app.py`
5. 添加环境变量
6. 部署

---

## 环境变量配置

所有平台都需要配置：

```
ANTHROPIC_API_KEY=sk-ant-xxxxx
```

获取 API Key：https://console.anthropic.com/

---

## 项目结构（Vercel）

```
project/
├── api/
│   ├── index.py          # Flask API
│   └── requirements.txt  # Python 依赖
├── public/
│   └── index.html        # 前端页面
├── vercel.json           # Vercel 配置
└── DEPLOY.md             # 本文档
```

---

## 常见问题

### Q: 部署后 API 调用失败？
A: 检查环境变量是否正确配置

### Q: 如何更新部署？
A: 推送代码到 GitHub，自动触发重新部署

### Q: 免费额度够用吗？
A: Vercel 免费版足够个人使用

---

## 成功部署后

你将获得一个可以直接访问的链接，例如：
- https://你的项目名.vercel.app

分享这个链接，任何人都可以使用！
