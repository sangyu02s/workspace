# Bash / Shell 脚本开发学习笔记：软件开发工程师版

> 目标：从零开始快速掌握 Bash 脚本开发能力，能写出**可靠、可维护、可复用、可调试**的工程化脚本。  
> 适用场景：本地开发自动化、服务启动停止、部署脚本、日志分析、CI/CD、环境检查、批处理、运维辅助。

---

## 目录

- [1. Shell 与 Bash 基础认知](#1-shell-与-bash-基础认知)
- [2. 脚本文件基本结构](#2-脚本文件基本结构)
- [3. 变量与字符串](#3-变量与字符串)
- [4. 引号规则：Bash 最容易踩坑的地方](#4-引号规则bash-最容易踩坑的地方)
- [5. 参数与特殊变量](#5-参数与特殊变量)
- [6. 条件判断](#6-条件判断)
- [7. 循环](#7-循环)
- [8. 函数](#8-函数)
- [9. 数组](#9-数组)
- [10. 输入输出与重定向](#10-输入输出与重定向)
- [11. 退出码与错误处理](#11-退出码与错误处理)
- [12. 日志函数与脚本输出规范](#12-日志函数与脚本输出规范)
- [13. 参数解析：写出像样的 CLI 脚本](#13-参数解析写出像样的-cli-脚本)
- [14. 文件与目录操作](#14-文件与目录操作)
- [15. 文本处理工具：grep、awk、sed、cut、sort](#15-文本处理工具grepawksedcutsort)
- [16. find 与 xargs](#16-find-与-xargs)
- [17. JSON / YAML 处理](#17-json--yaml-处理)
- [18. 网络请求与 curl](#18-网络请求与-curl)
- [19. 进程、端口与服务管理](#19-进程端口与服务管理)
- [20. 环境变量与配置管理](#20-环境变量与配置管理)
- [21. 临时文件、锁与清理](#21-临时文件锁与清理)
- [22. 调试 Bash 脚本](#22-调试-bash-脚本)
- [23. ShellCheck 与 shfmt](#23-shellcheck-与-shfmt)
- [24. Bash 脚本工程化规范](#24-bash-脚本工程化规范)
- [25. 常见坑与最佳实践](#25-常见坑与最佳实践)
- [26. 实战模板](#26-实战模板)
- [27. 学习路线与练习项目](#27-学习路线与练习项目)
- [28. Bash 常用速查表](#28-bash-常用速查表)

---

# 1. Shell 与 Bash 基础认知

## 1.1 Shell 是什么

Shell 是操作系统提供给用户和程序的一层命令解释器。

常见 Shell：

| 名称 | 说明 |
|---|---|
| `sh` | POSIX Shell，语法较基础，兼容性好 |
| `bash` | Linux 常用 Shell，功能强，脚本开发推荐 |
| `zsh` | macOS 默认交互 Shell，适合日常命令行，不建议默认用于脚本 |
| `fish` | 交互体验好，但语法与 POSIX/Bash 差异较大 |

对软件开发工程师来说，建议优先学习：

```bash
bash
```

而不是泛泛学习“Shell”。

## 1.2 Bash 脚本适合做什么

适合：

- 开发环境初始化
- 项目构建、打包、部署
- Java 服务启动 / 停止 / 重启
- 检查 Kafka、Elasticsearch、MySQL、Redis 等服务状态
- 日志分析
- 批量文件处理
- CI/CD 流程胶水代码
- Docker / Docker Compose 命令封装
- 简单自动化任务

不适合：

- 大型复杂业务逻辑
- 复杂数据结构处理
- 高并发服务
- 大规模 JSON/YAML/XML 解析
- 需要完善单元测试、类型系统、模块化的复杂程序

这类任务建议用 Python、Go、Java、Node.js 等语言。

## 1.3 Bash 脚本的定位

Bash 最适合作为：

```text
命令编排语言 + 自动化胶水语言
```

它的强项不是“写复杂算法”，而是把系统命令组合起来，稳定地完成自动化任务。

---

# 2. 脚本文件基本结构

## 2.1 Shebang

脚本第一行推荐：

```bash
#!/usr/bin/env bash
```

不推荐强依赖：

```bash
#!/bin/bash
```

原因：`/usr/bin/env bash` 会从当前环境的 `PATH` 中查找 Bash，移植性更好。

## 2.2 文件权限

创建脚本：

```bash
touch deploy.sh
chmod +x deploy.sh
```

运行方式：

```bash
./deploy.sh
```

也可以：

```bash
bash deploy.sh
```

两者区别：

- `./deploy.sh` 依赖 shebang 和执行权限。
- `bash deploy.sh` 直接使用 bash 执行，不依赖执行权限。

## 2.3 推荐脚本骨架

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

SCRIPT_NAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

usage() {
  cat <<EOF
Usage:
  $SCRIPT_NAME [options]

Options:
  -h, --help    Show help
EOF
}

log_info() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [INFO] $*"
}

log_error() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [ERROR] $*" >&2
}

main() {
  log_info "script started"
}

main "$@"
```

## 2.4 为什么推荐 `main "$@"`

把脚本逻辑放进 `main` 函数，可以让结构更清晰：

```bash
main() {
  parse_args "$@"
  check_dependencies
  run
}

main "$@"
```

不要把所有逻辑散落在全局区域。

---

# 3. 变量与字符串

## 3.1 变量定义

```bash
name="log-service"
port="8080"
```

注意：

```bash
name = "log-service"   # 错误
name= "log-service"    # 错误
name ="log-service"    # 错误
```

Bash 中赋值语句两边不能有空格。

## 3.2 变量引用

推荐：

```bash
echo "$name"
echo "${name}"
```

更推荐在拼接时使用 `${}`：

```bash
service_name="${prefix}-${module}"
```

## 3.3 默认值

```bash
env="${1:-dev}"
port="${PORT:-8080}"
```

含义：

- 如果 `$1` 为空或未定义，则使用 `dev`。
- 如果环境变量 `PORT` 为空或未定义，则使用 `8080`。

## 3.4 必填变量

```bash
APP_HOME="${APP_HOME:?APP_HOME is required}"
```

如果 `APP_HOME` 没有设置，脚本会报错退出。

## 3.5 字符串拼接

```bash
name="log"
service="${name}-service"
```

## 3.6 字符串长度

```bash
str="hello"
echo "${#str}"
```

## 3.7 字符串截取与替换

```bash
file="/opt/app/log-service.jar"

echo "${file##*/}"     # log-service.jar，取文件名
echo "${file%/*}"      # /opt/app，取目录名
echo "${file%.jar}"    # /opt/app/log-service
```

常用形式：

| 表达式 | 作用 |
|---|---|
| `${var#pattern}` | 删除最短前缀 |
| `${var##pattern}` | 删除最长前缀 |
| `${var%pattern}` | 删除最短后缀 |
| `${var%%pattern}` | 删除最长后缀 |
| `${var/old/new}` | 替换第一个匹配 |
| `${var//old/new}` | 替换所有匹配 |

示例：

```bash
name="log-service-log"
echo "${name/log/app}"    # app-service-log
echo "${name//log/app}"   # app-service-app
```

---

# 4. 引号规则：Bash 最容易踩坑的地方

## 4.1 默认给变量加双引号

推荐：

```bash
rm -rf "$target_dir"
cp "$src" "$dst"
echo "$message"
```

不推荐：

```bash
rm -rf $target_dir
cp $src $dst
echo $message
```

原因：

- 变量可能为空。
- 变量可能包含空格。
- 变量可能包含通配符 `*`。
- 变量可能被分词。

## 4.2 单引号与双引号区别

单引号：不解析变量。

```bash
name="world"
echo 'hello $name'
# hello $name
```

双引号：解析变量。

```bash
name="world"
echo "hello $name"
# hello world
```

## 4.3 命令替换

推荐：

```bash
today="$(date '+%Y-%m-%d')"
```

不推荐旧写法：

```bash
today=`date '+%Y-%m-%d'`
```

因为 `$()` 可读性更好，也更适合嵌套。

## 4.4 特殊情况：什么时候可以不加引号

数字比较时：

```bash
if (( count > 10 )); then
  echo "large"
fi
```

数组定义中：

```bash
services=(log-agent log-api log-consumer)
```

通配符场景中：

```bash
for file in "$dir"/*.log; do
  [[ -e "$file" ]] || continue
  echo "$file"
done
```

注意这里 `"$dir"/*.log` 中，只给目录变量加了引号，`*.log` 仍然保留通配符能力。

---

# 5. 参数与特殊变量

## 5.1 位置参数

```bash
echo "$0"  # 脚本名
echo "$1"  # 第一个参数
echo "$2"  # 第二个参数
```

示例：

```bash
#!/usr/bin/env bash

service="$1"
env="${2:-dev}"

echo "service=$service"
echo "env=$env"
```

运行：

```bash
./deploy.sh log-api prod
```

## 5.2 常用特殊变量

| 变量 | 含义 |
|---|---|
| `$0` | 脚本名 |
| `$1` ~ `$9` | 第 1 到第 9 个参数 |
| `${10}` | 第 10 个参数 |
| `$#` | 参数个数 |
| `$@` | 所有参数，推荐使用 |
| `$*` | 所有参数，不推荐随意使用 |
| `$?` | 上一条命令退出码 |
| `$$` | 当前 Shell 进程 PID |
| `$!` | 最近一个后台进程 PID |

## 5.3 `$@` 与 `$*`

推荐：

```bash
for arg in "$@"; do
  echo "$arg"
done
```

不要轻易写：

```bash
for arg in $*; do
  echo "$arg"
done
```

`"$@"` 能正确保留每个参数的边界。

## 5.4 参数数量检查

```bash
if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <service-name>" >&2
  exit 1
fi
```

---

# 6. 条件判断

## 6.1 推荐使用 `[[ ]]`

```bash
if [[ "$env" == "prod" ]]; then
  echo "production"
fi
```

相比 `[ ]`，`[[ ]]` 是 Bash 扩展，更安全、更好用。

## 6.2 字符串判断

```bash
[[ "$a" == "$b" ]]
[[ "$a" != "$b" ]]
[[ -z "$value" ]]  # 空字符串
[[ -n "$value" ]]  # 非空字符串
```

示例：

```bash
if [[ -z "$APP_HOME" ]]; then
  echo "APP_HOME is empty" >&2
  exit 1
fi
```

## 6.3 数字判断

推荐：

```bash
if (( count > 10 )); then
  echo "count is greater than 10"
fi
```

也可以：

```bash
[[ "$count" -gt 10 ]]
[[ "$count" -eq 0 ]]
[[ "$count" -ne 0 ]]
```

常见数字比较：

| 表达式 | 含义 |
|---|---|
| `-eq` | 等于 |
| `-ne` | 不等于 |
| `-gt` | 大于 |
| `-ge` | 大于等于 |
| `-lt` | 小于 |
| `-le` | 小于等于 |

## 6.4 文件判断

| 表达式 | 含义 |
|---|---|
| `-e` | 路径存在 |
| `-f` | 普通文件 |
| `-d` | 目录 |
| `-L` | 符号链接 |
| `-r` | 可读 |
| `-w` | 可写 |
| `-x` | 可执行 |
| `-s` | 文件大小大于 0 |

示例：

```bash
if [[ ! -d "$LOG_DIR" ]]; then
  mkdir -p "$LOG_DIR"
fi

if [[ -f "$pid_file" ]]; then
  echo "pid file exists"
fi
```

## 6.5 逻辑与、逻辑或

```bash
if [[ "$env" == "prod" && "$force" != "true" ]]; then
  echo "prod requires --force"
fi
```

```bash
if [[ "$env" == "dev" || "$env" == "test" ]]; then
  echo "non-production"
fi
```

## 6.6 case 语句

适合多个固定值判断。

```bash
case "$env" in
  dev)
    echo "development"
    ;;
  test)
    echo "testing"
    ;;
  prod)
    echo "production"
    ;;
  *)
    echo "unknown env: $env" >&2
    exit 1
    ;;
esac
```

---

# 7. 循环

## 7.1 for 循环

```bash
for service in log-agent log-api log-consumer; do
  echo "service=$service"
done
```

数组遍历：

```bash
services=("log-agent" "log-api" "log-consumer")

for service in "${services[@]}"; do
  echo "$service"
done
```

## 7.2 遍历文件

```bash
for file in "$LOG_DIR"/*.log; do
  [[ -e "$file" ]] || continue
  echo "$file"
done
```

`[[ -e "$file" ]] || continue` 用于处理没有匹配文件时的情况。

## 7.3 while 循环

```bash
count=0

while (( count < 5 )); do
  echo "$count"
  ((count++))
done
```

## 7.4 逐行读取文件

推荐写法：

```bash
while IFS= read -r line; do
  echo "$line"
done < "$file"
```

说明：

- `IFS=` 防止行首行尾空白被裁剪。
- `-r` 防止反斜杠被转义。

## 7.5 break 与 continue

```bash
for service in "${services[@]}"; do
  if [[ "$service" == "log-api" ]]; then
    continue
  fi

  if [[ "$service" == "log-consumer" ]]; then
    break
  fi

  echo "$service"
done
```

---

# 8. 函数

## 8.1 函数定义

推荐：

```bash
log_info() {
  echo "[INFO] $*"
}
```

不必写：

```bash
function log_info {
  echo "[INFO] $*"
}
```

## 8.2 函数参数

```bash
start_service() {
  local service="$1"
  local port="${2:-8080}"

  echo "start $service on port $port"
}
```

调用：

```bash
start_service "log-api" "8080"
```

## 8.3 local 变量

函数内变量建议全部使用 `local`：

```bash
build_path() {
  local base_dir="$1"
  local file_name="$2"
  echo "$base_dir/$file_name"
}
```

避免污染全局变量。

## 8.4 函数返回值

Bash 函数的 `return` 返回的是退出码，范围通常是 `0-255`。

```bash
is_running() {
  local pid="$1"

  if kill -0 "$pid" 2>/dev/null; then
    return 0
  else
    return 1
  fi
}
```

使用：

```bash
if is_running "$pid"; then
  echo "running"
else
  echo "not running"
fi
```

如果要返回字符串，用 `echo`：

```bash
get_timestamp() {
  date '+%Y%m%d%H%M%S'
}

ts="$(get_timestamp)"
```

## 8.5 函数设计建议

一个函数只做一件事：

```bash
check_dependencies
prepare_dirs
backup_old_version
deploy_new_version
restart_service
health_check
```

不要写一个 300 行的巨型函数。

---

# 9. 数组

## 9.1 普通数组

```bash
services=("log-agent" "log-api" "log-consumer")
```

访问：

```bash
echo "${services[0]}"
```

长度：

```bash
echo "${#services[@]}"
```

遍历：

```bash
for service in "${services[@]}"; do
  echo "$service"
done
```

## 9.2 添加元素

```bash
services+=("log-config")
```

## 9.3 关联数组

Bash 4+ 支持关联数组。

```bash
declare -A ports
ports["log-api"]="8080"
ports["log-config"]="8081"

echo "${ports["log-api"]}"
```

遍历 key：

```bash
for service in "${!ports[@]}"; do
  echo "$service -> ${ports[$service]}"
done
```

注意：macOS 自带 Bash 可能是 3.2，不支持关联数组。需要通过 Homebrew 安装新版 Bash 才能使用。

---

# 10. 输入输出与重定向

## 10.1 标准输入、输出、错误

| 编号 | 名称 |
|---|---|
| `0` | stdin |
| `1` | stdout |
| `2` | stderr |

## 10.2 输出重定向

覆盖写入：

```bash
echo "hello" > file.txt
```

追加写入：

```bash
echo "world" >> file.txt
```

错误输出：

```bash
echo "error" >&2
```

stdout 和 stderr 都写入文件：

```bash
command > output.log 2>&1
```

更现代写法：

```bash
command &> output.log
```

## 10.3 丢弃输出

```bash
command >/dev/null 2>&1
```

## 10.4 Here Document

生成配置文件时很常用：

```bash
cat > app.conf <<EOF
APP_NAME=log-service
PORT=8080
ENV=dev
EOF
```

如果不想展开变量：

```bash
cat > template.conf <<'EOF'
APP_NAME=${APP_NAME}
PORT=${PORT}
EOF
```

---

# 11. 退出码与错误处理

## 11.1 退出码

约定：

- `0`：成功
- 非 `0`：失败

查看上一条命令退出码：

```bash
echo "$?"
```

## 11.2 显式判断命令是否成功

推荐：

```bash
if ! curl -fsSL "$url"; then
  echo "request failed" >&2
  exit 1
fi
```

不推荐：

```bash
curl -fsSL "$url"
if [[ $? -ne 0 ]]; then
  echo "request failed"
fi
```

虽然能用，但可读性较差。

## 11.3 set -Eeuo pipefail

工程脚本常用：

```bash
set -Eeuo pipefail
```

含义：

| 选项 | 说明 |
|---|---|
| `-e` | 命令失败时退出 |
| `-u` | 使用未定义变量时报错 |
| `-o pipefail` | 管道中任意命令失败，整体失败 |
| `-E` | ERR trap 在函数、子 Shell 中继承 |

## 11.4 set -e 的坑

`set -e` 不是万能保险。下面这些场景中行为容易让人困惑：

```bash
if grep "ERROR" app.log; then
  echo "found"
fi
```

`grep` 没匹配返回 1，但在 `if` 条件里不会导致脚本退出。

更好的方式是对关键逻辑显式处理：

```bash
if grep -q "ERROR" app.log; then
  echo "found errors"
else
  echo "no errors"
fi
```

## 11.5 trap 捕获错误

```bash
on_error() {
  local exit_code=$?
  local line_no=${BASH_LINENO[0]}
  echo "[ERROR] failed at line $line_no, exit_code=$exit_code" >&2
}

trap on_error ERR
```

完整示例：

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

on_error() {
  local exit_code=$?
  local line_no=${BASH_LINENO[0]}
  echo "[ERROR] command failed at line $line_no, exit_code=$exit_code" >&2
}

trap on_error ERR

main() {
  echo "start"
  false
  echo "never reached"
}

main "$@"
```

---

# 12. 日志函数与脚本输出规范

## 12.1 基础日志函数

```bash
log_info() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [INFO] $*"
}

log_warn() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [WARN] $*" >&2
}

log_error() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [ERROR] $*" >&2
}
```

## 12.2 支持 DEBUG

```bash
DEBUG="${DEBUG:-false}"

log_debug() {
  if [[ "$DEBUG" == "true" ]]; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] [DEBUG] $*" >&2
  fi
}
```

使用：

```bash
DEBUG=true ./deploy.sh
```

## 12.3 彩色输出

```bash
if [[ -t 1 ]]; then
  RED=$'\033[31m'
  GREEN=$'\033[32m'
  YELLOW=$'\033[33m'
  RESET=$'\033[0m'
else
  RED=''
  GREEN=''
  YELLOW=''
  RESET=''
fi

log_success() {
  echo "${GREEN}[SUCCESS]${RESET} $*"
}
```

注意：CI/CD 日志中不一定需要颜色。

---

# 13. 参数解析：写出像样的 CLI 脚本

## 13.1 简单参数解析模板

```bash
ENV="dev"
FORCE="false"
DRY_RUN="false"

usage() {
  cat <<EOF
Usage:
  $0 [options]

Options:
  --env <dev|test|prod>   Runtime environment
  --force                 Force operation
  --dry-run               Print commands without executing
  -h, --help              Show help
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --env)
      ENV="${2:?--env requires a value}"
      shift 2
      ;;
    --force)
      FORCE="true"
      shift
      ;;
    --dry-run)
      DRY_RUN="true"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage
      exit 1
      ;;
  esac
done
```

## 13.2 校验参数值

```bash
case "$ENV" in
  dev|test|prod)
    ;;
  *)
    echo "Invalid env: $ENV" >&2
    exit 1
    ;;
esac
```

## 13.3 dry-run 模式

```bash
run_cmd() {
  if [[ "$DRY_RUN" == "true" ]]; then
    echo "[DRY-RUN] $*"
  else
    "$@"
  fi
}

run_cmd mkdir -p "$APP_HOME"
run_cmd cp "$jar_file" "$APP_HOME/app.jar"
```

---

# 14. 文件与目录操作

## 14.1 常用命令

| 命令 | 作用 |
|---|---|
| `pwd` | 当前目录 |
| `cd` | 切换目录 |
| `mkdir -p` | 创建目录 |
| `cp` | 复制 |
| `mv` | 移动 / 重命名 |
| `rm` | 删除 |
| `ln -s` | 创建软链接 |
| `basename` | 取文件名 |
| `dirname` | 取目录名 |
| `realpath` | 获取绝对路径 |
| `chmod` | 修改权限 |
| `chown` | 修改所有者 |
| `tar` | 打包 / 解包 |

## 14.2 获取脚本所在目录

非常重要：

```bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
```

这样脚本可以从任意目录运行。

## 14.3 创建目录

```bash
mkdir -p "$APP_HOME" "$LOG_DIR" "$DATA_DIR"
```

## 14.4 安全删除

危险写法：

```bash
rm -rf "$target_dir"
```

更安全：

```bash
safe_rm_dir() {
  local dir="$1"

  if [[ -z "$dir" || "$dir" == "/" ]]; then
    echo "Refuse to remove unsafe dir: $dir" >&2
    exit 1
  fi

  if [[ ! -d "$dir" ]]; then
    echo "Dir does not exist: $dir" >&2
    return 0
  fi

  rm -rf -- "$dir"
}
```

注意 `--` 可以防止路径以 `-` 开头时被当成参数。

## 14.5 备份文件

```bash
backup_file() {
  local file="$1"
  local ts
  ts="$(date '+%Y%m%d%H%M%S')"

  if [[ -f "$file" ]]; then
    cp "$file" "$file.bak.$ts"
  fi
}
```

---

# 15. 文本处理工具：grep、awk、sed、cut、sort

## 15.1 grep

查找文本：

```bash
grep "ERROR" app.log
```

忽略大小写：

```bash
grep -i "error" app.log
```

递归搜索：

```bash
grep -r "keyword" ./src
```

显示行号：

```bash
grep -n "ERROR" app.log
```

只判断是否存在：

```bash
if grep -q "ERROR" app.log; then
  echo "found error"
fi
```

排除匹配：

```bash
grep -v "DEBUG" app.log
```

## 15.2 awk

按列处理文本。

打印第一列：

```bash
awk '{print $1}' access.log
```

指定分隔符：

```bash
awk -F',' '{print $2}' data.csv
```

统计日志级别数量：

```bash
awk '{count[$3]++} END {for (level in count) print level, count[level]}' app.log
```

求和：

```bash
awk '{sum += $1} END {print sum}' numbers.txt
```

## 15.3 sed

替换：

```bash
sed 's/old/new/g' file.txt
```

原地替换，Linux：

```bash
sed -i 's/old/new/g' file.txt
```

原地替换，macOS 更兼容写法：

```bash
sed -i.bak 's/old/new/g' file.txt
```

删除空行：

```bash
sed '/^$/d' file.txt
```

## 15.4 cut

按分隔符取字段：

```bash
cut -d':' -f1 /etc/passwd
```

## 15.5 sort / uniq

排序：

```bash
sort file.txt
```

去重：

```bash
sort file.txt | uniq
```

统计重复次数：

```bash
sort file.txt | uniq -c | sort -nr
```

## 15.6 tail / head

查看文件开头：

```bash
head -n 20 app.log
```

查看文件末尾：

```bash
tail -n 100 app.log
```

持续跟踪日志：

```bash
tail -f app.log
```

---

# 16. find 与 xargs

## 16.1 find 查找文件

查找 `.log` 文件：

```bash
find "$LOG_DIR" -type f -name "*.log"
```

查找 7 天前的日志：

```bash
find "$LOG_DIR" -type f -name "*.log" -mtime +7
```

删除 30 天前日志：

```bash
find "$LOG_DIR" -type f -name "*.log" -mtime +30 -delete
```

## 16.2 find 执行命令

```bash
find "$LOG_DIR" -type f -name "*.log" -exec gzip {} \;
```

更高效：

```bash
find "$LOG_DIR" -type f -name "*.log" -exec gzip {} +
```

## 16.3 xargs

```bash
find "$LOG_DIR" -type f -name "*.log" | xargs grep "ERROR"
```

处理包含空格的文件名：

```bash
find "$LOG_DIR" -type f -name "*.log" -print0 | xargs -0 grep "ERROR"
```

---

# 17. JSON / YAML 处理

## 17.1 jq 处理 JSON

读取字段：

```bash
version="$(jq -r '.version' package.json)"
```

读取数组：

```bash
jq -r '.services[]' config.json
```

筛选：

```bash
jq -r '.items[] | select(.enabled == true) | .name' config.json
```

## 17.2 curl + jq

```bash
health="$(curl -fsSL "http://localhost:9200/_cluster/health" | jq -r '.status')"

if [[ "$health" == "green" || "$health" == "yellow" ]]; then
  echo "Elasticsearch is healthy: $health"
else
  echo "Elasticsearch is unhealthy: $health" >&2
  exit 1
fi
```

## 17.3 yq 处理 YAML

读取字段：

```bash
port="$(yq '.server.port' application.yml)"
```

修改字段：

```bash
yq -i '.server.port = 8080' application.yml
```

建议：

```text
JSON 用 jq
YAML 用 yq
复杂结构不要强行用 grep/sed 解析
```

---

# 18. 网络请求与 curl

## 18.1 常用参数

| 参数 | 说明 |
|---|---|
| `-f` | HTTP 4xx/5xx 时返回失败 |
| `-s` | 静默模式 |
| `-S` | 出错时显示错误 |
| `-L` | 跟随重定向 |
| `-o` | 输出到文件 |
| `-H` | 设置请求头 |
| `-d` | 设置请求体 |
| `-X` | 指定 HTTP 方法 |
| `--connect-timeout` | 连接超时 |
| `--max-time` | 最大耗时 |

推荐组合：

```bash
curl -fsSL "$url"
```

## 18.2 GET 请求

```bash
curl -fsSL "http://localhost:8080/health"
```

## 18.3 POST JSON

```bash
curl -fsSL \
  -H "Content-Type: application/json" \
  -d '{"name":"log-service"}' \
  "http://localhost:8080/api/config"
```

## 18.4 带超时

```bash
curl -fsSL \
  --connect-timeout 3 \
  --max-time 10 \
  "http://localhost:8080/health"
```

## 18.5 健康检查函数

```bash
wait_http_ok() {
  local url="$1"
  local timeout="${2:-60}"
  local interval="${3:-2}"
  local elapsed=0

  while (( elapsed < timeout )); do
    if curl -fsSL --connect-timeout 2 --max-time 5 "$url" >/dev/null; then
      echo "HTTP OK: $url"
      return 0
    fi

    sleep "$interval"
    elapsed=$((elapsed + interval))
  done

  echo "HTTP check failed: $url" >&2
  return 1
}
```

---

# 19. 进程、端口与服务管理

## 19.1 常用命令

| 命令 | 作用 |
|---|---|
| `ps` | 查看进程 |
| `pgrep` | 查找进程 |
| `pkill` | 杀进程 |
| `kill` | 发送信号 |
| `nohup` | 后台运行 |
| `lsof` | 查看文件/端口占用 |
| `ss` | 查看 socket |
| `netstat` | 老牌网络查看工具 |
| `jps` | 查看 Java 进程 |
| `jcmd` | 查看 Java 进程信息 |

## 19.2 检查进程是否存在

```bash
is_pid_running() {
  local pid="$1"
  kill -0 "$pid" 2>/dev/null
}
```

使用：

```bash
if is_pid_running "$pid"; then
  echo "running"
fi
```

## 19.3 检查端口

Linux：

```bash
ss -lntp | grep ":8080 "
```

macOS / Linux 通用性较好：

```bash
lsof -i TCP:8080 -sTCP:LISTEN
```

封装：

```bash
is_port_listening() {
  local port="$1"
  lsof -i TCP:"$port" -sTCP:LISTEN >/dev/null 2>&1
}
```

## 19.4 Java 服务启动

```bash
APP_NAME="log-api"
APP_HOME="/opt/log-service/log-api"
JAR_FILE="$APP_HOME/$APP_NAME.jar"
LOG_FILE="$APP_HOME/logs/app.log"
PID_FILE="$APP_HOME/app.pid"

mkdir -p "$(dirname "$LOG_FILE")"

nohup java -jar "$JAR_FILE" > "$LOG_FILE" 2>&1 &
echo $! > "$PID_FILE"
```

## 19.5 Java 服务停止

```bash
stop_service() {
  local pid_file="$1"

  if [[ ! -f "$pid_file" ]]; then
    echo "pid file not found: $pid_file"
    return 0
  fi

  local pid
  pid="$(cat "$pid_file")"

  if ! kill -0 "$pid" 2>/dev/null; then
    echo "process not running: $pid"
    rm -f "$pid_file"
    return 0
  fi

  kill "$pid"

  for _ in {1..30}; do
    if ! kill -0 "$pid" 2>/dev/null; then
      echo "stopped: $pid"
      rm -f "$pid_file"
      return 0
    fi
    sleep 1
  done

  echo "force killing: $pid"
  kill -9 "$pid"
  rm -f "$pid_file"
}
```

---

# 20. 环境变量与配置管理

## 20.1 从环境变量读取配置

```bash
APP_HOME="${APP_HOME:-/opt/log-service}"
PORT="${PORT:-8080}"
ENV="${ENV:-dev}"
```

## 20.2 加载 .env

```bash
if [[ -f ".env" ]]; then
  set -a
  source ".env"
  set +a
fi
```

`.env` 示例：

```env
APP_HOME=/opt/log-service
PORT=8080
ENV=dev
```

注意：`source .env` 会执行文件内容，只能加载可信文件。

## 20.3 配置优先级建议

推荐优先级：

```text
命令行参数 > 环境变量 > 配置文件 > 默认值
```

示例：

```bash
ENV="${ENV:-dev}"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --env)
      ENV="$2"
      shift 2
      ;;
    *)
      shift
      ;;
  esac
done
```

---

# 21. 临时文件、锁与清理

## 21.1 mktemp

```bash
tmp_file="$(mktemp)"
```

临时目录：

```bash
tmp_dir="$(mktemp -d)"
```

## 21.2 trap 清理

```bash
tmp_dir="$(mktemp -d)"

cleanup() {
  rm -rf "$tmp_dir"
}

trap cleanup EXIT
```

无论脚本成功还是失败，退出时都会清理。

## 21.3 防止脚本重复运行：锁文件

简单方式：

```bash
LOCK_FILE="/tmp/my-script.lock"

if [[ -e "$LOCK_FILE" ]]; then
  echo "script is already running" >&2
  exit 1
fi

touch "$LOCK_FILE"
trap 'rm -f "$LOCK_FILE"' EXIT
```

更稳方式：使用 `flock`。

```bash
LOCK_FILE="/tmp/my-script.lock"

exec 200>"$LOCK_FILE"
flock -n 200 || {
  echo "another instance is running" >&2
  exit 1
}
```

---

# 22. 调试 Bash 脚本

## 22.1 bash -x

```bash
bash -x deploy.sh
```

可以看到每条命令执行过程。

## 22.2 局部开启调试

```bash
set -x
# debug commands
set +x
```

## 22.3 自定义 PS4

```bash
export PS4='+ ${BASH_SOURCE}:${LINENO}:${FUNCNAME[0]:-main}: '
bash -x script.sh
```

输出更容易定位到文件和行号。

## 22.4 DEBUG 开关

```bash
DEBUG="${DEBUG:-false}"

if [[ "$DEBUG" == "true" ]]; then
  set -x
fi
```

运行：

```bash
DEBUG=true ./deploy.sh
```

---

# 23. ShellCheck 与 shfmt

## 23.1 ShellCheck

ShellCheck 是 Bash 脚本静态检查工具。

使用：

```bash
shellcheck deploy.sh
```

常见能检查出：

- 变量未加引号
- 未定义变量
- 错误的数组使用
- 无效判断表达式
- 管道和重定向问题
- 兼容性问题

## 23.2 shfmt

shfmt 用于格式化 Shell 脚本。

```bash
shfmt -w deploy.sh
```

常用：

```bash
shfmt -i 2 -w deploy.sh
```

## 23.3 建议加入 Makefile

```makefile
.PHONY: lint fmt

lint:
	shellcheck scripts/*.sh

fmt:
	shfmt -i 2 -w scripts/*.sh
```

---

# 24. Bash 脚本工程化规范

## 24.1 推荐目录结构

```text
project/
  scripts/
    common.sh
    start.sh
    stop.sh
    restart.sh
    deploy.sh
    health-check.sh
  config/
    app.env
  logs/
  Makefile
```

## 24.2 公共函数抽取

`scripts/common.sh`：

```bash
#!/usr/bin/env bash

log_info() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [INFO] $*"
}

log_error() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [ERROR] $*" >&2
}

require_cmd() {
  local cmd="$1"
  if ! command -v "$cmd" >/dev/null 2>&1; then
    log_error "missing required command: $cmd"
    exit 1
  fi
}
```

其他脚本引用：

```bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/common.sh"
```

## 24.3 命名规范

变量：

```bash
APP_HOME
LOG_DIR
PID_FILE
```

函数：

```bash
check_dependencies
start_service
stop_service
health_check
```

局部变量：

```bash
local service_name="$1"
local pid_file="$2"
```

建议：

- 环境变量 / 常量用大写。
- 函数和局部变量用小写加下划线。
- 文件名用小写加横线或下划线。

## 24.4 脚本输出规范

建议：

- 正常信息输出到 stdout。
- 错误信息输出到 stderr。
- 成功时退出码为 0。
- 失败时退出码非 0。
- 支持 `--help`。
- 危险操作支持 `--dry-run` 或 `--force`。

## 24.5 可维护性原则

写 Bash 时也要像写 Java / Go / Python 一样有工程习惯：

- 函数短小。
- 参数明确。
- 关键路径显式错误处理。
- 不要隐藏失败。
- 不要写魔法路径。
- 不要把大量业务逻辑硬塞进脚本。
- 能用成熟工具就不要手写解析器。

---

# 25. 常见坑与最佳实践

## 25.1 变量不加引号

错误：

```bash
rm -rf $dir
```

正确：

```bash
rm -rf "$dir"
```

## 25.2 `cd` 后不检查

错误：

```bash
cd "$APP_HOME"
rm -rf logs
```

正确：

```bash
cd "$APP_HOME" || exit 1
rm -rf logs
```

在 `set -e` 下也可以，但关键路径显式处理更清晰。

## 25.3 管道失败被忽略

默认情况下：

```bash
cmd1 | cmd2
```

只看 `cmd2` 的退出码。

推荐开启：

```bash
set -o pipefail
```

## 25.4 解析 ls 输出

不推荐：

```bash
for file in $(ls *.log); do
  echo "$file"
done
```

推荐：

```bash
for file in *.log; do
  [[ -e "$file" ]] || continue
  echo "$file"
done
```

## 25.5 使用 eval

危险：

```bash
eval "$cmd"
```

除非非常清楚输入来源和转义规则，否则不要使用 `eval`。

## 25.6 `source` 不可信文件

危险：

```bash
source user_input.env
```

因为 env 文件里可以写任意 Bash 代码。

只 source 可信配置。

## 25.7 删除目录前不做保护

危险：

```bash
rm -rf "$target"
```

更安全：

```bash
if [[ -z "$target" || "$target" == "/" ]]; then
  echo "unsafe target: $target" >&2
  exit 1
fi

rm -rf -- "$target"
```

## 25.8 macOS 与 Linux 差异

常见差异：

| 工具 | 差异 |
|---|---|
| `sed -i` | macOS 需要备份后缀，如 `sed -i.bak` |
| `date` | GNU date 和 BSD date 参数差异较大 |
| `readlink -f` | macOS 默认不支持 |
| `bash` | macOS 自带 Bash 可能是 3.2 |
| `grep` | GNU grep 与 BSD grep 部分参数不同 |

跨平台脚本要特别注意。

## 25.9 Bash 版本检查

```bash
if (( BASH_VERSINFO[0] < 4 )); then
  echo "Bash 4+ is required" >&2
  exit 1
fi
```

---

# 26. 实战模板

## 26.1 通用脚本模板

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

SCRIPT_NAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

DEBUG="${DEBUG:-false}"

if [[ "$DEBUG" == "true" ]]; then
  set -x
fi

usage() {
  cat <<EOF
Usage:
  $SCRIPT_NAME [options]

Options:
  -h, --help      Show help
  --dry-run       Print commands without executing
EOF
}

log_info() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [INFO] $*"
}

log_warn() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [WARN] $*" >&2
}

log_error() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [ERROR] $*" >&2
}

on_error() {
  local exit_code=$?
  local line_no=${BASH_LINENO[0]}
  log_error "failed at line $line_no, exit_code=$exit_code"
}

trap on_error ERR

require_cmd() {
  local cmd="$1"
  if ! command -v "$cmd" >/dev/null 2>&1; then
    log_error "missing required command: $cmd"
    exit 1
  fi
}

DRY_RUN="false"

parse_args() {
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --dry-run)
        DRY_RUN="true"
        shift
        ;;
      -h|--help)
        usage
        exit 0
        ;;
      *)
        log_error "unknown argument: $1"
        usage
        exit 1
        ;;
    esac
  done
}

run_cmd() {
  if [[ "$DRY_RUN" == "true" ]]; then
    log_info "[DRY-RUN] $*"
  else
    "$@"
  fi
}

main() {
  parse_args "$@"

  require_cmd curl
  require_cmd jq

  log_info "project dir: $PROJECT_DIR"
  log_info "script completed"
}

main "$@"
```

## 26.2 Java 服务 start.sh

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

APP_NAME="${APP_NAME:-log-api}"
APP_HOME="${APP_HOME:-/opt/log-service/log-api}"
JAR_FILE="${JAR_FILE:-$APP_HOME/$APP_NAME.jar}"
LOG_DIR="${LOG_DIR:-$APP_HOME/logs}"
LOG_FILE="${LOG_FILE:-$LOG_DIR/app.log}"
PID_FILE="${PID_FILE:-$APP_HOME/app.pid}"
JAVA_OPTS="${JAVA_OPTS:--Xms256m -Xmx512m}"

log_info() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [INFO] $*"
}

log_error() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [ERROR] $*" >&2
}

is_running() {
  local pid="$1"
  kill -0 "$pid" 2>/dev/null
}

main() {
  mkdir -p "$LOG_DIR"

  if [[ ! -f "$JAR_FILE" ]]; then
    log_error "jar file not found: $JAR_FILE"
    exit 1
  fi

  if [[ -f "$PID_FILE" ]]; then
    local old_pid
    old_pid="$(cat "$PID_FILE")"
    if is_running "$old_pid"; then
      log_error "$APP_NAME is already running, pid=$old_pid"
      exit 1
    fi
  fi

  log_info "starting $APP_NAME"
  nohup java $JAVA_OPTS -jar "$JAR_FILE" > "$LOG_FILE" 2>&1 &
  local pid=$!
  echo "$pid" > "$PID_FILE"

  sleep 1

  if is_running "$pid"; then
    log_info "$APP_NAME started, pid=$pid, log=$LOG_FILE"
  else
    log_error "$APP_NAME failed to start, see log=$LOG_FILE"
    exit 1
  fi
}

main "$@"
```

## 26.3 Java 服务 stop.sh

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

APP_NAME="${APP_NAME:-log-api}"
APP_HOME="${APP_HOME:-/opt/log-service/log-api}"
PID_FILE="${PID_FILE:-$APP_HOME/app.pid}"

log_info() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [INFO] $*"
}

log_warn() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [WARN] $*" >&2
}

is_running() {
  local pid="$1"
  kill -0 "$pid" 2>/dev/null
}

main() {
  if [[ ! -f "$PID_FILE" ]]; then
    log_warn "pid file not found: $PID_FILE"
    exit 0
  fi

  local pid
  pid="$(cat "$PID_FILE")"

  if ! is_running "$pid"; then
    log_warn "$APP_NAME is not running, pid=$pid"
    rm -f "$PID_FILE"
    exit 0
  fi

  log_info "stopping $APP_NAME, pid=$pid"
  kill "$pid"

  for _ in {1..30}; do
    if ! is_running "$pid"; then
      log_info "$APP_NAME stopped"
      rm -f "$PID_FILE"
      exit 0
    fi
    sleep 1
  done

  log_warn "$APP_NAME did not stop gracefully, force killing"
  kill -9 "$pid" || true
  rm -f "$PID_FILE"
}

main "$@"
```

## 26.4 restart.sh

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

"$SCRIPT_DIR/stop.sh"
"$SCRIPT_DIR/start.sh"
```

## 26.5 health-check.sh

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

APP_URL="${APP_URL:-http://localhost:8080/health}"
TIMEOUT="${TIMEOUT:-60}"
INTERVAL="${INTERVAL:-2}"

log_info() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [INFO] $*"
}

log_error() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [ERROR] $*" >&2
}

main() {
  local elapsed=0

  while (( elapsed < TIMEOUT )); do
    if curl -fsSL --connect-timeout 2 --max-time 5 "$APP_URL" >/dev/null; then
      log_info "health check passed: $APP_URL"
      exit 0
    fi

    log_info "waiting for service: $APP_URL"
    sleep "$INTERVAL"
    elapsed=$((elapsed + INTERVAL))
  done

  log_error "health check failed after ${TIMEOUT}s: $APP_URL"
  exit 1
}

main "$@"
```

## 26.6 deploy.sh 简化模板

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

APP_NAME="log-api"
APP_HOME="/opt/log-service/log-api"
RELEASE_DIR="$APP_HOME/releases"
CURRENT_LINK="$APP_HOME/current"
PACKAGE=""

usage() {
  cat <<EOF
Usage:
  $0 --package <package.tar.gz>

Options:
  --package   Deployment package
  -h,--help   Show help
EOF
}

log_info() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [INFO] $*"
}

log_error() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [ERROR] $*" >&2
}

parse_args() {
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --package)
        PACKAGE="${2:?--package requires a value}"
        shift 2
        ;;
      -h|--help)
        usage
        exit 0
        ;;
      *)
        log_error "unknown argument: $1"
        usage
        exit 1
        ;;
    esac
  done

  if [[ -z "$PACKAGE" ]]; then
    log_error "--package is required"
    usage
    exit 1
  fi
}

main() {
  parse_args "$@"

  if [[ ! -f "$PACKAGE" ]]; then
    log_error "package not found: $PACKAGE"
    exit 1
  fi

  local ts
  ts="$(date '+%Y%m%d%H%M%S')"
  local target_dir="$RELEASE_DIR/$ts"

  log_info "creating release dir: $target_dir"
  mkdir -p "$target_dir"

  log_info "extracting package"
  tar -zxf "$PACKAGE" -C "$target_dir"

  log_info "updating current link"
  ln -sfn "$target_dir" "$CURRENT_LINK"

  log_info "deployment completed: $APP_NAME -> $target_dir"
}

main "$@"
```

## 26.7 日志分析脚本：统计 ERROR 数量

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

LOG_FILE="${1:?Usage: $0 <log-file>}"

if [[ ! -f "$LOG_FILE" ]]; then
  echo "log file not found: $LOG_FILE" >&2
  exit 1
fi

echo "ERROR count:"
grep -c "ERROR" "$LOG_FILE" || true

echo
echo "Top exception lines:"
grep "Exception" "$LOG_FILE" | sort | uniq -c | sort -nr | head -n 20 || true
```

---

# 27. 学习路线与练习项目

## 27.1 第一阶段：语法基础

目标：能看懂和写简单脚本。

需要掌握：

- 变量
- 参数
- 条件判断
- 循环
- 函数
- 文件判断
- 退出码

练习：

1. 写一个 `hello.sh`，接收名字参数并打印。
2. 写一个 `check-file.sh`，判断文件是否存在。
3. 写一个 `batch-rename.sh`，批量修改文件名。

## 27.2 第二阶段：系统命令编排

目标：能完成开发日常自动化。

需要掌握：

- `grep`
- `awk`
- `sed`
- `find`
- `xargs`
- `curl`
- `jq`
- `tar`

练习：

1. 写一个日志统计脚本，统计 ERROR/WARN 数量。
2. 写一个接口健康检查脚本。
3. 写一个清理 30 天前日志的脚本。

## 27.3 第三阶段：工程化脚本

目标：写出质量高的脚本。

需要掌握：

- `set -Eeuo pipefail`
- `trap`
- 日志函数
- 参数解析
- `--help`
- `--dry-run`
- ShellCheck
- shfmt

练习：

1. 写一个 Java 服务 `start.sh`。
2. 写一个 Java 服务 `stop.sh`。
3. 写一个 `deploy.sh`。
4. 写一个 `health-check.sh`。

## 27.4 第四阶段：项目级自动化

目标：围绕真实项目构建自动化工具链。

练习：

1. 一键启动本地开发环境。
2. 一键构建所有模块。
3. 一键部署 log-service。
4. 一键检查 Kafka、Elasticsearch、Java 服务。
5. 一键备份和回滚服务版本。

---

# 28. Bash 常用速查表

## 28.1 脚本头

```bash
#!/usr/bin/env bash
set -Eeuo pipefail
```

## 28.2 获取目录

```bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
```

## 28.3 变量默认值

```bash
ENV="${ENV:-dev}"
PORT="${PORT:-8080}"
```

## 28.4 必填变量

```bash
APP_HOME="${APP_HOME:?APP_HOME is required}"
```

## 28.5 判断文件

```bash
[[ -f "$file" ]]
[[ -d "$dir" ]]
[[ -e "$path" ]]
```

## 28.6 判断字符串

```bash
[[ -z "$value" ]]
[[ -n "$value" ]]
[[ "$a" == "$b" ]]
```

## 28.7 判断数字

```bash
(( count > 10 ))
[[ "$count" -gt 10 ]]
```

## 28.8 遍历数组

```bash
for item in "${items[@]}"; do
  echo "$item"
done
```

## 28.9 读取文件

```bash
while IFS= read -r line; do
  echo "$line"
done < "$file"
```

## 28.10 日志函数

```bash
log_info() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [INFO] $*"
}

log_error() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] [ERROR] $*" >&2
}
```

## 28.11 检查命令是否存在

```bash
command -v java >/dev/null 2>&1
```

封装：

```bash
require_cmd() {
  local cmd="$1"
  command -v "$cmd" >/dev/null 2>&1 || {
    echo "missing command: $cmd" >&2
    exit 1
  }
}
```

## 28.12 curl 推荐写法

```bash
curl -fsSL --connect-timeout 3 --max-time 10 "$url"
```

## 28.13 jq 读取字段

```bash
jq -r '.status' response.json
```

## 28.14 安全删除

```bash
if [[ -z "$dir" || "$dir" == "/" ]]; then
  echo "unsafe dir: $dir" >&2
  exit 1
fi

rm -rf -- "$dir"
```

## 28.15 trap 清理

```bash
tmp_dir="$(mktemp -d)"
trap 'rm -rf "$tmp_dir"' EXIT
```

## 28.16 后台启动

```bash
nohup java -jar app.jar > app.log 2>&1 &
echo $! > app.pid
```

## 28.17 检查进程

```bash
kill -0 "$pid" 2>/dev/null
```

## 28.18 检查端口

```bash
lsof -i TCP:8080 -sTCP:LISTEN
```

## 28.19 调试

```bash
bash -x script.sh
```

## 28.20 质量检查

```bash
shellcheck script.sh
shfmt -w script.sh
```

---

# 附录 A：什么时候不要用 Bash

建议不要用 Bash 的场景：

- 逻辑超过几百行，函数很多，状态复杂。
- 需要复杂数据结构。
- 需要高质量单元测试。
- 需要跨平台兼容 Windows/Linux/macOS。
- 需要解析复杂 JSON/YAML/XML。
- 需要复杂错误恢复和事务逻辑。
- 多人长期维护，脚本逐渐变成“小系统”。

此时可以考虑：

| 场景 | 推荐语言 |
|---|---|
| 自动化脚本较复杂 | Python |
| 部署工具 / CLI 工具 | Go |
| 项目内部工具，与 Java 项目强相关 | Java / Kotlin |
| 前端项目工具链 | Node.js / TypeScript |

---

# 附录 B：推荐学习策略

不要只看语法，最好用真实任务驱动：

1. 先写一个能跑的脚本。
2. 再加参数解析。
3. 再加日志函数。
4. 再加错误处理。
5. 再加 `--help`。
6. 再用 ShellCheck 检查。
7. 最后用 shfmt 格式化。

一个脚本从“能用”进化到“好用”，通常就靠这几个动作。

---

# 附录 C：工程师版 Bash 能力自测

如果你能独立写出下面这些脚本，就可以认为 Bash 已经达到软件开发工程师日常够用水平：

- `start.sh`：启动服务，写 pid，输出日志。
- `stop.sh`：优雅停止服务，必要时强杀。
- `restart.sh`：重启服务。
- `deploy.sh`：解压包，切换版本，支持回滚。
- `health-check.sh`：检查端口、进程、HTTP 接口。
- `check-env.sh`：检查 Java、Docker、curl、jq 等依赖。
- `log-analyze.sh`：统计日志中的 ERROR、WARN、Top N 异常。
- `cleanup-log.sh`：清理历史日志。
- `backup.sh`：备份配置和数据。
- `init-dev-env.sh`：初始化本地开发环境。

做到这些，Bash 对你来说就不再是“命令堆砌”，而是一种可靠的工程化自动化工具。
