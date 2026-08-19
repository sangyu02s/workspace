# Kubernetes 常见场景流程

本参考用于固定常见 `kubectl` 工作流。执行每条命令前仍要按 `SKILL.md` 说明执行位置、context、namespace、目的、完整命令和命令类型。

## 1. 集群与命名空间总览

适用：用户想了解集群、命名空间、资源分布、当前 context。

推荐流程：

```bash
kubectl config current-context
kubectl get ns
kubectl get nodes -o wide
kubectl get all -n <ns> -o wide
kubectl get events -n <ns> --sort-by=.lastTimestamp
```

输出时重点说明当前 context、节点状态、异常 Pod、近期 Warning 事件。

## 2. 用户指定 kubectl 命令

适用：用户直接给出一条 `kubectl ...` 命令，希望 AI 到环境上执行。

流程：

1. 识别命令是否完整，包括 namespace、context、资源名、输出范围。
2. 按 [command-policy.md](command-policy.md) 分类为 `query` 或 `mutation`。
3. 查询类说明后直接执行。
4. 变更类展示完整命令和影响范围，等待用户确认。
5. 执行后总结 stdout/stderr、退出状态和下一步建议。

如果用户命令缺少 namespace，但上下文无法确定，先执行：

```bash
kubectl get ns
```

不要擅自假设业务 namespace。

## 3. Pod 状态与启动问题

适用：Pod `Pending`、`CrashLoopBackOff`、`ImagePullBackOff`、`ErrImagePull`、`CreateContainerConfigError`、`OOMKilled`、`Evicted`、`Running` 但不健康。

推荐流程：

```bash
kubectl get pod <pod> -n <ns> -o wide
kubectl describe pod <pod> -n <ns>
kubectl logs <pod> -n <ns> --tail=200
kubectl logs <pod> -n <ns> --previous --tail=200
kubectl get events -n <ns> --sort-by=.lastTimestamp
```

多容器 Pod 先查容器名：

```bash
kubectl get pod <pod> -n <ns> -o jsonpath='{.spec.containers[*].name}'
kubectl logs <pod> -n <ns> -c <container> --tail=200
```

常见归因：

- `ImagePullBackOff` / `ErrImagePull`：镜像地址错误、仓库认证失败、镜像不存在、节点无法访问仓库。
- `CrashLoopBackOff`：应用启动异常、配置缺失、依赖不可用、健康检查导致重启。
- `Pending`：节点资源不足、PVC 未绑定、nodeSelector/affinity 不匹配、taint/toleration 不匹配。
- `CreateContainerConfigError`：ConfigMap/Secret/Volume/env 引用错误。
- `OOMKilled`：内存 limit 过小、启动峰值过高、应用内存泄漏。
- `Evicted`：节点磁盘、内存或 ephemeral-storage 压力。

## 4. Pod 日志查询

适用：查询当前日志、上次崩溃日志、多容器日志、Deployment 级日志。

常用命令：

```bash
kubectl logs <pod> -n <ns> --tail=200
kubectl logs <pod> -n <ns> --since=30m
kubectl logs <pod> -n <ns> --previous --tail=200
kubectl logs <pod> -n <ns> -c <container> --tail=200
kubectl logs deploy/<deployment> -n <ns> --tail=200
```

如果用户要求实时日志，说明这是长时间命令，并给出停止条件：

```bash
kubectl logs <pod> -n <ns> -f --tail=100
```

## 5. Workload 与发布状态检查

适用：Deployment/StatefulSet/DaemonSet 发布异常、副本不齐、滚动发布卡住。

推荐流程：

```bash
kubectl get deploy,sts,ds,rs -n <ns> -o wide
kubectl describe deployment <name> -n <ns>
kubectl rollout status deployment/<name> -n <ns>
kubectl rollout history deployment/<name> -n <ns>
kubectl get rs -n <ns> -o wide
kubectl get pods -n <ns> -l <label-selector> -o wide
```

StatefulSet 或 DaemonSet 替换对应资源名：

```bash
kubectl describe statefulset <name> -n <ns>
kubectl describe daemonset <name> -n <ns>
```

变更操作如 `rollout restart`、`rollout undo`、`scale` 必须确认。

## 6. Service / Ingress / Endpoint 访问问题

适用：服务不通、Ingress 502/504、Service 无后端、DNS 异常、Pod 内访问失败。

推荐流程：

```bash
kubectl get svc,ingress,endpoints,endpointslice -n <ns> -o wide
kubectl describe svc <svc> -n <ns>
kubectl describe ingress <ingress> -n <ns>
kubectl get endpoints <svc> -n <ns> -o yaml
kubectl get pods -n <ns> -l <service-selector> -o wide
```

Pod 内只读连通性检查：

```bash
kubectl exec <pod> -n <ns> -- nslookup <service>
kubectl exec <pod> -n <ns> -- curl -v http://<service>:<port>/health
kubectl exec <pod> -n <ns> -- nc -vz <service> <port>
```

重点检查 Service selector 是否能选中 Pod、Endpoints 是否为空、Ingress backend 是否指向正确 Service 和端口。

## 7. ConfigMap / Secret / PVC / Volume 检查

适用：配置缺失、环境变量错误、挂载失败、PVC 未绑定。

推荐流程：

```bash
kubectl get cm,secret,pvc -n <ns>
kubectl describe pvc <pvc> -n <ns>
kubectl get pod <pod> -n <ns> -o yaml
kubectl describe cm <cm> -n <ns>
kubectl describe secret <secret> -n <ns>
```

如果用户明确需要 Secret 内容，可执行 `kubectl get secret <secret> -n <ns> -o yaml` 或 jsonpath 查询；这仍属于查询，但执行前要说明会读取 Secret 内容。

## 8. 资源使用、调度与节点问题

适用：资源不足、Pod Pending、节点压力、调度失败、LimitRange/ResourceQuota 限制。

推荐流程：

```bash
kubectl top pod -n <ns>
kubectl top node
kubectl describe node <node>
kubectl get resourcequota,limitrange -n <ns>
kubectl get pod <pod> -n <ns> -o yaml
kubectl get events -n <ns> --sort-by=.lastTimestamp
```

重点检查 requests/limits、节点 allocatable、taints、nodeSelector、affinity、PVC、ResourceQuota。

## 9. 容器内只读诊断

适用：需要进入 Pod 内查看环境变量、进程、文件列表、端口、健康检查。

只读示例：

```bash
kubectl exec <pod> -n <ns> -- env
kubectl exec <pod> -n <ns> -- ps aux
kubectl exec <pod> -n <ns> -- ls -lah /app
kubectl exec <pod> -n <ns> -- cat /app/config/application.yml
kubectl exec <pod> -n <ns> -- curl -v http://127.0.0.1:8080/health
```

如果 Pod 有多个容器，必须加 `-c <container>`。

修改容器文件、杀进程、执行重启脚本、写入缓存或数据库的 `kubectl exec` 必须按 `mutation` 处理。

## 10. 常见规避/恢复操作

以下操作都属于 `mutation`，必须确认后执行：

```bash
kubectl rollout restart deployment/<name> -n <ns>
kubectl delete pod <pod> -n <ns>
kubectl scale deployment/<name> -n <ns> --replicas=<n>
kubectl rollout undo deployment/<name> -n <ns>
kubectl patch deployment <name> -n <ns> ...
kubectl apply -f <file>
```

执行前说明预期影响，例如 Pod 会被重建、流量可能短暂抖动、副本数会改变、配置会被写入集群。

## 11. 结果输出模板

场景执行结束后，优先用以下结构回报：

```text
执行位置：
namespace / context：
已执行命令：
关键证据：
当前判断：
建议下一步：
可选变更动作：
是否需要用户确认：
```
