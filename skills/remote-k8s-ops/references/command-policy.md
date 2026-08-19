# kubectl 命令分类策略

使用本参考判断用户想执行的 Kubernetes 命令属于 `query`（查询）还是 `mutation`（变更/规避）。

## 查询类命令

查询类命令只读取 Kubernetes 状态或容器内状态，不改变集群资源、业务副本、网络、存储、容器文件或进程状态。说明执行位置、context、namespace、目的、完整命令和 `query` 类型后，可以直接执行。

常见查询命令：

- 集群和 context：`kubectl config current-context`、`kubectl config get-contexts`、`kubectl cluster-info`、`kubectl version`、`kubectl api-resources`
- 命名空间和资源总览：`kubectl get ns`、`kubectl get all -n <ns>`、`kubectl get <resource> -n <ns> -o wide`
- 详情和事件：`kubectl describe <resource> <name> -n <ns>`、`kubectl get events -n <ns> --sort-by=.lastTimestamp`
- 日志：`kubectl logs <pod> -n <ns> --tail=200`、`kubectl logs <pod> -c <container> -n <ns> --previous --tail=200`
- Workload 状态：`kubectl rollout status deployment/<name> -n <ns>`、`kubectl rollout history deployment/<name> -n <ns>`
- 网络资源：`kubectl get svc,ingress,endpoints,endpointslice -n <ns> -o wide`、`kubectl describe svc <name> -n <ns>`
- 配置和存储：`kubectl get cm,secret,pvc -n <ns>`、`kubectl describe pvc <name> -n <ns>`、`kubectl get pod <pod> -n <ns> -o yaml`
- 资源用量：`kubectl top pod -n <ns>`、`kubectl top node`
- 权限检查：`kubectl auth can-i <verb> <resource> -n <ns>`
- 只读容器内诊断：`kubectl exec <pod> -n <ns> -- env`、`ls`、`cat`、`ps`、`curl`、`wget`、`nslookup`、`dig`、`nc -vz`
- 干跑和差异：`kubectl diff -f <file>`、不会提交到集群的 `kubectl apply --dry-run=client/server -f <file> -o yaml`

查询输出可能很大时，必须限制范围。日志优先使用 `--tail` 或 `--since`；事件优先使用 `--sort-by=.lastTimestamp`；YAML/JSON 优先指定具体资源。

## 变更/规避类命令

变更/规避类命令会改变集群、资源对象、工作负载副本、节点调度、容器文件、容器进程或业务状态。必须先展示完整命令、说明预期影响，并等待用户明确确认后再执行。

常见变更/规避命令：

- 资源增删改：`kubectl apply`、`create`、`delete`、`edit`、`patch`、`replace`
- 发布和副本：`kubectl rollout restart`、`kubectl rollout undo`、`kubectl scale`、`kubectl set image`、`kubectl set env`、`kubectl set resources`
- 标签和注解：`kubectl label`、`kubectl annotate`
- 节点调度：`kubectl cordon`、`kubectl uncordon`、`kubectl drain`、`kubectl taint`
- 容器调试变更：`kubectl debug`、创建 ephemeral container
- 向容器写入：`kubectl cp <local> <pod>:<path>`，或 `kubectl exec` 内部执行 `rm`、`mv`、`cp`、`chmod`、`chown`、`mkdir`、`touch`、`truncate`、`tee`、重定向写文件
- 容器进程变更：`kubectl exec` 内部执行 `kill`、`pkill`、重启脚本、应用管理脚本、数据库写操作、缓存清理
- Secret/ConfigMap 内容修改：任何写入、替换、patch、apply 或 edit

不确定时，一律按 `mutation` 处理。

## 特别判断

- `kubectl exec` 不是天然变更。内部命令只读时按 `query`；内部命令会写文件、杀进程、修改配置、清缓存、触发业务动作时按 `mutation`。
- `kubectl cp` 从 Pod 拷贝到本地通常按 `query/export` 处理；从本地拷贝到 Pod 必须按 `mutation` 处理。
- `kubectl port-forward` 不修改集群对象，但会建立长时间访问通道。执行前必须说明本地端口、目标资源、停止条件；如果绑定到非本机地址或可能暴露服务给他人，按 `mutation` 处理。
- `kubectl watch`、`logs -f`、`port-forward` 等长时间命令必须说明停止条件，避免无限占用会话。
- 包含 `bash -c`、`sh -c`、`xargs`、命令替换、管道、重定向、`tee` 的命令，如果不能明确证明只读，按 `mutation` 处理。
- 任何脚本执行前，如果没有检查脚本内容，按 `mutation` 处理。

## 确认标准

执行 `mutation` 前，必须让用户看到具体命令和影响说明。只有用户回复“确认执行”“可以执行”或等价的明确授权后，才能继续。
