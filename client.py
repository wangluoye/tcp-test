#!/usr/bin/env python3
"""TCP 测试客户端：发送指定数量的测试报文并校验回显"""
import socket
import argparse
import time


def main():
    parser = argparse.ArgumentParser(description="TCP 测试客户端")
    parser.add_argument("--host", default="127.0.0.1", help="服务器地址，默认 127.0.0.1")
    parser.add_argument("--port", type=int, default=9000, help="服务器端口，默认 9000")
    parser.add_argument("--count", type=int, default=10, help="发送报文数量，默认 10")
    parser.add_argument("--interval", type=float, default=0.2, help="发送间隔（秒），默认 0.2")
    args = parser.parse_args()

    print(f"[连接] {args.host}:{args.port} ...")
    try:
        sock = socket.create_connection((args.host, args.port), timeout=5)
    except OSError as e:
        print(f"[失败] 无法连接: {e}")
        return

    ok, fail = 0, 0
    try:
        with sock:
            sock.settimeout(5)
            for i in range(1, args.count + 1):
                msg = f"hello-{i:04d}"
                sock.sendall(msg.encode("utf-8"))
                echo = sock.recv(4096).decode("utf-8", errors="replace")
                if echo == msg:
                    ok += 1
                    print(f"[通过] 发送: {msg} | 回显: {echo}")
                else:
                    fail += 1
                    print(f"[失败] 发送: {msg} | 回显: {echo}")
                time.sleep(args.interval)
    except (OSError, KeyboardInterrupt) as e:
        print(f"[中断] {e}")
    finally:
        total = ok + fail
        print(f"[统计] 总计 {total}，通过 {ok}，失败 {fail}")


if __name__ == "__main__":
    main()
