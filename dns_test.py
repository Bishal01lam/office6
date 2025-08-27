import socket

try:
    ip = socket.gethostbyname("huggingface.co")
    print(f"✅ huggingface.co resolved to: {ip}")
except Exception as e:
    print("❌ DNS resolution failed:", e)
