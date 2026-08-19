# Claude Code / opencode 使用说明

本 skill 面向 Claude Code / opencode 的 Agent Skills 目录结构：一个 skill 一个目录，入口文件是 `SKILL.md`，参考资料放在 `references/` 下。

## Claude Code

常见放置方式：

- 项目内：`<project>/.claude/skills/remote-k8s-ops/`
- 全局个人：`~/.claude/skills/remote-k8s-ops/`

复制时保留整个 `remote-k8s-ops` 目录，不要只复制 `SKILL.md`，否则场景流程和命令分类参考不可用。

## opencode

常见放置方式：

- 项目内：`<project>/.opencode/skills/remote-k8s-ops/`
- 全局：`~/.config/opencode/skills/remote-k8s-ops/`
- Claude 兼容位置：`.claude/skills/remote-k8s-ops/` 或 `~/.claude/skills/remote-k8s-ops/`
- agent 兼容位置：`.agents/skills/remote-k8s-ops/` 或 `~/.agents/skills/remote-k8s-ops/`

如果同一个 skill 放在多个位置，应保持内容一致，避免不同会话加载到不同版本。

## 与 remote-linux-ops 组合

本 skill 不提供 SSH 脚本。如果需要到远程 Linux 节点上执行 `kubectl`，同时安装 `remote-linux-ops`，并使用其中的 `scripts/ssh_exec.py` 作为执行层。

组合示例：

```bash
python3 /path/to/remote-linux-ops/scripts/ssh_exec.py \
  --host 10.0.0.12 \
  --user root \
  --classification query \
  --purpose "查看 app 命名空间 Deployment 状态" \
  --command "kubectl get deploy -n app -o wide"
```

Claude Code 中如果可以定位 skill 目录，可使用对应的 skill 目录变量或实际安装路径。opencode 中如果没有目录变量，就使用实际安装路径。

## 权限建议

工具层可以允许查询类 `kubectl` 命令直接执行。以下命令即使工具层允许，也必须由 AI 助手按 skill 规则先等待用户确认：

- `kubectl apply/create/delete/edit/patch/replace`
- `kubectl rollout restart/undo`
- `kubectl scale/set/label/annotate`
- `kubectl cordon/uncordon/drain/taint`
- 会修改容器内文件、进程、缓存、数据库或业务状态的 `kubectl exec`
