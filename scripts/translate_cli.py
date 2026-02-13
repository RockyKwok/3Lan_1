#!/usr/bin/env python3
"""
简单的命令行翻译工具
直接调用后端 API，不需要浏览器
"""

import requests
import json
import sys

# API 配置
API_URL = "http://localhost:5000/v1/chat/completions"

def translate(text, source_lang, target_lang):
    """执行翻译"""
    prompt = f"请将以下{source_lang}翻译成{target_lang}，并提供例句：\n\n{text}"
    session_id = f"cli-{int(__import__('time').time() * 1000)}"
    
    try:
        response = requests.post(
            API_URL,
            json={
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "stream": False,
                "session_id": session_id
            },
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get("choices") and len(data["choices"]) > 0:
                return data["choices"][0]["message"]["content"]
            else:
                return "错误：响应格式不正确"
        else:
            return f"错误：HTTP {response.status_code} - {response.text}"
    
    except requests.exceptions.ConnectionError:
        return "错误：无法连接到后端服务，请确保后端正在运行"
    except requests.exceptions.Timeout:
        return "错误：请求超时"
    except Exception as e:
        return f"错误：{str(e)}"

def main():
    """主函数"""
    print("=" * 50)
    print("命令行翻译工具")
    print("=" * 50)
    print()
    
    # 检查后端服务
    try:
        health = requests.get("http://localhost:5000/health", timeout=5)
        if health.status_code == 200:
            print("✓ 后端服务运行正常")
        else:
            print("✗ 后端服务异常")
            print("请先运行：bash scripts/local_run.sh -m http")
            return
    except:
        print("✗ 后端服务未运行")
        print("请先运行：bash scripts/local_run.sh -m http")
        return
    
    print()
    
    # 语言映射
    languages = {
        '1': ('中文', '英文'),
        '2': ('中文', '俄语'),
        '3': ('英文', '中文'),
        '4': ('英文', '俄语'),
        '5': ('俄语', '中文'),
        '6': ('俄语', '英文'),
    }
    
    # 显示菜单
    print("请选择翻译方向：")
    for key, (source, target) in languages.items():
        print(f"  {key}. {source} → {target}")
    print()
    
    choice = input("请输入选项 (1-6): ").strip()
    
    if choice not in languages:
        print("无效的选项")
        return
    
    source_lang, target_lang = languages[choice]
    
    text = input(f"\n请输入要翻译的{source_lang}文本: ").strip()
    
    if not text:
        print("输入不能为空")
        return
    
    print()
    print("-" * 50)
    print(f"原文 ({source_lang}):")
    print(text)
    print()
    
    print(f"正在翻译 ({source_lang} → {target_lang})...")
    result = translate(text, source_lang, target_lang)
    
    print()
    print(f"翻译结果:")
    print(result)
    print()
    print("=" * 50)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n已取消")
        sys.exit(0)
