"""
Vercel Serverless Function for Translation Agent
"""
import os
import sys
import json
from http.server import BaseHTTPRequestHandler

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        """处理 GET 请求"""
        if self.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok"}).encode())
            return

        # 其他 GET 请求重定向到首页
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>Translation Agent</title>
        </head>
        <body>
            <h1>Translation Agent is Running!</h1>
            <p>Go to <a href="/assets/translator_proxy.html">Translation Interface</a></p>
        </body>
        </html>
        """
        self.wfile.write(html.encode())

    def do_POST(self):
        """处理 POST 请求 - 翻译 API"""
        if self.path == '/api/chat/completions':
            try:
                # 读取请求体
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length)
                data = json.loads(post_data.decode('utf-8'))

                # 这里调用实际的翻译逻辑
                # 由于 Vercel Serverless 的限制，简化处理
                result = {
                    "message": "Translation endpoint is ready",
                    "data": data
                }

                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(result).encode())

            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({"error": str(e)}).encode())
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found")

    def do_OPTIONS(self):
        """处理 OPTIONS 请求（CORS）"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
