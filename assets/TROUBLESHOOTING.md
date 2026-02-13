# 翻译界面问题排查指南

## 问题：无法显示翻译结果

### 快速诊断步骤

#### 1. 检查后端服务是否运行
```bash
curl http://localhost:5000/health
```
如果返回 `{"status":"ok","message":"Service is running"}`，说明服务正常。

#### 2. 测试 API 接口
```bash
curl -X POST http://localhost:5000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [{"role": "user", "content": "请将中文翻译成英文：你好"}],
    "stream": false,
    "session_id": "test-001"
  }'
```
如果返回翻译结果，说明 API 正常。

#### 3. 检查前端文件
打开 `assets/test.html`，点击"测试翻译"按钮，查看是否能正常返回结果。

### 常见问题及解决方法

#### 问题1：浏览器显示"连接被拒绝"
**原因**：后端服务未启动
**解决**：
```bash
cd /workspace/projects
bash scripts/local_run.sh -m http
```

#### 问题2：浏览器控制台显示"CORS"错误
**原因**：直接打开 HTML 文件导致跨域问题
**解决**：使用 HTTP 服务器
```bash
cd /workspace/projects
python -m http.server 8000
```
然后访问：`http://localhost:8000/assets/translator.html`

#### 问题3：API 地址错误
**原因**：后端服务端口不是 5000
**解决**：
1. 检查后端服务实际端口
2. 编辑 `assets/translator.html`
3. 修改 `const API_BASE_URL = 'http://localhost:5000';` 为正确的地址

#### 问题4：请求超时
**原因**：网络问题或服务负载过高
**解决**：
1. 等待几秒后重试
2. 检查网络连接
3. 查看服务日志：`tail -f /app/work/logs/bypass/app.log`

### 正确使用方式

#### 方式1：使用 HTTP 服务器（推荐）
```bash
# 终端1：启动后端服务
cd /workspace/projects
bash scripts/local_run.sh -m http

# 终端2：启动前端服务器
cd /workspace/projects
python -m http.server 8000
```
然后在浏览器访问：`http://localhost:8000/assets/translator.html`

#### 方式2：配置反向代理（生产环境）
使用 Nginx 或 Apache 配置反向代理，避免跨域问题。

### 开发者调试

#### 打开浏览器开发者工具
1. 按 F12 打开开发者工具
2. 切换到"Console"标签查看错误信息
3. 切换到"Network"标签查看请求详情
4. 检查请求是否成功，响应内容是什么

#### 常见错误信息

| 错误信息 | 原因 | 解决方法 |
|---------|------|---------|
| `Failed to fetch` | 网络错误或服务未启动 | 检查服务是否运行 |
| `CORS policy blocked` | 跨域问题 | 使用 HTTP 服务器 |
| `Connection refused` | 端口错误 | 检查 API_BASE_URL 配置 |
| `timeout` | 请求超时 | 检查网络和服务状态 |

### 联系支持

如果以上方法都无法解决问题，请提供以下信息：
1. 浏览器控制台的错误截图
2. Network 标签中请求和响应的详情
3. 服务日志：`tail -n 50 /app/work/logs/bypass/app.log`
