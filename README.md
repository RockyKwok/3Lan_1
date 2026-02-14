# 项目结构说明

# 本地运行
## 运行流程
bash scripts/local_run.sh -m flow

## 运行节点
bash scripts/local_run.sh -m node -n node_name

# 启动HTTP服务
bash scripts/http_run.sh -m http -p 5000

# 多语言翻译智能体

## 🌟 功能介绍

这是一个专业的多语言翻译系统，支持中文、英文、俄语之间的双向互译，并提供实用的例句。

### 核心功能
- ✅ **多语言翻译**：中文 ↔ 英文 ↔ 俄语
- ✅ **单词和句子翻译**：支持单个单词和完整句子
- ✅ **实用例句**：每个翻译提供 1-3 个例句
- ✅ **Web 界面**：美观易用的翻译界面

## 🚀 快速开始

### 方式1：使用代理服务器（推荐，解决 CORS 问题）

```bash
# 终端1：启动后端服务
bash scripts/local_run.sh -m http

# 终端2：启动前端代理服务器
bash scripts/start_frontend.sh

# 浏览器访问
# http://localhost:8000/assets/translator_proxy.html
```

### 方式2：直接使用

```bash
# 启动后端服务
bash scripts/local_run.sh -m http

# 启动简单 HTTP 服务器
python3 -m http.server 8000

# 浏览器访问
# http://localhost:8000/assets/translator_proxy.html
```

详细使用说明请查看 [QUICK_START.md](./QUICK_START.md)

## 🌐 在线部署

### Vercel 部署（特别说明）

Vercel 部署需要使用最小化依赖文件。项目已为您配置好：

- ✅ `vercel.json` - Vercel 配置（已修复）
- ✅ `requirements.vercel.txt` - 最小化依赖（避免系统依赖）
- ✅ `.vercelignore` - 排除不必要文件
- ✅ `api/index.py` - Vercel API 入口

**重要提醒**：
1. Vercel 对系统依赖有限制，必须使用 `requirements.vercel.txt`
2. 需要在 Vercel 项目设置中配置环境变量：
   ```
   COZE_WORKSPACE_PATH=/tmp
   COZE_WORKLOAD_IDENTITY_API_KEY=your_api_key
   COZE_INTEGRATION_MODEL_BASE_URL=your_base_url
   ```
3. 详细修复指南请查看 [VERCEL_FIX.md](./VERCEL_FIX.md)
4. Function Runtimes 错误修复请查看 [VERCEL_RUNTIME_FIX.md](./VERCEL_RUNTIME_FIX.md)

**快速部署**：
```bash
git push
# Vercel 会自动检测并部署
```

### 其他平台部署

- ✅ **Railway** - 配置文件：`railway.json` + `.nixpacks.toml`
- ✅ **Render** - 配置文件：`Procfile`
- ✅ **Heroku** - 配置文件：`Procfile`
- ✅ **Docker** - 配置文件：`Dockerfile`（推荐，最稳定）

### 🐛 遇到部署错误？

如果您看到以下错误：
```
Error: Failed to run "uv sync --active --no-dev --link-mode copy --locked --no-editable"
```

请查看 [FIX_UV_ERROR.md](./FIX_UV_ERROR.md) 获取详细的修复方案。

如果是 Vercel 特定问题，请查看 [VERCEL_FIX.md](./VERCEL_FIX.md)。

### 部署文档

- [VERCEL_FIX.md](./VERCEL_FIX.md) - Vercel 专用修复指南
- [FIX_UV_ERROR.md](./FIX_UV_ERROR.md) - uv 错误修复指南
- [NAS_DEPLOYMENT.md](./NAS_DEPLOYMENT.md) - 通用 NAS 部署指南
- [ZSPACE_DEPLOYMENT.md](./ZSPACE_DEPLOYMENT.md) - 极空间 NAS 专用指南

## 📁 项目结构

```
/workspace/projects
├── config/
│   └── agent_llm_config.json    # Agent 配置
├── assets/
│   ├── translator.html          # 原始翻译界面
│   ├── translator_proxy.html    # 使用代理的翻译界面 ⭐推荐
│   ├── translator_debug.html    # 调试版本
│   ├── test.html                # API 测试页面
│   ├── button_test.html         # 按钮测试页面
│   ├── CORS_SOLUTIONS.md        # CORS 问题解决方案
│   ├── TRANSLATOR_USAGE.md      # 使用指南
│   └── TROUBLESHOOTING.md       # 故障排查指南
├── scripts/
│   ├── local_run.sh             # 后端启动脚本
│   ├── start_frontend.sh        # 前端启动脚本 ⭐推荐
│   ├── proxy_server.py          # 代理服务器（解决 CORS）
│   └── diagnose.sh              # 系统诊断工具
├── src/
│   ├── agents/
│   │   └── agent.py             # 翻译 Agent
│   └── main.py                  # FastAPI 服务入口
└── QUICK_START.md               # 快速启动指南 ⭐
```

## 🔧 工具说明

### 诊断工具
```bash
bash scripts/diagnose.sh
```
检查服务状态、API 可用性等。

### 代理服务器
自动解决 CORS 跨域问题，无需配置浏览器。

## 📚 文档

- [QUICK_START.md](./QUICK_START.md) - 快速启动指南
- [assets/CORS_SOLUTIONS.md](./assets/CORS_SOLUTIONS.md) - CORS 问题完整解决方案
- [assets/TRANSLATOR_USAGE.md](./assets/TRANSLATOR_USAGE.md) - 翻译界面使用指南
- [assets/TROUBLESHOOTING.md](./assets/TROUBLESHOOTING.md) - 问题排查指南

## ❓ 常见问题

### Q: 为什么显示 "Failed to fetch"？
A: 这是 CORS 跨域问题。使用代理服务器可以解决：`bash scripts/start_frontend.sh`

### Q: 按钮点击没有反应？
A: 请使用 `translator_proxy.html` 版本，它会自动通过代理服务器处理请求。

### Q: 如何切换翻译语言？
A: 在下拉菜单中选择源语言，输出框会自动显示另外两种语言的翻译。

## 💡 技术栈

- **后端**: FastAPI + LangGraph + 豆包大模型
- **前端**: HTML5 + CSS3 + JavaScript
- **代理**: Python HTTP Server

## 📞 支持

如遇问题，请：
1. 运行诊断工具：`bash scripts/diagnose.sh`
2. 查看浏览器控制台（F12）的错误信息
3. 参考 [TROUBLESHOOTING.md](./assets/TROUBLESHOOTING.md)
