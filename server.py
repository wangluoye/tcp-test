#!/usr/bin/env python3
"""TCP 回显服务器（测试用）"""
import socket
import argparse
import threading


def handle_client(conn: socket.socket, addr):
    print(f"[连接] 客户端 {addr} 已接入")
    try:
        while True:
            data = conn.recv(4096)
            if not data:
                break
            text = data.decode("utf-8", errors="replace")
            print(f"[收到] {addr}: {text}")
            # 原样回显
            conn.sendall(data)
    except ConnectionError as e:
        print(f"[异常] {addr}: {e}")
    finally:
        conn.close()
        print(f"[断开] 客户端 {addr} 已断开")


def main():
    parser = argparse.ArgumentParser(description="TCP 回显服务器")
    parser.add_argument("--host", default="0.0.0.0", help="监听地址，默认 0.0.0.0")
    parser.add_argument("--port", type=int, default=9000, help="监听端口，默认 9000")
    args = parser.parse_args()

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((args.host, args.port))
    server.listen(5)
    print(f"[启动] TCP 服务器监听 {args.host}:{args.port}，Ctrl+C 退出")

    try:
        while True:
            conn, addr = server.accept()
            threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()
    except KeyboardInterrupt:
        print("\n[退出] 服务器关闭")
    finally:
        server.close()


if __name__ == "__main__":
    main()
