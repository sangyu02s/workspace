---
name: remote-k8s-ops
description: 规范 AI 助手执行 Kubernetes kubectl 查询、常见运维场景流程和经确认的变更操作，适用于 Claude Code / opencode。
metadata:
  language: "zh-CN"
  compatibility: "Claude Code, OpenCode"
  target_tools: "claude-code, opencode"
  related_skills: "remote-linux-ops"
---

# 远程 Kubernetes 运维

当用户要求 AI 助手执行 Kubernetes 相关查询、日志查看、资源巡检、发布状态检查、网络/配置/存储检查，或按用户给定命令执行 `kubectl` 操作时，使用本 skill。

本 skill 只关注 Kubernetes 命令本身、命令风险分类、常见场景流程和结果分析。不重复实现 SSH、密码、远程命令执行能力。需要到远程 Linux 环境执行 `kubectl` 时，优先复用 `remote-linux-ops` skill 的远程执行能力。

## 核心规则

- 主要使用 `kubectl`。用户明确要求时，才扩展到 Helm、crictl、ctr 或云厂商 CLI。
- 每次执行命令前，必须先告诉用户：
  - 执行位置：本地 kubeconfig 环境，或远程 Linux 主机
  - 集群 context、namespace、资源名；未知项写“未知”并先用查询命令确认
  - 操作目的
  - 将执行的完整命令
  - 命令类型：`query`（查询）或 `mutation`（变更/规避）
- 查询类命令在说明后可以直接执行，不需要额外询问。
- 变更/规避类命令必须等待用户明确确认后才能执行。
- 用户给出任意 `kubectl` 命令时，不要盲目执行；先按 [references/command-policy.md](references/command-policy.md) 分类，再按对应规则执行。
- 如果命令既包含查询又包含变更，按 `mutation` 处理。
- namespace 未明确时，优先通过 `kubectl get ns`、`kubectl config view --minify` 或用户上下文确认，不要随意假设业务 namespace。
- 日志、事件和 YAML 输出可能很大，优先加范围限制，例如 `--tail=200`、`--since=30m`、`--sort-by=.lastTimestamp`、`-o wide` 或具体资源名。
- 本 skill 不要求对 Kubernetes 输出做敏感信息脱敏；但查询 Secret 内容时，应先确认用户确实需要内容本身，而不是只需要 key 列表或引用关系。

## 执行策略

如果当前机器已经有可用 kubeconfig，可以直接执行 `kubectl`，仍需遵守本 skill 的说明和确认规则。

如果需要登录远程 Linux 环境执行 `kubectl`，复用 `remote-linux-ops` 的 `ssh_exec.py`：

```bash
python3 /path/to/remote-linux-ops/scripts/ssh_exec.py \
  --host 10.0.0.12 \
  --user root \
  --classification query \
  --purpose "查询 app 命名空间下 Pod 状态" \
  --command "kubectl get pods -n app -o wide"
```

确认后的变更命令示例：

```bash
python3 /path/to/remote-linux-ops/scripts/ssh_exec.py \
  --host 10.0.0.12 \
  --user root \
  --classification mutation \
  --confirmed \
  --purpose "重启 app Deployment 以触发 Pod 重建" \
  --command "kubectl rollout restart deployment/app -n app"
```

如果 `remote-linux-ops` 未安装，可以使用当前工具的 shell/ssh 能力执行，但仍必须遵守本 skill 的命令说明和 mutation 确认规则。

## 参考文档

- 命令分类、`kubectl exec`、`apply/delete/patch/scale` 等风险边界：阅读 [references/command-policy.md](references/command-policy.md)。
- 常见场景流程，包括资源总览、Pod 日志、发布检查、Service/Ingress、配置存储、资源调度、容器内诊断、规避操作：阅读 [references/common-scenarios.md](references/common-scenarios.md)。
- Claude Code / opencode 的放置位置、与 `remote-linux-ops` 的组合方式：阅读 [references/claude-opencode-usage.md](references/claude-opencode-usage.md)。

## 回报结果

执行后向用户简要说明：

- 执行了哪些命令
- 关键输出或异常证据
- 当前结论或资源状态
- 建议的下一步查询
- 可选规避/变更动作，以及是否需要用户确认
