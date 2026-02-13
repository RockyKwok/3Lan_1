# 多语言翻译助手 - 使用说明

## 功能介绍

这是一个基于 Web 的多语言翻译助手，支持中文、英文、俄语之间的双向互译。

### 主要功能
- ✅ **多语言支持**：支持中文、英文、俄语之间的互译
- ✅ **单词和句子翻译**：可以翻译单个单词或完整句子
- ✅ **实用例句**：为每个翻译提供 1-3 个实用例句
- ✅ **双输出显示**：同时显示两种目标语言的翻译结果
- ✅ **美观界面**：简洁现代的 UI 设计

## 快速开始

### 1. 启动服务

服务已经在后台运行（端口 5000）。

如果需要重新启动服务：

```bash
cd /workspace/projects
bash scripts/local_run.sh -m http
```

### 2. 访问翻译界面

在浏览器中打开 HTML 文件：

```bash
# 方式1：直接打开文件
open assets/translator.html  # macOS
xdg-open assets/translator.html  # Linux
start assets/translator.html  # Windows

# 方式2：使用本地 HTTP 服务器
cd /workspace/projects
python -m http.server 8000
```

然后在浏览器中访问：`http://localhost:8000/assets/translator.html`

### 3. 使用翻译功能

1. **选择源语言**：从下拉菜单中选择输入文本的语言（中文/英文/俄语）
2. **输入文本**：在文本框中输入要翻译的内容
3. **点击翻译**：点击"开始翻译"按钮或按回车键
4. **查看结果**：右侧会显示另外两种语言的翻译结果和例句

## 使用示例

### 示例1：中文翻译

1. 选择源语言：中文
2. 输入：你好，世界
3. 点击翻译

输出结果：
- 英文翻译：Hello, World!
- 俄语翻译：Привет, мир!

### 示例2：英文翻译

1. 选择源语言：英文
2. 输入：Artificial Intelligence
3. 点击翻译

输出结果：
- 中文翻译：人工智能
- 俄语翻译：Искусственный интеллект

### 示例3：俄语翻译

1. 选择源语言：俄语
2. 输入：Доброе утро
3. 点击翻译

输出结果：
- 中文翻译：早上好
- 英文翻译：Good morning

## API 说明

前端通过以下 API 与后端服务通信：

### OpenAI 兼容接口

**端点**：`POST /v1/chat/completions`

**请求体**：
```json
{
  "messages": [
    {
      "role": "user",
      "content": "请将以下中文文本翻译成英文，并提供例句：\n\n你好，世界"
    }
  ],
  "stream": false,
  "session_id": "unique-session-id"
}
```

**响应体**：
```json
{
  "id": "chatcmpl-xxx",
  "object": "chat.completion",
  "created": 1234567890,
  "model": "default",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "## 原文\n你好，世界\n\n## 翻译\nHello, world\n\n## 例句..."
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 0,
    "completion_tokens": 0,
    "total_tokens": 0
  }
}
```

## 技术栈

- **后端**：
  - FastAPI（Web 框架）
  - LangGraph（Agent 框架）
  - 豆包大模型（翻译模型）

- **前端**：
  - HTML5
  - CSS3
  - 原生 JavaScript

## 项目结构

```
/workspace/projects
├── config/
│   └── agent_llm_config.json    # Agent 配置文件
├── assets/
│   └── translator.html           # 翻译前端界面
├── src/
│   ├── agents/
│   │   └── agent.py              # Agent 核心代码
│   ├── storage/                  # 存储和记忆
│   └── main.py                   # FastAPI 服务入口
└── scripts/
    └── local_run.sh              # 服务启动脚本
```

## 常见问题

### Q: 打开 HTML 文件后无法翻译怎么办？
A: 可能的原因和解决方法：

#### 原因1：后端服务未启动
**解决方法**：
```bash
# 检查服务是否运行
curl http://localhost:5000/health

# 如果服务未运行，启动服务
cd /workspace/projects
bash scripts/local_run.sh -m http
```

#### 原因2：直接打开 HTML 文件导致跨域问题
**解决方法**：不要直接双击打开 HTML 文件，而是使用 HTTP 服务器：
```bash
cd /workspace/projects
python -m http.server 8000
```
然后访问：`http://localhost:8000/assets/translator.html`

#### 原因3：浏览器阻止跨域请求
**解决方法**：
- Chrome: 使用 `--disable-web-security` 参数启动浏览器（仅用于测试）
- Firefox: 安装 CORS 允许扩展
- 或者使用支持 CORS 的浏览器

#### 原因4：API 地址配置错误
**解决方法**：
- 打开 `assets/translator.html`
- 查找 `const API_BASE_URL = 'http://localhost:5000';`
- 确保地址正确，如果后端在其他端口，请修改此配置

### Q: 翻译结果不准确怎么办？
A: 翻译质量取决于输入的文本清晰度和上下文。建议：
- 输入完整的句子而不是孤立的单词
- 提供足够的上下文信息
- 检查源语言选择是否正确

### Q: 如何提高翻译速度？
A: 翻译速度取决于网络连接和服务器负载。前端会同时发起两个翻译请求，尽可能快速返回结果。

### Q: 支持其他语言吗？
A: 当前版本仅支持中文、英文、俄语。如需支持更多语言，可以修改 `config/agent_llm_config.json` 中的系统提示词。

## 开发说明

### 修改界面样式

编辑 `assets/translator.html` 中的 CSS 部分。

### 修改翻译逻辑

编辑 `src/agents/agent.py` 中的 Agent 代码和 `config/agent_llm_config.json` 中的系统提示词。

### 添加新功能

1. 在 `src/agents/agent.py` 中添加新的工具
2. 在 `config/agent_llm_config.json` 的 `tools` 字段中注册工具
3. 更新系统提示词以支持新功能

## 联系支持

如有问题或建议，请通过以下方式联系：
- 查看项目日志：`/app/work/logs/bypass/app.log`
- 检查服务状态：`http://localhost:5000/health`
