# Claude Code / opencode 使用说明

本 skill 使用 Agent Skills 常见目录形态：一个 skill 对应一个目录，入口文件是 `SKILL.md`，脚本和参考文档放在同一目录下并通过相对路径引用。

## Claude Code

常见放置方式：

- 全局个人 skill：`~/.claude/skills/remote-linux-ops/`
- 项目内 skill：`<project>/.claude/skills/remote-linux-ops/`

把整个 `remote-linux-ops` 目录复制过去，不要只复制 `SKILL.md`，否则 `scripts/ssh_exec.py` 和 `references/` 下的文档不可用。

Claude Code 可在相关请求中自动加载 skill，也可以通过 skill 名称显式调用。若 session 启动时该 skill 目录不存在，新增顶层 skill 后建议重启当前 session，让工具重新发现它。

在 Claude Code 中调用随 skill 打包的脚本时，优先使用 `${CLAUDE_SKILL_DIR}/scripts/ssh_exec.py`，这样不依赖当前工作目录。

## opencode

推荐放置方式：

- 项目内：`<project>/.opencode/skills/remote-linux-ops/`
- 全局：`~/.config/opencode/skills/remote-linux-ops/`

opencode 也支持 Claude 兼容位置，例如 `.claude/skills/remote-linux-ops/` 和 `~/.claude/skills/remote-linux-ops/`。如果同一个 skill 同时放在多个位置，应保持目录内容一致，避免不同会话加载到不同版本。

如果 opencode 会话中没有类似 `${CLAUDE_SKILL_DIR}` 的环境变量，执行脚本时使用 skill 的实际安装目录，或先切换到 `remote-linux-ops` 目录后再运行示例命令。

## 依赖准备

执行 SSH 脚本前，在 Claude Code / opencode 所使用的 shell 环境里安装 Python 依赖：

```bash
python3 -m pip install -r scripts/requirements.txt
```

如果目标环境不能安装 Python 包，可以让 AI 助手改用系统自带 `ssh` 命令执行，但仍必须遵守 `SKILL.md` 中的命令说明和 mutation 确认规则。

## 权限建议

这个 skill 会通过 shell 执行 SSH 连接。为了让规则真正生效，工具层权限建议保持为：

- 查询命令允许执行
- 修改文件、服务、进程、网络、容器、数据库状态的命令需要人工确认

即使 Claude Code / opencode 的全局权限设置允许直接执行 shell 命令，AI 助手仍必须遵守本 skill 中“mutation 先确认”的规则。
