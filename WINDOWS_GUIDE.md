# Windows 使用指南

## ⚠️ 问题说明

**错误信息**：`WSL ERROR: CreateProcessCommon:559: execvpe(/bin/bash) failed`

**原因**：你在 Windows 环境下运行，但尝试使用 Linux 的 bash 脚本。

---

## ✅ Windows 解决方案

### 方法 1：使用批处理文件（推荐）⭐⭐⭐⭐⭐

#### 启动后端服务

**双击运行**：`scripts\start_backend.bat`

或在命令提示符中：
```cmd
cd /d C:\workspace\projects
scripts\start_backend.bat
```

#### 使用翻译工具

**双击运行**：`scripts\run_translator.bat`

或在命令提示符中：
```cmd
cd /d C:\workspace\projects
scripts\run_translator.bat
```

---

### 方法 2：直接运行 Python（无需脚本）

#### 步骤 1：启动后端

打开**命令提示符（CMD）**或**PowerShell**：

```cmd
cd /d C:\workspace\projects
python src\main.py -m http
```

等待显示：`Start HTTP Server, Port: 5000`

#### 步骤 2：使用翻译（新窗口）

打开**新的命令提示符**：

```cmd
cd /d C:\workspace\projects
python scripts\translate_cli.py
```

然后按照提示：
```
请选择翻译方向：
  1. 中文 → 英文
  2. 中文 → 俄语
  3. 英文 → 中文
  4. 英文 → 俄语
  5. 俄语 → 中文
  6. 俄语 → 英文

请输入选项 (1-6): 1
请输入要翻译的中文文本: 你好，世界
```

---

### 方法 3：使用 PowerShell

#### 启动后端

```powershell
cd C:\workspace\projects
python src\main.py -m http
```

#### 使用翻译（新窗口）

```powershell
cd C:\workspace\projects
python scripts\translate_cli.py
```

---

## 🚀 快速开始（3 步）

### Windows CMD 方式

```cmd
# 步骤 1：打开第一个 CMD 窗口
cd /d C:\workspace\projects
python src\main.py -m http

# 步骤 2：打开第二个 CMD 窗口
cd /d C:\workspace\projects
python scripts\translate_cli.py

# 步骤 3：按照提示操作
# 选择翻译方向 → 输入文本 → 查看结果
```

### 双击运行方式（最简单）

```
1. 双击：scripts\start_backend.bat
2. 等待服务启动
3. 双击：scripts\run_translator.bat
4. 按提示操作
```

---

## 📁 Windows 专用文件

| 文件 | 说明 |
|------|------|
| `scripts\start_backend.bat` | 启动后端服务（双击运行）|
| `scripts\run_translator.bat` | 运行翻译工具（双击运行）|

---

## 🔍 故障排查

### 问题 1：找不到 Python 命令

**错误**：`'python' 不是内部或外部命令`

**解决方法**：

#### 方案 A：使用 python 命令
```cmd
python --version
```

#### 方案 B：使用 py 命令（Windows 启动器）
```cmd
py --version
```

如果 `py` 命令可用，修改 `.bat` 文件中的 `python` 为 `py`。

#### 方案 C：安装 Python
1. 下载：https://www.python.org/downloads/
2. 安装时勾选 "Add Python to PATH"
3. 重启命令提示符

---

### 问题 2：端口 5000 被占用

**错误**：`Address already in use`

**解决方法**：

#### CMD 命令：
```cmd
netstat -ano | findstr :5000
```

找到 PID 后：
```cmd
taskkill /F /PID <PID号>
```

#### PowerShell 命令：
```powershell
netstat -ano | Select-String :5000
```

---

### 问题 3：找不到项目目录

**错误**：`系统找不到指定的路径`

**解决方法**：

确认项目路径是否正确：
```cmd
dir C:\workspace\projects
```

如果路径不同，修改为实际路径：
```cmd
cd /d "你的实际路径"
```

---

## 💡 使用技巧

### 快速启动翻译工具

创建桌面快捷方式：

1. 右键桌面 → 新建 → 快捷方式
2. 输入位置：
   ```
   C:\workspace\projects\scripts\run_translator.bat
   ```
3. 命名："翻译工具"
4. 完成

### 创建一键启动脚本

创建 `start_all.bat`：

```batch
@echo off
start "Backend" cmd /k "cd /d %~dp0 && python src\main.py -m http"
timeout /t 3 /nobreak
start "Translator" cmd /k "cd /d %~dp0 && python scripts\translate_cli.py"
```

双击即可同时启动后端和翻译工具。

---

## 📊 Windows vs Linux 命令对比

| 操作 | Linux/Mac | Windows CMD | Windows PowerShell |
|------|-----------|-------------|-------------------|
| 运行脚本 | `./script.sh` | `script.bat` | `.\script.bat` |
| 进入目录 | `cd /path` | `cd /d C:\path` | `cd C:\path` |
| 检查端口 | `lsof -i :5000` | `netstat -ano \| findstr :5000` | `netstat -ano \| Select-String :5000` |
| 杀进程 | `kill -9 PID` | `taskkill /F /PID PID` | `Stop-Process -Id PID -Force` |

---

## 🎯 完整示例

### Windows CMD 完整流程

```cmd
# 窗口 1：启动后端
Microsoft Windows [版本 10.0.19045.3693]
(c) Microsoft Corporation。保留所有权利。

C:\Users\User>cd /d C:\workspace\projects

C:\workspace\projects>python src\main.py -m http
{"message":"Logging configured..."}
Start HTTP Server, Port: 5000
...（服务运行中）


# 窗口 2：使用翻译
C:\Users\User>cd /d C:\workspace\projects

C:\workspace\projects>python scripts\translate_cli.py
==================================================
命令行翻译工具
==================================================

✓ 后端服务运行正常

请选择翻译方向：
  1. 中文 → 英文
  2. 中文 → 俄语
  3. 英文 → 中文
  4. 英文 → 俄语
  5. 俄语 → 中文
  6. 俄语 → 英文

请输入选项 (1-6): 1

请输入要翻译的中文文本: 你好，世界

--------------------------------------------------
原文 (中文):
你好，世界

正在翻译 (中文 → 英文)...

翻译结果:
## 原文
你好，世界

## 翻译
Hello, World!

## 例句
1. ...
==================================================
```

---

## 📞 需要帮助？

### 检查环境

```cmd
# 检查 Python
python --version

# 检查项目目录
dir C:\workspace\projects

# 检查后端服务
curl http://localhost:5000/health
```

### 常见问题

- **双击 .bat 文件没反应**：右键 → 编辑，检查 Python 路径
- **端口被占用**：关闭其他使用 5000 端口的程序
- **找不到模块**：运行 `python -m pip install flask flask-cors requests`

---

## 🎉 总结

### Windows 用户推荐方式：

1. **最简单**：双击 `scripts\run_translator.bat`
2. **最直接**：`python scripts\translate_cli.py`
3. **最完整**：使用双窗口方式（一个后端，一个翻译）

### 关键点：
- ✅ 不要使用 bash 脚本
- ✅ 使用 .bat 文件或直接运行 Python
- ✅ 在 CMD 或 PowerShell 中运行
- ✅ 确保两个窗口（后端 + 翻译）

---

**Windows 环境下 100% 可用！** 🎉
