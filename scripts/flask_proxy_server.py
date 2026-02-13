#!/usr/bin/env python3
"""
基于 Flask 的代理服务器，解决 CORS 问题
"""

import json
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # 启用 CORS

@app.route('/proxy', methods=['POST'])
def proxy():
    """代理请求到后端 API"""
    try:
        data = request.json
        target_url = data.get('url')
        method = data.get('method', 'POST')
        headers = data.get('headers', {})
        body = data.get('body', None)
        
        if not target_url:
            return jsonify({'error': 'Missing url parameter'}), 400
        
        print(f"代理请求: {method} {target_url}")
        
        # 发送请求到后端
        if body:
            if isinstance(body, str):
                response = requests.post(target_url, data=body.encode('utf-8'), headers=headers, timeout=30)
            else:
                response = requests.post(target_url, json=body, headers=headers, timeout=30)
        else:
            response = requests.post(target_url, headers=headers, timeout=30)
        
        print(f"后端响应状态: {response.status_code}")
        
        return jsonify(response.json()), response.status_code
        
    except requests.exceptions.Timeout:
        return jsonify({'error': 'Request timeout'}), 504
    except requests.exceptions.ConnectionError as e:
        return jsonify({'error': f'Connection error: {str(e)}'}), 503
    except Exception as e:
        print(f"代理错误: {str(e)}")
        return jsonify({'error': f'Proxy error: {str(e)}'}), 500

@app.route('/test', methods=['GET'])
def test():
    """测试接口"""
    return jsonify({'status': 'ok', 'message': 'Proxy server is running'})

if __name__ == '__main__':
    import sys
    
    port = 8000
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print(f"无效的端口号: {sys.argv[1]}")
            print("使用默认端口: 8000")
    
    print(f"========================================")
    print(f"Flask 代理服务器已启动")
    print(f"========================================")
    print(f"访问地址: http://localhost:{port}")
    print(f"测试接口: http://localhost:{port}/test")
    print(f"翻译界面: http://localhost:{port}/assets/translator_proxy.html")
    print(f"========================================")
    print(f"按 Ctrl+C 停止服务器")
    print(f"========================================")
    
    app.run(host='0.0.0.0', port=port, debug=False)
