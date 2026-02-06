# AI 文档分类归档系统 - Web 版

一个基于 Flask + Claude API 的智能文档分类归档 Web 应用。

## ✨ 功能特性

- 🎯 **单文档分类**：输入文档内容，自动生成分类结果
- 📦 **批量分类**：支持多文件上传，批量处理
- 🏷️ **智能标签**：自动生成 3-8 个语义标签
- 📁 **归档建议**：推荐合理的文件路径和命名
- 📊 **置信度评分**：显示分类结果的可信度
- 🎨 **现代化界面**：渐变色设计，响应式布局
- 🤖 **Agent 路由**：支持多 Agent 系统的路由建议

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 API Key

复制 `.env.example` 为 `.env`，填入你的 Anthropic API Key：

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```
ANTHROPIC_API_KEY=sk-ant-xxxxx
```

### 3. 运行应用

```bash
python app.py
```

应用将在 `http://localhost:5000` 启动。

## 📖 使用说明

### 单文档分类

1. 在"单文档分类"标签页
2. 填写文件标题（可选）
3. 粘贴文档内容或摘要
4. 填写来源（可选）
5. 点击"开始分类"

### 批量分类

1. 切换到"批量分类"标签页
2. 点击上传区域或拖拽文件
3. 支持 TXT、MD、DOC、DOCX 格式
4. 自动批量处理并显示结果

## 🔌 API 接口

### POST /api/classify

单文档分类接口

**请求体：**
```json
{
  "title": "文档标题",
  "content": "文档内容",
  "source": "来源"
}
```

**响应：**
```json
{
  "classification_type": "technical_document",
  "tags": ["AI", "Agent", "Python"],
  "archive_path": "/AI-Projects/Agents/",
  "filename_suggestion": "2026-02-06_AI-Agent_Technical_Doc",
  "summary": "这是一个关于 AI Agent 的技术文档...",
  "confidence": 0.92,
  "routing_hint": "ai_agent_pipeline",
  "timestamp": "2026-02-06T10:30:00"
}
```

### POST /api/batch-classify

批量分类接口

**请求体：**
```json
{
  "documents": [
    {
      "title": "文档1",
      "content": "内容1",
      "source": "来源1"
    },
    {
      "title": "文档2",
      "content": "内容2",
      "source": "来源2"
    }
  ]
}
```

**响应：**
```json
{
  "results": [...],
  "total": 2
}
```

## 🎨 界面预览

- **渐变紫色主题**：现代化的视觉设计
- **响应式布局**：支持桌面和移动设备
- **实时反馈**：加载动画和错误提示
- **标签可视化**：彩色标签展示
- **置信度指示**：高/中/低三级颜色标识

## 🔧 技术栈

- **后端**：Flask 3.0
- **AI 模型**：Claude Sonnet 4
- **前端**：原生 HTML/CSS/JavaScript
- **API 客户端**：Anthropic Python SDK

## 📦 部署建议

### Docker 部署

创建 `Dockerfile`：

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
```

构建并运行：

```bash
docker build -t doc-classifier .
docker run -p 5000:5000 -e ANTHROPIC_API_KEY=your_key doc-classifier
```

### 云平台部署

- **Heroku**：添加 `Procfile`
- **Railway**：直接连接 GitHub 仓库
- **Vercel**：使用 Serverless Functions
- **AWS/GCP/Azure**：使用容器服务

## 🌟 扩展功能建议

- [ ] 用户认证和权限管理
- [ ] 分类历史记录和搜索
- [ ] 导出为 CSV/Excel
- [ ] 向量数据库集成（Milvus/Chroma）
- [ ] 自动文件重命名和移动
- [ ] 多语言支持
- [ ] 自定义分类规则
- [ ] Webhook 通知

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！
