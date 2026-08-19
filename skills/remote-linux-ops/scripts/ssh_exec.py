#!/usr/bin/env python3
"""remote-linux-ops skill 的单条 SSH 命令执行工具。"""

from __future__ import annotations

import argparse
import getpass
import os
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class CommandResult:
    exit_status: int
    stdout: str
    stderr: str


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="通过 SSH 在用户授权的 Linux 主机上执行单条命令。"
    )
    parser.add_argument("--host", required=True, help="远程主机名或 IP 地址。")
    parser.add_argument("--port", type=int, default=22, help="SSH 端口，默认 22。")
    parser.add_argument("--user", default="root", help="SSH 用户名，默认 root。")
    parser.add_argument("--command", required=True, help="要执行的完整远程命令。")
    parser.add_argument(
        "--classification",
        choices=("query", "mutation"),
        required=True,
        help="命令类型：query=查询，mutation=变更/规避；mutation 需要 --confirmed。",
    )
    parser.add_argument("--purpose", default="", help="执行该命令的简短目的。")
    parser.add_argument(
        "--confirmed",
        action="store_true",
        help="用户明确确认 mutation 命令后必须提供该参数。",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=60,
        help="远程命令超时时间，单位秒，默认 60。",
    )
    parser.add_argument(
        "--connect-timeout",
        type=float,
        default=10,
        help="SSH 连接超时时间，单位秒，默认 10。",
    )
    parser.add_argument(
        "--max-output-bytes",
        type=int,
        default=1_000_000,
        help="stdout 和 stderr 合计最大输出字节数；0 表示不限制。",
    )
    parser.add_argument(
        "--password-env",
        default="REMOTE_LINUX_PASSWORD",
        help="保存 SSH 密码的环境变量名。",
    )
    parser.add_argument(
        "--password-stdin",
        action="store_true",
        help="从标准输入读取一行密码，而不是交互提示或读取环境变量。",
    )
    parser.add_argument("--key-file", help="可选的 SSH 私钥文件。")
    parser.add_argument(
        "--allow-agent",
        action="store_true",
        help="未提供密码时，允许使用 SSH agent 认证。",
    )
    parser.add_argument(
        "--strict-host-key",
        action="store_true",
        help="拒绝未知 host key；默认会接受本次连接看到的 host key。",
    )
    parser.add_argument(
        "--pty",
        action="store_true",
        help="为需要 TTY 的命令申请伪终端。",
    )
    return parser.parse_args()


def require_paramiko():
    try:
        import paramiko  # type: ignore
    except ImportError as exc:
        print(
            "缺少依赖：paramiko。请执行 `python3 -m pip install paramiko` 安装。",
            file=sys.stderr,
        )
        raise SystemExit(2) from exc
    return paramiko


def read_password(args: argparse.Namespace) -> str | None:
    if args.password_stdin:
        password = sys.stdin.readline()
        if not password:
            raise SystemExit("未从标准输入读取到密码。")
        return password.rstrip("\n")

    password = os.environ.get(args.password_env)
    if password:
        return password

    if args.key_file or args.allow_agent:
        return None

    if sys.stdin.isatty():
        return getpass.getpass(f"{args.user}@{args.host} 的密码: ")

    raise SystemExit(
        f"未获得密码。请设置 {args.password_env}，使用 --password-stdin，"
        "或提供 --key-file/--allow-agent。"
    )


def truncate_output(stdout: str, stderr: str, max_bytes: int) -> tuple[str, str]:
    if max_bytes <= 0:
        return stdout, stderr

    stdout_bytes = stdout.encode("utf-8", errors="replace")
    stderr_bytes = stderr.encode("utf-8", errors="replace")
    total = len(stdout_bytes) + len(stderr_bytes)
    if total <= max_bytes:
        return stdout, stderr

    marker = f"\n[输出已截断：省略 {total - max_bytes} 字节]\n"
    stdout_budget = max_bytes * len(stdout_bytes) // max(total, 1)
    stderr_budget = max_bytes - stdout_budget

    trimmed_stdout = stdout_bytes[:stdout_budget].decode("utf-8", errors="replace")
    trimmed_stderr = stderr_bytes[:stderr_budget].decode("utf-8", errors="replace")
    return trimmed_stdout + marker, trimmed_stderr + marker


def execute(args: argparse.Namespace) -> CommandResult:
    paramiko = require_paramiko()
    password = read_password(args)

    client = paramiko.SSHClient()
    if args.strict_host_key:
        client.set_missing_host_key_policy(paramiko.RejectPolicy())
    else:
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    client.connect(
        hostname=args.host,
        port=args.port,
        username=args.user,
        password=password,
        key_filename=args.key_file,
        timeout=args.connect_timeout,
        banner_timeout=args.connect_timeout,
        auth_timeout=args.connect_timeout,
        look_for_keys=not password and not args.key_file,
        allow_agent=args.allow_agent,
    )

    try:
        _stdin, stdout, stderr = client.exec_command(
            args.command,
            timeout=args.timeout,
            get_pty=args.pty,
        )
        out_text = stdout.read().decode("utf-8", errors="replace")
        err_text = stderr.read().decode("utf-8", errors="replace")
        exit_status = stdout.channel.recv_exit_status()
    finally:
        client.close()

    out_text, err_text = truncate_output(out_text, err_text, args.max_output_bytes)
    return CommandResult(exit_status=exit_status, stdout=out_text, stderr=err_text)


def main() -> int:
    args = parse_args()
    if args.classification == "mutation" and not args.confirmed:
        print(
            "拒绝执行未确认的 mutation 命令。"
            "请先向用户展示完整命令，并等待明确确认后再加 --confirmed 执行。",
            file=sys.stderr,
        )
        return 64

    print("[remote-linux-ops]")
    print(f"目标: {args.user}@{args.host}:{args.port}")
    print(f"命令类型: {args.classification}")
    if args.purpose:
        print(f"目的: {args.purpose}")
    print(f"命令: {args.command}")
    print()

    try:
        result = execute(args)
    except Exception as exc:  # 连接或执行失败时，把传输层错误直接暴露给操作者。
        print(f"SSH 执行失败: {exc}", file=sys.stderr)
        return 1

    if result.stdout:
        print("----- stdout -----")
        print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")
    if result.stderr:
        print("----- stderr -----", file=sys.stderr)
        print(result.stderr, end="" if result.stderr.endswith("\n") else "\n", file=sys.stderr)
    print(f"----- 退出状态: {result.exit_status} -----")
    return result.exit_status if 0 <= result.exit_status <= 125 else 1


if __name__ == "__main__":
    raise SystemExit(main())
