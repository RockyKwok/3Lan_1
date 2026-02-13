# 🚀 快速启动指南 - CORS 问题已解决

## ✨ 最简单的方法（3步搞定）

### 步骤 1：启动后端服务
```bash
cd /workspace/projects
bash scripts/local_run.sh -m http
```
等待显示：`Start HTTP Server, Port: 5000`

### 步骤 2：启动前端代理服务器
```bash
cd /workspace/projects
bash scripts/start_frontend.sh
```
等待显示：`代理服务器已启动`

### 步骤 3：打开浏览器
访问：**http://localhost:8000/assets/translator_proxy.html**

---

## 📋 文件说明

### 新创建的文件

| 文件 | 说明 |
|------|------|
| `scripts/proxy_server.py` | 代理服务器（解决 CORS 问题） |
| `scripts/start_frontend.sh` | 前端启动脚本 |
| `assets/translator_proxy.html` | 使用代理的翻译界面 |
| `assets/CORS_SOLUTIONS.md` | CORS 问题完整解决方案 |
| `assets/TRANSLATOR_USAGE.md` | 翻译界面使用指南 |
| `assets/TROUBLESHOOTING.md` | 问题排查指南 |
| `scripts/diagnose.sh` | 系统诊断工具 |

### 之前的文件

| 文件 | 说明 |
|------|------|
| `assets/translator.html` | 原始翻译界面（可能有 CORS 问题） |
| `assets/translator_debug.html` | 调试版本 |
| `assets/test.html` | API 测试页面 |
| `assets/button_test.html` | 按钮测试页面 |

---

## 🎯 问题已解决

### 之前的问题
- ❌ "Failed to fetch" 错误
- ❌ 按钮点击没有反应
- ❌ CORS 跨域请求被阻止

### 现在的解决方案
- ✅ 使用代理服务器自动处理 CORS
- ✅ 按钮正常工作
- ✅ 翻译功能完全可用

---

## 🔧 如何工作

### 传统方式（有 CORS 问题）
```
浏览器 ──X─→ 后端 API (5000)
   ↓
   CORS 错误！
```

### 使用代理（无 CORS 问题）
```
浏览器 → 代理服务器 (8000) → 后端 API (5000)
          (添加CORS头)       (正常响应)
```

---

## 📊 翻译界面功能

### 输入区域
- ✅ 源语言选择（中文/英文/俄语）
- ✅ 多行文本输入
- ✅ 自动高度调整

### 输出区域
- ✅ 同时显示两种语言的翻译
- ✅ 包含原文、翻译、例句
- ✅ 格式化展示

### 交互功能
- ✅ 按钮点击翻译
- ✅ 回车键快捷翻译
- ✅ 加载状态提示

---

## 🎨 界面截图预览

```
┌─────────────────────────────────────┐
│     🌐 多语言翻译助手               │
├─────────────────────────────────────┤
│ 源语言：[中文 ▼]                    │
│ ┌───────────────────────────────┐  │
│ │ 请输入要翻译的文本...         │  │
│ │                              │  │
│ └───────────────────────────────┘  │
│                                     │
│     [开始翻译]                      │
├─────────────────────────────────────┤
│ ┌───────────────┐ ┌───────────────┐ │
│ │ 英文翻译      │ │ 俄语翻译      │ │
│ ├───────────────┤ ├───────────────┤ │
│ │ Hello, World! │ │ Привет, мир!  │ │
│ │               │ │               │ │
│ └───────────────┘ └───────────────┘ │
└─────────────────────────────────────┘
```

---

## 💡 使用技巧

### 快速翻译
1. 选择源语言
2. 输入文本
3. 按 Enter 键快速翻译

### 多种语言互译
- **中文 → 英文**：选择"中文"作为源语言
- **英文 → 中文**：选择"英文"作为源语言
- **中文 → 俄语**：选择"中文"作为源语言，查看俄语翻译

### 查看更多例句
每个翻译结果包含：
- 原文
- 翻译结果
- 1-3 个实用例句
- 语法或使用提示（如有）

---

## 🔍 故障排查

### 1. 如果代理服务器无法启动
```bash
# 检查端口 8000 是否被占用
lsof -i :8000

# 如果被占用，关闭占用进程
kill -9 <PID>

# 或者使用其他端口
python3 scripts/proxy_server.py 8001
```

### 2. 如果后端服务未运行
```bash
# 启动后端
bash scripts/local_run.sh -m http

# 检查状态
curl http://localhost:5000/health
```

### 3. 如果翻译失败
- 打开浏览器控制台（F12）
- 查看错误信息
- 确认后端服务正常运行
- 运行诊断工具：`bash scripts/diagnose.sh`

---

## 📚 相关文档

- [CORS 完整解决方案](./assets/CORS_SOLUTIONS.md)
- [翻译界面使用指南](./assets/TRANSLATOR_USAGE.md)
- [问题排查指南](./assets/TROUBLESHOOTING.md)

---

## 🎉 开始使用

现在你只需要运行两个命令：

```bash
# 终端1
bash scripts/local_run.sh -m http

# 终端2
bash scripts/start_frontend.sh

# 浏览器访问
http://localhost:8000/assets/translator_proxy.html
```

就这么简单！🚀
