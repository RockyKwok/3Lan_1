# 🔧 Vercel 部署问题修复指南

## ❌ 您遇到的三个问题

### 问题 1：WARNING - builds 配置已废弃

```
WARN! Due to `builds` existing in your configuration file,
the Build and Development Settings defined in your Project
Settings will not apply.
```

**原因**：Vercel 已废弃 `builds` 配置，改用零配置方式。

**解决方案**：删除 `builds` 部分，使用新的配置格式。

---

### 问题 2：uv sync 错误

```
Error: Failed to run "uv sync --active --no-dev --link-mode copy
--locked --no-editable": Command failed
```

**原因**：Vercel 仍然尝试使用 uv 安装依赖。

**解决方案**：创建最小化的依赖文件，确保使用 pip。

---

### 问题 3：cairo 依赖缺失

```
../cairo/meson.build:31:12: ERROR: Dependency "cairo" not found
```

**原因**：requirements.txt 中包含需要系统依赖的包（如 opencv-python、PyGObject 等），Vercel 环境不支持。

**解决方案**：使用最小化的依赖文件，只包含翻译功能必需的包。

---

## ✅ 已为您自动修复

### 修复 1：更新 vercel.json

**删除废弃的 `builds` 配置**：

```json
{
  "version": 2,
  "buildCommand": "pip install -r requirements.vercel.txt",
  "devCommand": "python src/main.py -m http",
  "installCommand": "pip install -r requirements.vercel.txt",
  "framework": "python",
  "outputDirectory": ".",
  "functions": {
    "src/main.py": {
      "runtime": "python3.10"
    }
  }
}
```

**关键变化**：
- ❌ 删除 `builds` 配置（已废弃）
- ✅ 使用 `buildCommand` 和 `installCommand`
- ✅ 指定使用 `requirements.vercel.txt`
- ✅ 明确指定 Python 3.10 运行时

---

### 修复 2：创建 requirements.vercel.txt

**最小化依赖，只包含必需的包**：

```txt
# 核心 Agent 框架
langgraph>=1.0.0
langchain>=1.0.0
langchain-openai>=1.0.0
langchain-core>=1.0.0

# HTTP 服务
fastapi>=0.68.0
uvicorn>=0.15.0

# 网络请求
requests>=2.25.0

# 环境变量
python-dotenv>=1.0.0

# Coze SDK
coze-coding-dev-sdk>=0.5.0
coze-coding-utils>=0.2.0
coze-workload-identity>=0.1.0

# OpenAI
openai>=2.0.0
```

**排除的包**（避免系统依赖）：
- ❌ opencv-python（需要 libopencv）
- ❌ PyGObject（需要 GTK）
- ❌ lxml（需要 libxml2）
- ❌ 其他非必需的包

---

### 修复 3：创建 .vercelignore

**排除不必要的文件**：

```gitignore
__pycache__/
*.py[cod]
venv/
.env
docs/
scripts/
tests/
requirements.txt  # 使用 requirements.vercel.txt
```

---

## 🚀 重新部署步骤

### 步骤 1：提交修复

```bash
# 查看修改的文件
git status

# 提交所有更改
git add .
git commit -m "fix: 修复 Vercel 部署问题

- 更新 vercel.json（删除废弃的 builds 配置）
- 创建 requirements.vercel.txt（最小化依赖）
- 添加 .vercelignore（排除不必要的文件）"
```

### 步骤 2：推送到 Git

```bash
git push
```

### 步骤 3：重新部署

Vercel 会自动检测到更改并重新部署。

---

## 📊 问题对应关系

| 问题 | 根本原因 | 解决方案 | 状态 |
|------|---------|---------|------|
| 1. builds 警告 | 配置已废弃 | 删除 builds 部分 | ✅ 已修复 |
| 2. uv 错误 | Vercel 使用 uv | 强制使用 pip | ✅ 已修复 |
| 3. cairo 缺失 | 系统依赖不支持 | 使用最小化依赖 | ✅ 已修复 |

---

## 🔍 如果修复后仍有问题

### 检查 1：环境变量配置

确保在 Vercel 项目设置中配置了环境变量：

```
COZE_WORKSPACE_PATH=/tmp
COZE_WORKLOAD_IDENTITY_API_KEY=your_api_key
COZE_INTEGRATION_MODEL_BASE_URL=your_base_url
```

**配置步骤**：
1. 进入 Vercel 项目
2. Settings → Environment Variables
3. 添加上述环境变量

### 检查 2：日志查看

部署失败后，查看详细日志：

1. 进入 Vercel 控制台
2. 点击失败的部署
3. 查看 "Build Log"
4. 寻找具体的错误信息

### 检查 3：本地测试

在本地测试最小化依赖是否足够：

```bash
# 使用 Vercel 依赖安装
pip install -r requirements.vercel.txt

# 测试启动
python src/main.py -m http
```

---

## 🎯 推荐方案：使用 Docker

如果 Vercel 仍然无法部署，推荐使用 Docker 方式：

### 方案 A：Railway（推荐）

```bash
# Railway 原生支持 Docker
# 直接推送代码，Railway 会使用 Dockerfile 构建
```

### 方案 B：Render

```bash
# Render 支持 Docker
# 部署时选择 Docker 类型
```

### 方案 C：自己的服务器

```bash
# 使用 docker-compose
docker-compose up -d
```

---

## 📚 相关文档

- [Vercel Python 配置](https://vercel.com/docs/concepts/functions/serverless-functions/runtimes/python)
- [Vercel 环境变量](https://vercel.com/docs/projects/environment-variables)
- [Dockerfile](./Dockerfile) - Docker 部署配置
- [requirements.vercel.txt](./requirements.vercel.txt) - Vercel 专用依赖

---

## ✅ 验证部署成功

部署成功后：

1. **访问您的 Vercel URL**
2. **测试翻译功能**
3. **检查日志**（如果有错误）

### 访问路径

```
https://your-project.vercel.app/assets/translator_proxy.html
```

---

## 🎉 总结

### 已完成的修复

- ✅ 更新 vercel.json（删除废弃配置）
- ✅ 创建 requirements.vercel.txt（最小化依赖）
- ✅ 添加 .vercelignore（排除不必要文件）

### 您需要做的

- ✅ 配置环境变量（API Key 等）
- ✅ 提交代码并推送到 Git
- ✅ 等待 Vercel 重新部署

---

## ❓ 还需要帮助？

如果按照上述步骤修复后仍然失败，请提供：

1. **Vercel 部署日志**（完整截图或复制）
2. **环境变量配置**（是否正确设置）
3. **本地测试结果**（是否可以正常运行）

我会帮您进一步排查问题！🔧
