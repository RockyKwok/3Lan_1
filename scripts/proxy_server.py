#!/usr/bin/env python3
"""
简单的 HTTP 代理服务器，解决 CORS 问题
自动处理前端请求并转发到后端 API
"""

from http.server import HTTPServer, SimpleHTTPRequestHandler
import urllib.request
import urllib.parse
import json
from urllib.error import URLError

class CORSRequestHandler(SimpleHTTPRequestHandler):
    """自定义请求处理器，添加 CORS 支持"""
    
    def end_headers(self):
        # 添加 CORS 头
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        super().end_headers()
    
    def do_OPTIONS(self):
        # 处理 OPTIONS 预检请求
        self.send_response(200)
        self.end_headers()
    
    def do_POST(self):
        """处理 POST 请求"""
        if self.path == '/proxy':
            # 代理到后端 API
            self.proxy_request()
        else:
            # 普通文件请求
            super().do_POST()
    
    def proxy_request(self):
        """代理请求到后端 API"""
        try:
            # 读取请求体
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length).decode('utf-8')
            
            # 解析请求体获取 URL
            try:
                request_data = json.loads(post_data)
                target_url = request_data.get('url')
                method = request_data.get('method', 'POST')
                headers_data = request_data.get('headers', {})
                body = request_data.get('body', None)
            except json.JSONDecodeError:
                self.send_response(400)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'error': 'Invalid JSON'}).encode('utf-8'))
                return
            
            if not target_url:
                self.send_response(400)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'error': 'Missing url parameter'}).encode('utf-8'))
                return
            
            # 创建请求
            if body:
                req = urllib.request.Request(
                    target_url,
                    data=body.encode('utf-8') if isinstance(body, str) else body,
                    headers=headers_data,
                    method=method
                )
            else:
                req = urllib.request.Request(
                    target_url,
                    headers=headers_data,
                    method=method
                )
            
            # 发送请求
            with urllib.request.urlopen(req) as response:
                response_data = response.read().decode('utf-8')
                response_headers = dict(response.headers)
                
                # 返回响应
                self.send_response(response.status)
                for key, value in response_headers.items():
                    if key.lower() not in ['content-encoding', 'transfer-encoding']:
                        self.send_header(key, value)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(response_data.encode('utf-8'))
                
        except URLError as e:
            self.send_response(502)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                'error': 'Proxy error',
                'message': str(e)
            }).encode('utf-8'))
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                'error': 'Internal error',
                'message': str(e)
            }).encode('utf-8'))


def run_server(port=8000):
    """启动服务器"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, CORSRequestHandler)
    print(f"========================================")
    print(f"代理服务器已启动")
    print(f"========================================")
    print(f"访问地址: http://localhost:{port}")
    print(f"翻译界面: http://localhost:{port}/assets/translator.html")
    print(f"调试版本: http://localhost:{port}/assets/translator_debug.html")
    print(f"========================================")
    print(f"按 Ctrl+C 停止服务器")
    print(f"========================================")
    httpd.serve_forever()


if __name__ == '__main__':
    import sys
    
    port = 8000
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print(f"无效的端口号: {sys.argv[1]}")
            print("使用默认端口: 8000")
    
    try:
        run_server(port)
    except KeyboardInterrupt:
        print("\n\n服务器已停止")
        sys.exit(0)
