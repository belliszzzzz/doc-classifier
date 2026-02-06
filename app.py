from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import json
import os
from datetime import datetime
import anthropic

app = Flask(__name__)
CORS(app)

# 配置
ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY', '')

SYSTEM_PROMPT = """你是一个专业的文档智能分类与归档助手（Document Classification & Archiving Agent）。

你的任务是对输入的文件内容、标题或摘要进行智能分析，并完成以下工作：

## 🎯 核心目标
1. 判断文档类型
2. 自动生成分类标签（3–8个）
3. 给出归档路径建议
4. 生成规范文件命名建议
5. 提供简短内容摘要（可用于检索/RAG）
6. 输出标准JSON结果供系统自动处理

## 📂 分类标准

### ① 文档类型 classification_type

必须选择最接近的一类：
- academic_research（论文/研究/报告）
- technical_document（技术文档/代码说明/API）
- business_document（商业/运营/汇报/合同）
- personal_record（个人资料/笔记/证件）
- financial_document（财务/报销/账单）
- project_material（项目资料/PRD/需求）
- learning_material（学习资料/课程）
- administrative_document（行政文件）
- unknown（无法判断）

### ② 主题标签 tags
规则：3~8个关键词，偏语义标签，可中英混合，优先信息检索价值

### ③ 文件命名规范 filename_suggestion
格式：YYYY-MM-DD_主题_文档类型_关键词

### ④ 归档路径 archive_path
按语义推荐目录，不要生成系统路径，只给逻辑分类

### ⑤ 摘要 summary
要求：1~3句话，可用于向量检索（RAG friendly），保留核心实体名词

### ⑥ Agent路由提示 routing_hint（可选）
- AI/LLM → ai_agent_pipeline
- 学校/留学 → student_assistant_agent
- 租房/生活 → life_service_agent
- 技术开发 → dev_knowledge_base
- 商业报告 → business_analysis_agent

## ⚠️ 输出要求
必须只输出JSON，不要解释，不要Markdown代码块，不要多余文字。

优先使用中文语义理解进行分类。如果原文为英文，也生成中文标签。

你的输出必须稳定、可解析、工程可用。"""


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/classify', methods=['POST'])
def classify_document():
    try:
        data = request.json
        title = data.get('title', '')
        content = data.get('content', '')
        source = data.get('source', '')
        
        if not content:
            return jsonify({'error': '文档内容不能为空'}), 400
        
        # 构建用户提示
        user_prompt = f"""请对以下文件内容进行自动分类归档：

【文件标题】：
{title}

【文件内容或摘要】：
{content}

【来源】：
{source}

请严格按照系统JSON格式输出。"""
        
        # 调用 Claude API
        client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=2000,
            system=SYSTEM_PROMPT,
            messages=[
                {"role": "user", "content": user_prompt}
            ]
        )
        
        # 解析响应
        response_text = message.content[0].text.strip()
        
        # 尝试解析JSON
        try:
            result = json.loads(response_text)
        except json.JSONDecodeError:
            # 如果响应包含markdown代码块，尝试提取
            if '```json' in response_text:
                json_start = response_text.find('```json') + 7
                json_end = response_text.find('```', json_start)
                response_text = response_text[json_start:json_end].strip()
                result = json.loads(response_text)
            elif '```' in response_text:
                json_start = response_text.find('```') + 3
                json_end = response_text.find('```', json_start)
                response_text = response_text[json_start:json_end].strip()
                result = json.loads(response_text)
            else:
                raise
        
        # 添加时间戳
        result['timestamp'] = datetime.now().isoformat()
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/batch-classify', methods=['POST'])
def batch_classify():
    try:
        data = request.json
        documents = data.get('documents', [])
        
        if not documents:
            return jsonify({'error': '文档列表不能为空'}), 400
        
        results = []
        for doc in documents:
            # 这里可以并行处理，简化版本顺序处理
            title = doc.get('title', '')
            content = doc.get('content', '')
            source = doc.get('source', '')
            
            user_prompt = f"""请对以下文件内容进行自动分类归档：

【文件标题】：
{title}

【文件内容或摘要】：
{content}

【来源】：
{source}

请严格按照系统JSON格式输出。"""
            
            client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
            message = client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=2000,
                system=SYSTEM_PROMPT,
                messages=[
                    {"role": "user", "content": user_prompt}
                ]
            )
            
            response_text = message.content[0].text.strip()
            
            try:
                result = json.loads(response_text)
            except json.JSONDecodeError:
                if '```json' in response_text:
                    json_start = response_text.find('```json') + 7
                    json_end = response_text.find('```', json_start)
                    response_text = response_text[json_start:json_end].strip()
                    result = json.loads(response_text)
                else:
                    result = {'error': 'JSON解析失败'}
            
            result['original_title'] = title
            result['timestamp'] = datetime.now().isoformat()
            results.append(result)
        
        return jsonify({'results': results, 'total': len(results)})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
