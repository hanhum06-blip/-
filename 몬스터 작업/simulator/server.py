#!/usr/bin/env python3
"""Lightweight local & LAN web server for the 3D Raid Boss Simulator."""
import http.server
import os
import socket
import socketserver

PORT = int(os.environ.get("PORT", "8080"))
WEB_DIR = os.path.dirname(os.path.abspath(__file__))


def get_lan_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=WEB_DIR, **kwargs)


if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
        lan_ip = get_lan_ip()
        print("=== RPG + 힐링 통합 레이드 3D 시뮬레이터 웹 서버 ===")
        print(f"로컬 접속: http://localhost:{PORT}")
        print(f"같은 네트워크(LAN) 접속: http://{lan_ip}:{PORT}")
        print("종료하려면 Ctrl+C를 누르세요.")
        httpd.serve_forever()
