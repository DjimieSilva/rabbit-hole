#!/usr/bin/env python3
"""
THE INFINITE CORRIDOR — Local Server
Serves the site on your local network so any phone can access it.
"""

import http.server
import socketserver
import socket
import os

PORT = 8080

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))
        return s.getsockname()[0]
    except Exception:
        return '127.0.0.1'
    finally:
        s.close()

# Change to the directory containing this script
os.chdir(os.path.dirname(os.path.abspath(__file__)))

ip = get_local_ip()

print()
print("  ╔══════════════════════════════════════════════════╗")
print("  ║         THE INFINITE CORRIDOR                   ║")
print("  ║         Prof. Chen Jiang — 2019–2021            ║")
print("  ╠══════════════════════════════════════════════════╣")
print(f"  ║  Local:    http://localhost:{PORT}               ║")
print(f"  ║  Network:  http://{ip}:{PORT}         ║")
print("  ╠══════════════════════════════════════════════════╣")
print("  ║  Open on any phone on the same WiFi:            ║")
print(f"  ║  → http://{ip}:{PORT}                  ║")
print("  ╠══════════════════════════════════════════════════╣")
print("  ║  Press Ctrl+C to stop                           ║")
print("  ╚══════════════════════════════════════════════════╝")
print()

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        # Only log requests, suppress the "- -" noise
        print(f"  → {self.path}")

with socketserver.TCPServer(("", PORT), QuietHandler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n  [corridor closed]\n")
