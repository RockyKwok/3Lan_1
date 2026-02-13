# Windows 用户快速指南

## 🔴 问题：WSL 错误

**错误信息**：
```
WSL (11) ERROR: CreateProcessCommon:559: execvpe(/bin/bash) failed: No such file or directory
```

**原因**：你在 Windows 上尝试运行 Linux 的 bash 脚本。

---

## ✅ 解决方案（Windows 专用）

### 🚀 方法 1：双击运行（最简单）⭐⭐⭐⭐⭐

#### 步骤 1：启动后端
**双击文件**：`scripts\start_backend.bat`

等待显示：`Start HTTP Server, Port: 5000`

#### 步骤 2：使用翻译
**双击文件**：`scripts\快速翻译.bat`

按照提示操作即可！

---

### 🚀 方法 2：命令提示符（推荐）

#### 步骤 1：打开第一个 CMD
```cmd
cd /d C:\workspace\projects
python src\main.py -m http
```

#### 步骤 2：打开第二个 CMD
```cmd
cd /d C:\workspace\projects
python scripts\translate_cli.py
```

#### 步骤 3：按照提示操作
```
请选择翻译方向：
  1. 中文 → 英文
  2. 中文 → 俄语
  ...

请输入选项 (1-6): 1
请输入要翻译的中文文本: 你好，世界
```

---

## 📁 可用的 .bat 文件

| 文件 | 功能 | 使用方式 |
|------|------|---------|
| `快速翻译.bat` | 一键启动翻译 | 双击运行 |
| `start_backend.bat` | 启动后端服务 | 双击运行 |
| `run_translator.bat` | 运行翻译工具 | 双击运行 |
| `check_env.bat` | 检查环境 | 双击运行 |

---

## 🔍 环境检查

**双击运行**：`scripts\check_env.bat`

它会检查：
- ✅ Python 是否安装
- ✅ 项目目录是否正确
- ✅ 后端服务是否运行
- ✅ 必要模块是否安装
- ✅ 网络连接是否正常

---

## ❓ 常见问题

### Q1：双击 .bat 文件没反应？

**解决**：
1. 右键 → 编辑，检查内容
2. 确认 Python 已安装
3. 运行 `check_env.bat` 检查环境

### Q2：显示"找不到 Python"？

**解决**：
1. 下载 Python：https://www.python.org/downloads/
2. 安装时**勾选** "Add Python to PATH"
3. 重启命令提示符

### Q3：提示后端服务未运行？

**解决**：
```cmd
# 终端 1：启动后端
python src\main.py -m http

# 终端 2：使用翻译
python scripts\translate_cli.py
```

需要**两个命令提示符窗口**！

---

## 💡 快速测试

### 测试 1：检查 Python
```cmd
python --version
```

### 测试 2：检查项目
```cmd
dir scripts\translate_cli.py
```

### 测试 3：检查后端
```cmd
curl http://localhost:5000/health
```

### 测试 4：运行翻译
```cmd
python scripts\translate_cli.py
```

---

## 🎯 完整流程（3 分钟）

### 步骤 1：打开第一个 CMD
```cmd
cd /d C:\workspace\projects
python src\main.py -m http
```
**保持这个窗口打开**

### 步骤 2：打开第二个 CMD
```cmd
cd /d C:\workspace\projects
python scripts\translate_cli.py
```

### 步骤 3：开始翻译
```
请选择翻译方向 (1-6): 1
请输入要翻译的中文文本: 你好，世界

==================================================
翻译结果:
Hello, World!
==================================================
```

---

## 📞 需要帮助？

### 运行诊断
```cmd
python scripts\check_env.bat
```

### 查看详细文档
打开文件：`WINDOWS_GUIDE.md`

---

## 🎉 总结

### Windows 用户必读：
1. ✅ 不要运行 `.sh` 脚本（Linux 专用）
2. ✅ 使用 `.bat` 文件（Windows 专用）
3. ✅ 需要两个 CMD 窗口（后端 + 翻译）
4. ✅ 确保 Python 已安装

### 推荐方式：
- **最简单**：双击 `快速翻译.bat`
- **最快速**：`python scripts\translate_cli.py`
- **最稳定**：使用两个 CMD 窗口

---

**Windows 环境下 100% 可用！** 🚀
