---
name: remote-linux-ops
description: 通过 SSH 连接用户授权的 Linux 开发或测试环境，执行环境查询、日志分析，并在用户确认后执行规避或修改环境的命令。
metadata:
  language: "zh-CN"
  compatibility: "Claude Code, OpenCode"
  target_tools: "claude-code, opencode"
---

# 远程 Linux 运维

当用户要求 AI 助手通过 IP/主机名、用户名、密码或 SSH key 连接 Linux 开发/测试环境，并执行环境查询、应用日志分析、问题定位或故障规避操作时，使用本 skill。

本 skill 主要面向 Claude Code / opencode 的 Agent Skills 形态：每个 skill 是一个包含 `SKILL.md` 的目录，脚本和参考文档使用相对路径引用。部署位置和兼容性说明见 [references/claude-opencode-usage.md](references/claude-opencode-usage.md)。

## 操作规则

- 只连接用户明确提供或明确授权的目标主机。
- 每次执行远程命令前，必须先告诉用户：
  - 目标主机和用户名
  - 操作目的
  - 将执行的完整命令
  - 命令类型：`query`（查询）或 `mutation`（变更/规避）
- 查询类命令在说明后可以直接执行，不需要额外询问。
- 任何会改变远程环境状态的命令都属于 `mutation`，必须在用户看到完整命令并明确确认后才能执行。
- 会修改文件、服务、进程、软件包、防火墙/网络、容器、数据库、定时任务的命令，都按 `mutation` 处理。
- 如果一个命令同时包含查询和修改动作，按 `mutation` 处理。
- 查询日志或大输出内容时，优先限制范围，例如使用 `tail`、`journalctl -n`、时间窗口、服务名或容器名过滤。
- 除非用户明确要求交互式操作，否则远程命令应保持非交互式。
- 本 skill 不要求对远程命令输出做敏感信息脱敏；但仍不要回显密码、不要把凭据写入文件、不要把凭据记录到命令日志。

命令分类或准备规避动作时，阅读 [references/command-policy.md](references/command-policy.md)。

## SSH 执行方式

默认使用 [scripts/ssh_exec.py](scripts/ssh_exec.py) 作为单条远程命令的 Python SSH 执行工具。

如果当前工作目录不是 skill 目录，请把示例中的 `scripts/ssh_exec.py` 替换为实际安装路径；在 Claude Code 中可优先使用 `${CLAUDE_SKILL_DIR}/scripts/ssh_exec.py` 定位脚本。

如执行环境缺少依赖，先安装：

```bash
python3 -m pip install -r scripts/requirements.txt
```

查询命令示例：

```bash
python3 scripts/ssh_exec.py \
  --host 10.0.0.12 \
  --user root \
  --classification query \
  --purpose "查看 app 服务最近日志" \
  --command "journalctl -u app -n 200 --no-pager"
```

密码认证优先使用脚本交互式提示，或使用 `REMOTE_LINUX_PASSWORD` 环境变量。只有在调用环境能安全提供标准输入、且不会进入 shell history 时，才使用 `--password-stdin`。

变更/规避命令必须先向用户展示完整命令和影响范围，得到明确确认后才可以加上 `--classification mutation --confirmed` 执行：

```bash
python3 scripts/ssh_exec.py \
  --host 10.0.0.12 \
  --user root \
  --classification mutation \
  --confirmed \
  --purpose "重启 app 服务以规避当前故障" \
  --command "systemctl restart app"
```

## 回报结果

命令执行后，向用户简要说明：

- 查询了什么或修改了什么
- stdout/stderr 中的重要信息
- 失败命令或变更命令的退出状态
- 当前判断，以及下一条建议命令
