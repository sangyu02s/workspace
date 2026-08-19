# 命令分类策略

判断远程命令属于 `query`（查询）还是 `mutation`（变更/规避）时，使用本参考。

## 查询类命令

查询类命令只读取状态，不改变远程环境。说明目标主机、操作目的、完整命令和 `query` 类型后，可以直接执行。

常见查询命令：

- 系统身份和健康状态：`hostname`、`whoami`、`id`、`date`、`uptime`、`uname -a`、`free -m`、`df -h`、`du -sh <path>`
- 进程和资源检查：`ps aux`、`top -bn1`、`pidstat`、`vmstat`、`iostat`、`lsof`、`ss -lntup`
- 服务检查：`systemctl status <service>`、`systemctl is-active <service>`、`journalctl -u <service> -n 200 --no-pager`
- 日志检查：`tail -n 200 <log>`、`grep <pattern> <log>`、只用于打印/过滤的 `awk` 或 `sed`
- 容器检查：`docker ps`、`docker logs --tail 200 <container>`、`docker inspect <container>`、`kubectl get`、`kubectl describe`、`kubectl logs`
- 只读网络检查：`ip addr`、`ip route`、`ping -c 4 <host>`、`curl -I <url>`、`curl -sS <read-only-url>`

当输出可能很大时，必须限制查询范围。优先使用最近日志窗口、服务过滤、容器过滤或明确路径。

## 变更/规避类命令

变更/规避类命令会改变远程系统，或可能影响正在运行的软件。必须先说明目标主机、操作目的、完整命令、预期影响和 `mutation` 类型，并等待用户明确确认后再执行。

常见变更/规避命令：

- 服务生命周期：`systemctl start`、`systemctl stop`、`systemctl restart`、`systemctl reload`
- 进程变更：`kill`、`pkill`、`killall`、发送信号、修改进程优先级
- 文件变更：`rm`、`mv`、`cp`、`touch`、`mkdir`、`chmod`、`chown`、`truncate`、`ln`、使用 `>`、`>>`、`tee` 写文件
- 配置修改：`sed -i`、编辑器、模板渲染命令、写 `.env`、修改 systemd unit 文件
- 软件包变更：`apt`、`yum`、`dnf`、`apk`、`pip install`、`npm install -g`、卸载命令
- 容器变更：`docker restart`、`docker stop`、`docker start`、`docker rm`、包含变更动作的 `docker exec`、`kubectl apply`、`kubectl delete`、`kubectl rollout restart`、`kubectl scale`
- 网络和访问变更：防火墙、路由、DNS、iptables/nftables、用户、用户组、SSH 配置、cron/systemd timer
- 数据库或应用状态写入：DDL、update/delete/insert、清理缓存、清空队列

不确定时，一律按 `mutation` 处理。

## 容易误判的模式

除非完整命令明确只读，否则以下模式按 `mutation` 处理：

- `bash -c`、`sh -c`、`xargs`、命令替换、较长的复合命令
- 以 `tee`、`xargs`、`rm`、`kill`、服务命令或包管理器结尾的管道
- 带 `-delete`、`-exec` 或写入目标的 `find` 命令
- 任何通过 shell 重定向写入远程文件的命令
- 任何未检查脚本内容就直接执行脚本的命令

## 确认标准

执行 `mutation` 前，必须让用户看到具体命令。只有用户回复“确认执行”“可以执行”或等价的明确授权后，才能继续。
