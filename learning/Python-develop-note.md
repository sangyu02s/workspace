# Python 项目开发核心知识学习文档

> 面向读者：**没有 Python 编程基础，但具备 Java 开发经验的工程师**  
> 目标：不追求“把 Python 所有语法学完”，而是掌握**项目开发中最重要、最常见、最值得反复使用的核心知识集**。  
> 建议版本：以 **Python 3.12+** 的现代写法为基线；阅读官方文档时以当前稳定版文档为准。  
> 学习建议：边读边写。每章至少亲手运行示例，并在一个小项目中持续使用。

---

## 目录

1. [先建立正确的 Python 心智模型](#1-先建立正确的-python-心智模型)
2. [开发环境、解释器、虚拟环境与包管理](#2-开发环境解释器虚拟环境与包管理)
3. [基础语法与代码结构](#3-基础语法与代码结构)
4. [变量、对象、引用与可变性](#4-变量对象引用与可变性)
5. [核心内置数据类型](#5-核心内置数据类型)
6. [四大核心容器：list、tuple、dict、set](#6-四大核心容器listtupledictset)
7. [条件、循环与模式匹配](#7-条件循环与模式匹配)
8. [函数：Python 项目代码的核心组织单位](#8-函数python-项目代码的核心组织单位)
9. [推导式、迭代器与生成器](#9-推导式迭代器与生成器)
10. [模块、包与 import 机制](#10-模块包与-import-机制)
11. [面向对象编程](#11-面向对象编程)
12. [dataclass、抽象基类与 Protocol](#12-dataclass抽象基类与-protocol)
13. [异常处理](#13-异常处理)
14. [文件、路径、JSON、CSV 与序列化](#14-文件路径jsoncsv-与序列化)
15. [上下文管理器 with](#15-上下文管理器-with)
16. [装饰器](#16-装饰器)
17. [类型提示 typing](#17-类型提示-typing)
18. [常用标准库](#18-常用标准库)
19. [日期时间与时区](#19-日期时间与时区)
20. [正则表达式](#20-正则表达式)
21. [日志 logging](#21-日志-logging)
22. [测试 pytest](#22-测试-pytest)
23. [并发：线程、进程与 asyncio](#23-并发线程进程与-asyncio)
24. [配置、环境变量与项目启动](#24-配置环境变量与项目启动)
25. [Python 项目结构与工程化](#25-python-项目结构与工程化)
26. [编码规范与可维护性实践](#26-编码规范与可维护性实践)
27. [性能意识与常见优化方向](#27-性能意识与常见优化方向)
28. [调试与问题定位](#28-调试与问题定位)
29. [Java 开发者最需要注意的差异](#29-java-开发者最需要注意的差异)
30. [建议的实战学习路径](#30-建议的实战学习路径)
31. [项目开发核心检查清单](#31-项目开发核心检查清单)
32. [推荐继续阅读的官方资料](#32-推荐继续阅读的官方资料)

---

# 1. 先建立正确的 Python 心智模型

Java 开发者学习 Python，最大的困难通常不是语法，而是**把 Java 的思维方式直接套到 Python 上**。

Python 代码看起来简单，但背后有一些非常重要的语言模型。

## 1.1 Python 是动态类型语言，但不是“没有类型”

Java：

```java
String name = "Alice";
int age = 20;
```

Python：

```python
name = "Alice"
age = 20
```

Python 中：

- `name` 本身没有固定类型；
- `"Alice"` 是 `str` 对象；
- `age` 绑定到一个 `int` 对象；
- 变量更准确地说是**名字 name**；
- 赋值行为是**名字绑定到对象**。

例如：

```python
value = 100
value = "hello"
```

这不是“变量的类型改变了”，更准确地说：

```text
第一次：
value ─────→ int 对象 100

第二次：
value ─────→ str 对象 "hello"
```

因此，理解 Python 时请优先记住：

> Python 中变量不是 Java 意义上的“有固定类型的存储槽”，而是指向对象的名字。

---

## 1.2 Python 几乎“一切皆对象”

下面这些都是对象：

```python
42
"hello"
[1, 2, 3]
{"name": "Tom"}
len
print
MyClass
```

函数也可以：

- 赋值给变量；
- 作为参数传递；
- 作为返回值；
- 放入容器。

```python
def add(a, b):
    return a + b


operation = add

print(operation(10, 20))
```

这为以下技术提供基础：

- 回调函数；
- 高阶函数；
- 装饰器；
- 依赖注入；
- 策略模式的轻量实现。

---

## 1.3 Python 强调“协议”而不是“继承层次”

Java 常见思路：

```text
实现某接口
    ↓
才能作为某种类型使用
```

Python 常见思路：

```text
只要对象提供需要的方法
    ↓
就可以使用
```

例如：

```python
def save(writer, content):
    writer.write(content)
```

`writer` 不一定继承某个指定基类。只要它拥有可调用的 `write()`，代码就可能工作。

这就是常说的：

> 鸭子类型：如果一个对象表现得像鸭子，就可以把它当鸭子使用。

现代项目中，为了增强静态检查能力，可以配合 `typing.Protocol` 明确这种结构化接口。

---

## 1.4 Python 的核心风格：简单、直接、可读

Java 项目中很自然的代码：

```java
public class UserUtils {
    public static String normalizeName(String name) {
        return name.trim().toLowerCase();
    }
}
```

Python 往往直接：

```python
def normalize_name(name: str) -> str:
    return name.strip().lower()
```

不要为了“面向对象”而创建大量没有状态的类。

Python 项目中常见的组织优先级：

```text
简单函数
    ↓
模块
    ↓
类
    ↓
复杂的设计模式
```

而不是一开始就：

```text
Interface
AbstractFactory
Manager
Handler
Processor
Provider
ServiceImpl
```

Python 同样适合大型工程，但更强调：

> 复杂度应该在真正需要时出现，而不是提前制造。

---

# 2. 开发环境、解释器、虚拟环境与包管理

这是进入项目开发前必须掌握的第一组工程知识。

---

## 2.1 检查 Python

macOS / Linux：

```bash
python3 --version
```

Windows：

```powershell
py --version
```

也可以：

```bash
python --version
```

项目中最重要的是明确：

1. 当前运行的是哪个 Python；
2. Python 版本是什么；
3. 第三方包安装到了哪个环境；
4. IDE 使用的是哪个解释器。

排查环境问题时常用：

```bash
python --version
python -c "import sys; print(sys.executable)"
python -m pip --version
```

---

## 2.2 解释器与源码执行

假设：

```python
# hello.py
print("hello")
```

运行：

```bash
python hello.py
```

Python 项目最常见的问题之一是：

```text
终端里的 python
≠
IDE 使用的 python
≠
pip 安装包时对应的 python
```

因此推荐：

```bash
python -m pip install requests
```

而不是盲目使用：

```bash
pip install requests
```

前者能更清晰地表达：

> 使用“当前这个 Python 解释器”对应的 pip。

---

## 2.3 虚拟环境 venv

Java 开发者可以把虚拟环境粗略理解为：

```text
每个项目拥有一个隔离的 Python 运行依赖环境
```

创建：

```bash
python -m venv .venv
```

macOS / Linux 激活：

```bash
source .venv/bin/activate
```

Windows PowerShell：

```powershell
.venv\Scripts\Activate.ps1
```

退出：

```bash
deactivate
```

推荐项目结构：

```text
my-project/
├── .venv/          # 不提交 Git
├── src/
├── tests/
├── pyproject.toml
└── README.md
```

`.gitignore`：

```gitignore
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.mypy_cache/
.ruff_cache/
.coverage
dist/
build/
```

### 核心原则

> 一个项目一个隔离环境，不要把业务项目依赖全部安装到系统 Python。

---

## 2.4 安装第三方依赖

```bash
python -m pip install requests
```

查看：

```bash
python -m pip list
```

查看某个包：

```bash
python -m pip show requests
```

卸载：

```bash
python -m pip uninstall requests
```

---

## 2.5 requirements.txt 与 pyproject.toml

传统项目常见：

```text
requirements.txt
```

示例：

```text
requests==2.32.3
pytest==8.3.5
```

安装：

```bash
python -m pip install -r requirements.txt
```

现代项目更应该理解：

```text
pyproject.toml
```

它可以承载：

- 项目元数据；
- 运行依赖；
- 构建系统；
- 开发工具配置；
- 测试工具配置；
- 格式化与静态检查配置。

一个最小示意：

```toml
[build-system]
requires = ["setuptools>=75"]
build-backend = "setuptools.build_meta"

[project]
name = "demo-service"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = [
    "requests>=2.32,<3",
]

[project.optional-dependencies]
dev = [
    "pytest>=8",
]
```

项目开发阶段需要知道：

> 虚拟环境负责“隔离”，依赖配置负责“声明”，锁定机制负责“复现”。

三者不是同一个概念。

---

# 3. 基础语法与代码结构

## 3.1 缩进就是语法

Java：

```java
if (age >= 18) {
    System.out.println("adult");
}
```

Python：

```python
if age >= 18:
    print("adult")
```

Python 使用缩进表示代码块。

标准惯例：

```text
4 个空格
```

不要混合 Tab 和空格。

---

## 3.2 注释

单行：

```python
# 查询用户
user = get_user(user_id)
```

函数、类和模块说明使用 docstring：

```python
def calculate_total(price: float, count: int) -> float:
    """计算商品总价。"""
    return price * count
```

复杂一些：

```python
def load_config(path: str) -> dict:
    """
    读取 JSON 配置文件。

    Args:
        path: 配置文件路径。

    Returns:
        解析后的配置字典。

    Raises:
        FileNotFoundError: 文件不存在。
        ValueError: JSON 内容非法。
    """
```

不要写无意义注释：

```python
# age 加 1
age += 1
```

应该写“为什么”，而不是复述“做了什么”。

---

## 3.3 多行语句

推荐使用括号：

```python
result = (
    first_value
    + second_value
    + third_value
)
```

函数调用：

```python
create_user(
    username="alice",
    email="alice@example.com",
    enabled=True,
)
```

尾随逗号在 Python 项目里很常见，它有利于：

- Git diff 更清晰；
- 自动格式化；
- 后续添加元素。

---

## 3.4 命名习惯

| 对象 | 常见命名 |
|---|---|
| 变量 | `user_name` |
| 函数 | `get_user` |
| 类 | `UserService` |
| 常量 | `MAX_RETRY_COUNT` |
| 内部实现 | `_load_internal_config` |
| 模块 | `user_service.py` |

Java：

```java
getUserById
```

Python：

```python
get_user_by_id
```

---

# 4. 变量、对象、引用与可变性

这是 Python 最重要的基础知识之一。

---

## 4.1 赋值不是复制对象

```python
a = [1, 2, 3]
b = a

b.append(4)

print(a)
```

输出：

```text
[1, 2, 3, 4]
```

因为：

```text
a ─────┐
       ├──→ 同一个 list 对象
b ─────┘
```

如果需要浅复制：

```python
b = a.copy()
```

或者：

```python
b = list(a)
```

---

## 4.2 可变对象与不可变对象

常见不可变对象：

- `int`
- `float`
- `bool`
- `str`
- `tuple`
- `frozenset`

常见可变对象：

- `list`
- `dict`
- `set`
- 大多数自定义类实例

例如：

```python
name = "alice"
name.upper()
print(name)
```

仍然输出：

```text
alice
```

因为字符串不可变。正确写法：

```python
name = name.upper()
```

---

## 4.3 `==` 与 `is`

`==`：

> 比较值是否相等。

`is`：

> 比较是否是同一个对象。

```python
a = [1, 2]
b = [1, 2]

print(a == b)  # True
print(a is b)  # False
```

判断 `None` 应写：

```python
if value is None:
    ...
```

而不是：

```python
if value == None:
    ...
```

项目中原则：

- 值比较：`==`
- 单例对象比较，例如 `None`：`is`

---

## 4.4 浅复制与深复制

```python
import copy

source = {
    "user": {
        "name": "Alice",
    }
}

shallow = copy.copy(source)
deep = copy.deepcopy(source)
```

浅复制：

```text
复制外层容器
嵌套对象仍共享
```

深复制：

```text
递归复制嵌套对象
```

但不要把 `deepcopy()` 当通用解决方案。大型对象图中可能：

- 很慢；
- 复制不需要复制的对象；
- 隐藏设计问题。

更推荐明确构建新对象。

---

# 5. 核心内置数据类型

## 5.1 int

```python
count = 10
```

Python 整数不像 Java `int` 那样固定为 32 位范围。

常见转换：

```python
value = int("123")
```

带进制：

```python
binary = int("1010", 2)
hex_value = int("ff", 16)
```

---

## 5.2 float

```python
price = 19.99
```

浮点数仍存在精度问题：

```python
print(0.1 + 0.2)
```

结果不是精确的 `0.3`。

涉及金额时不要直接依赖二进制浮点数做精确计算，可使用：

```python
from decimal import Decimal

price = Decimal("19.99")
count = 3

total = price * count
```

注意：

```python
Decimal("0.1")
```

优于：

```python
Decimal(0.1)
```

因为后者已经接收了浮点误差。

---

## 5.3 bool

```python
enabled = True
deleted = False
```

Python 中以下值通常被视为假：

```python
None
False
0
0.0
""
[]
{}
set()
```

因此：

```python
if users:
    print("存在用户")
```

比：

```python
if len(users) > 0:
    print("存在用户")
```

更符合 Python 风格。

但要注意：

```python
if value:
```

会把 `0`、空字符串、空容器、`None` 都视为假。

如果业务需要区分：

```python
if value is None:
```

就不要使用简单真值判断。

---

## 5.4 str

字符串：

```python
name = "Alice"
message = 'hello'
```

多行：

```python
text = """
第一行
第二行
"""
```

常用操作：

```python
text.strip()
text.lower()
text.upper()
text.startswith("abc")
text.endswith(".json")
text.replace("old", "new")
text.split(",")
",".join(items)
```

判断：

```python
"abc" in text
```

### f-string

推荐：

```python
user_id = 1001
message = f"user_id={user_id}"
```

格式化：

```python
price = 12.3456

print(f"{price:.2f}")
```

补零：

```python
number = 7

print(f"{number:04d}")
```

输出：

```text
0007
```

---

## 5.5 bytes

网络、文件、压缩、加密场景经常遇到：

```python
data = b"hello"
```

字符串转字节：

```python
text = "你好"
data = text.encode("utf-8")
```

字节转字符串：

```python
text = data.decode("utf-8")
```

核心关系：

```text
str
  │ encode
  ▼
bytes
  │ decode
  ▼
str
```

Java 开发者要牢记：

> 文本与字节是不同概念。网络和二进制文件通常处理 bytes，业务文本通常处理 str。

---

## 5.6 None

`None` 类似 Java 的 `null`，但它是一个对象。

```python
result = None
```

判断：

```python
if result is None:
    ...
```

类型提示：

```python
def find_user(user_id: int) -> User | None:
    ...
```

表示可能返回：

```text
User
或
None
```

---

# 6. 四大核心容器：list、tuple、dict、set

这四种容器是 Python 项目开发的高频知识。

---

## 6.1 list：有序可变序列

```python
users = ["Alice", "Bob", "Tom"]
```

访问：

```python
users[0]
users[-1]
```

切片：

```python
users[0:2]
users[:2]
users[1:]
users[::-1]
```

新增：

```python
users.append("Jack")
```

批量追加：

```python
users.extend(["A", "B"])
```

插入：

```python
users.insert(1, "New")
```

删除：

```python
users.remove("Bob")
```

按下标删除并返回：

```python
user = users.pop()
user = users.pop(0)
```

排序：

```python
numbers.sort()
```

返回新列表：

```python
sorted_numbers = sorted(numbers)
```

按字段：

```python
users = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 20},
]

users.sort(key=lambda user: user["age"])
```

### 项目场景

`list` 常用于：

- API 返回结果集合；
- 数据库查询结果；
- 批处理任务；
- 配置中的顺序列表；
- 工作队列的简单表示。

---

## 6.2 tuple：不可变序列

```python
point = (10, 20)
```

解包：

```python
x, y = point
```

函数返回多个值：

```python
def parse_address(address: str) -> tuple[str, int]:
    host, port = address.split(":")
    return host, int(port)


host, port = parse_address("127.0.0.1:8080")
```

实际上返回的是 tuple。

交换变量：

```python
a, b = b, a
```

### 什么时候使用 tuple

当数据：

- 顺序固定；
- 元素数量稳定；
- 语义上不应该修改；

可以考虑 tuple。

但如果字段较多：

```python
user = ("Alice", 20, True, "admin")
```

可读性很差。

应使用：

- `dataclass`
- `NamedTuple`
- 普通类

---

## 6.3 dict：项目开发最重要的数据结构之一

```python
user = {
    "id": 1001,
    "name": "Alice",
    "enabled": True,
}
```

访问：

```python
user["name"]
```

不存在会抛出：

```text
KeyError
```

安全读取：

```python
name = user.get("name")
```

提供默认值：

```python
role = user.get("role", "guest")
```

新增或修改：

```python
user["age"] = 20
```

删除：

```python
del user["age"]
```

安全弹出：

```python
age = user.pop("age", None)
```

遍历：

```python
for key in user:
    print(key)
```

键值：

```python
for key, value in user.items():
    print(key, value)
```

键：

```python
user.keys()
```

值：

```python
user.values()
```

合并：

```python
base = {"host": "127.0.0.1", "port": 8080}
override = {"port": 9090}

config = base | override
```

结果：

```python
{
    "host": "127.0.0.1",
    "port": 9090,
}
```

### 项目场景

`dict` 高频用于：

- JSON 数据；
- 配置；
- HTTP 参数；
- 数据索引；
- 缓存；
- 快速映射；
- 数据聚合。

例如建立索引：

```python
users = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"},
]

user_by_id = {
    user["id"]: user
    for user in users
}
```

这样：

```python
user_by_id[2]
```

可以快速定位。

---

## 6.4 set：无序去重集合

```python
roles = {"admin", "user", "guest"}
```

添加：

```python
roles.add("operator")
```

删除：

```python
roles.discard("guest")
```

`discard()` 删除不存在元素不会报错。

去重：

```python
unique_ids = set(user_ids)
```

集合运算：

```python
a = {1, 2, 3}
b = {3, 4, 5}

a | b  # 并集
a & b  # 交集
a - b  # 差集
a ^ b  # 对称差集
```

项目场景：

```python
required_permissions = {"read", "write"}
user_permissions = {"read", "write", "delete"}

if required_permissions <= user_permissions:
    print("权限满足")
```

---

## 6.5 如何选择容器

| 需求 | 推荐 |
|---|---|
| 有顺序、可重复、需要修改 | `list` |
| 固定结构、不可修改 | `tuple` |
| Key → Value 映射 | `dict` |
| 去重、成员判断、集合计算 | `set` |

一个非常实用的原则：

> 不要默认所有集合都使用 list。大量成员判断时，set 或 dict 往往更适合。

例如：

```python
allowed_ids = {1001, 1002, 1003}

if user_id in allowed_ids:
    ...
```

比在大列表里反复线性搜索更合适。

---

# 7. 条件、循环与模式匹配

## 7.1 if / elif / else

```python
if score >= 90:
    level = "A"
elif score >= 80:
    level = "B"
else:
    level = "C"
```

---

## 7.2 条件表达式

Java：

```java
String result = enabled ? "on" : "off";
```

Python：

```python
result = "on" if enabled else "off"
```

不要嵌套过多，否则可读性下降。

---

## 7.3 for 循环

Python 的 `for` 更接近 Java 增强 for：

```python
for user in users:
    print(user)
```

需要下标：

```python
for index, user in enumerate(users):
    print(index, user)
```

指定起点：

```python
for index, user in enumerate(users, start=1):
    print(index, user)
```

并行遍历：

```python
names = ["Alice", "Bob"]
scores = [90, 80]

for name, score in zip(names, scores):
    print(name, score)
```

---

## 7.4 range

```python
for i in range(5):
    print(i)
```

得到：

```text
0 1 2 3 4
```

范围：

```python
range(1, 5)
```

得到：

```text
1 2 3 4
```

步长：

```python
range(0, 10, 2)
```

---

## 7.5 while

```python
retry = 0

while retry < 3:
    try:
        execute()
        break
    except TemporaryError:
        retry += 1
```

注意避免无限循环。

---

## 7.6 break / continue

```python
for item in items:
    if item is None:
        continue

    if item.is_finished:
        break

    process(item)
```

---

## 7.7 for-else

Python 特有且容易误解：

```python
for user in users:
    if user.id == target_id:
        found = user
        break
else:
    found = None
```

`else` 在：

```text
循环正常结束且没有 break
```

时执行。

项目中不要滥用。如果团队不熟悉该语法，简单明确的写法通常更好。

---

## 7.8 match / case

Python 提供结构化模式匹配：

```python
def handle_event(event: dict) -> None:
    match event:
        case {"type": "created", "id": user_id}:
            print(f"created: {user_id}")

        case {"type": "deleted", "id": user_id}:
            print(f"deleted: {user_id}")

        case _:
            print("unknown event")
```

适合：

- 事件类型分发；
- 协议消息解析；
- AST；
- 结构固定的数据分支。

简单条件不要为了使用新语法而使用 `match`。

---

# 8. 函数：Python 项目代码的核心组织单位

## 8.1 基本定义

```python
def add(a: int, b: int) -> int:
    return a + b
```

调用：

```python
result = add(10, 20)
```

---

## 8.2 位置参数与关键字参数

```python
def create_user(name: str, age: int, enabled: bool) -> None:
    ...
```

位置调用：

```python
create_user("Alice", 20, True)
```

关键字调用：

```python
create_user(
    name="Alice",
    age=20,
    enabled=True,
)
```

项目中参数较多时推荐关键字调用，可读性明显更好。

---

## 8.3 默认参数

```python
def connect(host: str, port: int = 8080) -> None:
    ...
```

调用：

```python
connect("127.0.0.1")
connect("127.0.0.1", 9090)
```

### 非常重要：不要使用可变对象作为默认值

错误：

```python
def add_item(item, items=[]):
    items.append(item)
    return items
```

默认参数对象在函数定义时创建，不会每次调用重新创建。

正确：

```python
def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items
```

现代类型写法：

```python
def add_item(
    item: str,
    items: list[str] | None = None,
) -> list[str]:
    if items is None:
        items = []

    items.append(item)
    return items
```

这是 Python 面试和真实项目都非常常见的坑。

---

## 8.4 仅关键字参数

```python
def request(
    url: str,
    *,
    timeout: float = 5.0,
    verify_ssl: bool = True,
) -> None:
    ...
```

必须：

```python
request(
    "https://example.com",
    timeout=3.0,
    verify_ssl=True,
)
```

不能：

```python
request("https://example.com", 3.0, True)
```

对于公共 API，非常推荐使用仅关键字参数提高可读性。

---

## 8.5 `*args`

接收任意数量位置参数：

```python
def total(*values: int) -> int:
    return sum(values)
```

调用：

```python
total(1, 2, 3)
```

函数内部：

```python
values
```

是 tuple。

---

## 8.6 `**kwargs`

接收任意关键字参数：

```python
def print_config(**config):
    for key, value in config.items():
        print(key, value)
```

调用：

```python
print_config(
    host="127.0.0.1",
    port=8080,
)
```

内部 `config` 是 dict。

---

## 8.7 参数解包

```python
values = [10, 20]

result = add(*values)
```

字典解包：

```python
config = {
    "host": "127.0.0.1",
    "port": 8080,
}

connect(**config)
```

---

## 8.8 lambda

```python
users.sort(key=lambda user: user.age)
```

适合：

- 简单的一次性函数；
- 排序 key；
- 简单回调。

不适合：

```python
complex_handler = lambda x: ...
```

复杂逻辑应使用正常函数。

---

## 8.9 函数是对象

```python
def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


operations = {
    "add": add,
    "multiply": multiply,
}

result = operations["add"](10, 20)
```

这种写法可以替代一些冗长的：

```text
if type == ...
elif type == ...
elif type == ...
```

---

## 8.10 作用域：LEGB

Python 查找名字的顺序：

```text
Local
Enclosing
Global
Built-in
```

示例：

```python
value = "global"


def outer():
    value = "enclosing"

    def inner():
        value = "local"
        print(value)

    inner()
```

不要大量使用：

```python
global
```

全局可变状态会让：

- 测试困难；
- 并发问题增加；
- 依赖关系隐藏；
- 模块耦合增强。

更好的方式：

- 函数参数；
- 类实例；
- 显式配置对象；
- 依赖注入。

---

# 9. 推导式、迭代器与生成器

这是 Python 与 Java 编码体验差异非常明显的一组知识。

---

## 9.1 列表推导式

普通写法：

```python
result = []

for number in numbers:
    if number % 2 == 0:
        result.append(number * 2)
```

推导式：

```python
result = [
    number * 2
    for number in numbers
    if number % 2 == 0
]
```

推荐原则：

> 简单的映射 + 简单过滤适合推导式；复杂业务逻辑不要塞进一行。

---

## 9.2 dict 推导式

```python
user_by_id = {
    user.id: user
    for user in users
}
```

---

## 9.3 set 推导式

```python
unique_domains = {
    email.split("@")[1]
    for email in emails
}
```

---

## 9.4 iterable 与 iterator

可迭代对象：

```python
list
tuple
dict
set
str
文件对象
生成器
```

获取迭代器：

```python
iterator = iter([1, 2, 3])
```

逐个获取：

```python
next(iterator)
```

直到抛出：

```text
StopIteration
```

`for` 循环内部就是基于迭代协议工作的。

---

## 9.5 生成器 generator

```python
def read_numbers():
    yield 1
    yield 2
    yield 3
```

调用：

```python
numbers = read_numbers()
```

此时函数体不会像普通函数一样一次性返回所有数据。

逐步消费：

```python
for number in numbers:
    print(number)
```

### 生成器的核心价值

普通列表：

```python
def load_all_lines(path):
    with open(path, encoding="utf-8") as file:
        return file.readlines()
```

会一次性将所有行放入内存。

生成器：

```python
def iter_lines(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield line.rstrip("\n")
```

逐行消费，适合：

- 大文件；
- 数据流；
- 批处理；
- pipeline；
- 无限序列。

---

## 9.6 生成器表达式

```python
squares = (
    number * number
    for number in numbers
)
```

注意：

```python
[]
```

是列表推导式，立即创建列表。

```python
()
```

在这种语境下是生成器表达式，延迟产生数据。

---

## 9.7 常用迭代工具

### any

```python
has_admin = any(
    user.role == "admin"
    for user in users
)
```

### all

```python
all_enabled = all(
    user.enabled
    for user in users
)
```

### sum

```python
total = sum(order.amount for order in orders)
```

### max / min

```python
latest_user = max(
    users,
    key=lambda user: user.created_at,
)
```

---

# 10. 模块、包与 import 机制

## 10.1 模块是什么

一个 `.py` 文件通常就是一个模块。

```text
calculator.py
```

内容：

```python
def add(a, b):
    return a + b
```

其他文件：

```python
from calculator import add

print(add(1, 2))
```

---

## 10.2 包是什么

目录：

```text
app/
├── __init__.py
├── service/
│   ├── __init__.py
│   └── user_service.py
└── repository/
    ├── __init__.py
    └── user_repository.py
```

导入：

```python
from app.service.user_service import UserService
```

---

## 10.3 推荐的 import 风格

标准库：

```python
from pathlib import Path
import json
import logging
```

第三方库：

```python
import requests
import pytest
```

项目内部：

```python
from app.domain.user import User
from app.repository.user_repository import UserRepository
```

通常按：

```text
标准库

第三方库

项目内部模块
```

分组。

---

## 10.4 不推荐星号导入

不要：

```python
from module import *
```

问题：

- 名字来源不清晰；
- 可能覆盖已有名称；
- IDE 和静态分析困难；
- 阅读代码成本高。

---

## 10.5 `__name__ == "__main__"`

```python
def main() -> None:
    print("application started")


if __name__ == "__main__":
    main()
```

当文件直接执行：

```bash
python app.py
```

条件成立。

当它被 import 时：

```python
import app
```

不会自动执行 `main()`。

这是脚本入口的基础模式。

---

## 10.6 import 不是简单文本包含

模块第一次 import 时，其顶层代码会执行。

例如：

```python
# config.py
print("loading config")
```

第一次：

```python
import config
```

会执行。

因此：

> 模块顶层不要放昂贵的网络调用、复杂初始化或不可控副作用。

不推荐：

```python
db = connect_to_database()
remote_config = fetch_remote_config()
```

更可控：

```python
def create_app():
    db = connect_to_database()
    ...
```

---

## 10.7 循环依赖

例如：

```text
service.py import repository.py
repository.py import service.py
```

容易出现循环导入。

解决方向：

1. 重新划分职责；
2. 提取共同模型到独立模块；
3. 依赖抽象；
4. 必要时局部 import，但不应把它当第一解决方案。

---

# 11. 面向对象编程

Python 支持面向对象，但写法比 Java 更轻量。

---

## 11.1 定义类

```python
class User:
    def __init__(self, user_id: int, name: str):
        self.user_id = user_id
        self.name = name

    def display_name(self) -> str:
        return f"{self.user_id}:{self.name}"
```

创建：

```python
user = User(1001, "Alice")
```

调用：

```python
user.display_name()
```

---

## 11.2 self 是什么

Java：

```java
this.name
```

Python：

```python
self.name
```

区别：

- `self` 是显式参数；
- 调用时不手工传入。

```python
user.display_name()
```

可以理解为类似：

```python
User.display_name(user)
```

---

## 11.3 实例属性与类属性

```python
class User:
    category = "normal"

    def __init__(self, name: str):
        self.name = name
```

`category`：

```text
类属性
```

`name`：

```text
实例属性
```

不要把可变对象随意放在类属性上：

```python
class User:
    tags = []
```

这样多个实例会共享同一个列表。

---

## 11.4 实例方法、类方法、静态方法

### 实例方法

```python
class User:
    def display(self):
        return self.name
```

依赖实例状态。

### 类方法

```python
class User:
    def __init__(self, name: str):
        self.name = name

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        return cls(name=data["name"])
```

调用：

```python
user = User.from_dict({"name": "Alice"})
```

常用于：

- 工厂方法；
- 多种构造方式。

### 静态方法

```python
class User:
    @staticmethod
    def validate_name(name: str) -> bool:
        return bool(name.strip())
```

但请思考：

> 如果方法既不需要实例，也不需要类，它是否应该直接做成模块函数？

---

## 11.5 property

```python
class Product:
    def __init__(self, price: float, count: int):
        self.price = price
        self.count = count

    @property
    def total(self) -> float:
        return self.price * self.count
```

使用：

```python
product.total
```

不是：

```python
product.total()
```

适合：

- 计算属性；
- 保持属性式 API；
- 封装读取逻辑。

不要把昂贵 I/O 隐藏在 property 中：

```python
@property
def user(self):
    return query_database()
```

调用者会误以为只是轻量字段访问。

---

## 11.6 继承

```python
class Animal:
    def speak(self) -> str:
        raise NotImplementedError


class Dog(Animal):
    def speak(self) -> str:
        return "wang"
```

调用父类：

```python
class Child(Parent):
    def __init__(self):
        super().__init__()
```

Python 支持多继承，但业务项目中应谨慎使用。

---

## 11.7 魔术方法

常见：

```text
__init__       初始化
__repr__       调试表示
__str__        用户可读字符串
__len__        len(obj)
__iter__       迭代
__enter__      with 进入
__exit__       with 退出
__eq__         ==
__hash__       hash
```

示例：

```python
class User:
    def __init__(self, user_id: int, name: str):
        self.user_id = user_id
        self.name = name

    def __repr__(self) -> str:
        return (
            f"User(user_id={self.user_id!r}, "
            f"name={self.name!r})"
        )
```

---

## 11.8 组合优于滥用继承

项目中更常见：

```python
class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository
```

而不是为了代码复用构造很深的继承体系。

推荐思考顺序：

```text
函数能否解决？
    ↓
组合能否解决？
    ↓
确实存在 is-a 关系时再考虑继承
```

---

# 12. dataclass、抽象基类与 Protocol

## 12.1 dataclass

对于“主要用于承载数据”的类：

```python
from dataclasses import dataclass


@dataclass
class User:
    user_id: int
    name: str
    enabled: bool = True
```

自动生成常见方法。

使用：

```python
user = User(
    user_id=1001,
    name="Alice",
)
```

打印：

```text
User(user_id=1001, name='Alice', enabled=True)
```

比较：

```python
User(1, "A") == User(1, "A")
```

通常为 `True`。

---

## 12.2 不可变 dataclass

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Endpoint:
    host: str
    port: int
```

适合：

- 值对象；
- 配置快照；
- 不希望被意外修改的领域对象。

---

## 12.3 default_factory

错误倾向：

```python
@dataclass
class User:
    tags: list[str] = []
```

应该：

```python
from dataclasses import dataclass, field


@dataclass
class User:
    tags: list[str] = field(default_factory=list)
```

本质原因仍然是：

> 不要共享可变默认对象。

---

## 12.4 ABC 抽象基类

```python
from abc import ABC, abstractmethod


class UserRepository(ABC):

    @abstractmethod
    def find_by_id(self, user_id: int):
        raise NotImplementedError
```

实现：

```python
class MysqlUserRepository(UserRepository):

    def find_by_id(self, user_id: int):
        ...
```

适合：

- 明确运行时继承约束；
- 框架式设计；
- 共享部分基础实现。

---

## 12.5 Protocol

```python
from typing import Protocol


class Writer(Protocol):
    def write(self, content: str) -> None:
        ...


def export_report(writer: Writer, content: str) -> None:
    writer.write(content)
```

调用方不必显式：

```python
class Xxx(Writer)
```

只要结构满足即可。

对于 Java 开发者可以粗略理解：

```text
Java interface
+
Python 鸭子类型
+
静态类型检查
```

的结合。

---

# 13. 异常处理

异常处理是项目开发核心能力。

---

## 13.1 基本结构

```python
try:
    result = int(text)
except ValueError:
    result = 0
```

---

## 13.2 捕获具体异常

不推荐：

```python
try:
    ...
except Exception:
    pass
```

更不推荐裸捕获：

```python
try:
    ...
except:
    pass
```

这会：

- 隐藏真实错误；
- 让问题悄悄发生；
- 降低可观察性；
- 让系统处于错误状态但继续运行。

推荐：

```python
try:
    config = load_config(path)
except FileNotFoundError:
    ...
except PermissionError:
    ...
```

---

## 13.3 else

```python
try:
    value = parse_value(text)
except ValueError:
    handle_invalid_value()
else:
    save(value)
```

`else` 在没有异常时执行。

价值：

> 减少 try 块范围，避免误捕获不该捕获的异常。

---

## 13.4 finally

```python
connection = create_connection()

try:
    execute(connection)
finally:
    connection.close()
```

但资源释放通常更推荐 `with`。

---

## 13.5 主动抛出异常

```python
def withdraw(balance: int, amount: int) -> int:
    if amount <= 0:
        raise ValueError("amount must be positive")

    if amount > balance:
        raise InsufficientBalanceError(
            f"balance={balance}, amount={amount}"
        )

    return balance - amount
```

---

## 13.6 自定义异常

```python
class ApplicationError(Exception):
    """应用异常基类。"""


class UserNotFoundError(ApplicationError):
    """用户不存在。"""


class PermissionDeniedError(ApplicationError):
    """权限不足。"""
```

项目中可以建立异常层次：

```text
Exception
└── ApplicationError
    ├── ValidationError
    ├── ResourceNotFoundError
    └── ExternalServiceError
```

不要为每个小问题都创建异常类，但关键业务边界值得表达。

---

## 13.7 异常链

```python
try:
    data = json.loads(text)
except json.JSONDecodeError as exc:
    raise ConfigError(
        "invalid application config"
    ) from exc
```

`from exc` 保留原始异常原因。

这对项目排查非常重要：

```text
业务异常
    caused by
底层 JSON 解析异常
```

---

## 13.8 分层处理原则

假设：

```text
API 层
↓
Service
↓
Repository
↓
数据库驱动
```

不要每层都：

```python
try:
    ...
except Exception:
    logger.exception("error")
    raise
```

否则同一个异常会打印多次重复日志。

更好的思想：

- 底层：只转换有意义的技术异常；
- 业务层：补充业务语义；
- 边界层：统一转换 HTTP 响应、CLI 错误码等；
- 日志：在最合适的边界记录一次完整上下文。

---

# 14. 文件、路径、JSON、CSV 与序列化

## 14.1 pathlib

现代 Python 项目推荐：

```python
from pathlib import Path
```

路径：

```python
config_path = Path("config") / "app.json"
```

判断：

```python
config_path.exists()
config_path.is_file()
config_path.is_dir()
```

创建目录：

```python
Path("data/output").mkdir(
    parents=True,
    exist_ok=True,
)
```

读取文本：

```python
content = config_path.read_text(
    encoding="utf-8"
)
```

写入：

```python
config_path.write_text(
    "hello",
    encoding="utf-8",
)
```

遍历：

```python
for path in Path("logs").glob("*.log"):
    print(path)
```

递归：

```python
for path in Path(".").rglob("*.py"):
    print(path)
```

---

## 14.2 open

```python
with open(
    "data.txt",
    mode="r",
    encoding="utf-8",
) as file:
    content = file.read()
```

逐行：

```python
with open(
    "app.log",
    encoding="utf-8",
) as file:
    for line in file:
        process(line)
```

写：

```python
with open(
    "output.txt",
    mode="w",
    encoding="utf-8",
) as file:
    file.write("hello\n")
```

追加：

```python
mode="a"
```

二进制：

```python
mode="rb"
mode="wb"
```

---

## 14.3 JSON

```python
import json
```

字符串 → Python：

```python
data = json.loads(text)
```

Python → 字符串：

```python
text = json.dumps(data)
```

文件读取：

```python
with open(
    "config.json",
    encoding="utf-8",
) as file:
    config = json.load(file)
```

写入：

```python
with open(
    "output.json",
    mode="w",
    encoding="utf-8",
) as file:
    json.dump(
        data,
        file,
        ensure_ascii=False,
        indent=2,
    )
```

常见映射：

| JSON | Python |
|---|---|
| object | dict |
| array | list |
| string | str |
| number | int / float |
| true | True |
| false | False |
| null | None |

---

## 14.4 CSV

```python
import csv
```

读取：

```python
with open(
    "users.csv",
    encoding="utf-8",
    newline="",
) as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["name"])
```

写：

```python
with open(
    "users.csv",
    mode="w",
    encoding="utf-8",
    newline="",
) as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["id", "name"],
    )

    writer.writeheader()

    writer.writerow({
        "id": 1,
        "name": "Alice",
    })
```

---

## 14.5 pickle 要谨慎

`pickle` 可以序列化 Python 对象，但：

> 不要反序列化不可信来源的 pickle 数据。

对于跨语言、外部接口、长期存储，通常优先考虑：

- JSON；
- Protobuf；
- MessagePack；
- 数据库；
- 明确定义的数据格式。

---

# 15. 上下文管理器 with

`with` 是 Python 项目代码中非常重要的资源管理机制。

---

## 15.1 为什么需要 with

传统写法：

```python
file = open("data.txt")

try:
    content = file.read()
finally:
    file.close()
```

推荐：

```python
with open("data.txt") as file:
    content = file.read()
```

即使发生异常，也会执行资源清理。

---

## 15.2 常见使用场景

```text
文件
数据库事务
数据库连接
锁
临时目录
网络连接
测试资源
计时器
跟踪 span
```

例如锁：

```python
with lock:
    update_shared_state()
```

---

## 15.3 自定义上下文管理器

使用 `contextlib.contextmanager`：

```python
from contextlib import contextmanager


@contextmanager
def managed_resource():
    resource = acquire_resource()

    try:
        yield resource
    finally:
        release_resource(resource)
```

使用：

```python
with managed_resource() as resource:
    resource.execute()
```

核心思想：

```text
进入前准备
    ↓
yield 把资源交给 with 块
    ↓
退出后清理
```

---

# 16. 装饰器

装饰器不是入门最先学的语法，但在真实 Python 项目和框架中非常常见。

---

## 16.1 核心概念

函数是对象：

```python
def hello():
    print("hello")
```

可以：

```python
func = hello
func()
```

装饰器本质：

> 接收一个函数，返回一个增强后的函数。

---

## 16.2 最小示例

```python
def log_call(func):
    def wrapper():
        print("before")
        result = func()
        print("after")
        return result

    return wrapper
```

使用：

```python
@log_call
def hello():
    print("hello")
```

等价理解：

```python
hello = log_call(hello)
```

---

## 16.3 支持任意参数

```python
from functools import wraps


def log_call(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__}")

        return func(*args, **kwargs)

    return wrapper
```

`@wraps(func)` 很重要，用于保留原函数的：

- 名字；
- 文档；
- 元数据。

---

## 16.4 带参数的装饰器

```python
from functools import wraps


def retry(max_attempts: int):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None

            for _ in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except TemporaryError as exc:
                    last_error = exc

            raise last_error

        return wrapper

    return decorator
```

使用：

```python
@retry(max_attempts=3)
def call_remote_service():
    ...
```

真实项目中装饰器常用于：

- 路由注册；
- 权限检查；
- 重试；
- 缓存；
- 日志；
- 性能统计；
- 事务；
- 测试标记。

不要把复杂业务流程隐藏到过多装饰器层中，否则调用链难以理解。

---

# 17. 类型提示 typing

Python 是动态类型语言，但现代项目强烈建议使用类型提示。

---

## 17.1 基础类型

```python
name: str = "Alice"
age: int = 20
enabled: bool = True
score: float = 99.5
```

函数：

```python
def get_user_name(user_id: int) -> str:
    ...
```

---

## 17.2 容器类型

```python
user_ids: list[int]
user_by_id: dict[int, User]
roles: set[str]
point: tuple[int, int]
```

---

## 17.3 可空类型

```python
def find_user(user_id: int) -> User | None:
    ...
```

使用前：

```python
user = find_user(1001)

if user is None:
    raise UserNotFoundError()

print(user.name)
```

---

## 17.4 Union

```python
def parse_id(value: int | str) -> int:
    return int(value)
```

---

## 17.5 Callable

```python
from collections.abc import Callable


Handler = Callable[[str], None]


def register_handler(handler: Handler) -> None:
    ...
```

---

## 17.6 Iterable / Iterator / Sequence

当函数只需要遍历数据：

```python
from collections.abc import Iterable


def save_all(users: Iterable[User]) -> None:
    for user in users:
        save(user)
```

这样调用方可以传：

- list；
- tuple；
- generator；
- 其他 iterable。

比强制：

```python
list[User]
```

更灵活。

如果函数需要：

- `len()`；
- 下标访问；

可以使用：

```python
Sequence[User]
```

---

## 17.7 TypeAlias

```python
type UserId = int
type UserMap = dict[UserId, User]
```

也可以使用兼容旧版本的写法：

```python
UserId = int
UserMap = dict[UserId, User]
```

---

## 17.8 泛型

```python
from typing import TypeVar


T = TypeVar("T")


def first(items: list[T]) -> T:
    return items[0]
```

现代语法中也可能看到：

```python
def first[T](items: list[T]) -> T:
    return items[0]
```

项目使用哪一种，要根据最低 Python 版本决定。

---

## 17.9 类型提示不是运行时强制检查

```python
def add(a: int, b: int) -> int:
    return a + b
```

Python 运行时仍可能：

```python
add("a", "b")
```

得到：

```text
"ab"
```

类型提示主要服务于：

- IDE；
- 静态类型检查；
- 文档；
- 重构；
- 团队协作。

不要把它误解为 Java 编译期类型系统。

---

# 18. 常用标准库

Python 标准库非常丰富。项目开发不需要一次学完，但以下模块值得熟悉。

---

## 18.1 collections

### Counter

```python
from collections import Counter


counter = Counter([
    "INFO",
    "ERROR",
    "INFO",
])

print(counter["INFO"])
```

适合：

- 频次统计；
- 日志级别统计；
- 词频统计。

### defaultdict

```python
from collections import defaultdict


users_by_role = defaultdict(list)

for user in users:
    users_by_role[user.role].append(user)
```

不需要每次：

```python
if role not in users_by_role:
    users_by_role[role] = []
```

### deque

```python
from collections import deque


queue = deque()

queue.append(item)
item = queue.popleft()
```

适合双端队列。

不要用：

```python
list.pop(0)
```

实现高频队列操作。

---

## 18.2 itertools

用于构建迭代流水线。

例如链式连接：

```python
from itertools import chain


for item in chain(first_list, second_list):
    process(item)
```

分组前通常需要先排序：

```python
from itertools import groupby


users.sort(key=lambda user: user.role)

for role, group in groupby(
    users,
    key=lambda user: user.role,
):
    print(role, list(group))
```

---

## 18.3 functools

缓存：

```python
from functools import cache


@cache
def calculate(value: int) -> int:
    ...
```

有限缓存：

```python
from functools import lru_cache


@lru_cache(maxsize=128)
def load_data(key: str):
    ...
```

注意：

> 缓存改变内存占用与数据新鲜度，不能因为方便就随意添加。

---

## 18.4 pathlib

路径处理，前面已重点介绍。

---

## 18.5 os

环境变量：

```python
import os


db_host = os.getenv(
    "DB_HOST",
    "127.0.0.1",
)
```

执行底层系统相关操作时仍经常使用 `os`。

---

## 18.6 sys

命令行参数：

```python
import sys

print(sys.argv)
```

退出码：

```python
sys.exit(1)
```

解释器信息：

```python
sys.version
sys.executable
sys.path
```

---

## 18.7 subprocess

运行外部命令：

```python
import subprocess


result = subprocess.run(
    ["ip", "addr"],
    capture_output=True,
    text=True,
    check=True,
)

print(result.stdout)
```

推荐参数列表：

```python
["ip", "addr"]
```

而不是拼接 shell 字符串。

对不可信输入尤其不要：

```python
subprocess.run(
    f"some-command {user_input}",
    shell=True,
)
```

否则可能造成命令注入。

---

## 18.8 argparse

简单 CLI：

```python
import argparse


parser = argparse.ArgumentParser()

parser.add_argument(
    "--port",
    type=int,
    default=8080,
)

args = parser.parse_args()

print(args.port)
```

适合：

- 运维脚本；
- 数据处理任务；
- CLI 工具；
- 服务启动参数。

---

## 18.9 enum

```python
from enum import Enum


class UserStatus(Enum):
    ACTIVE = "active"
    DISABLED = "disabled"
```

使用：

```python
status = UserStatus.ACTIVE
```

适合替代散落的魔法字符串：

```python
if status == "active":
```

---

# 19. 日期时间与时区

日期时间是非常容易出错的领域。

---

## 19.1 datetime

```python
from datetime import datetime


now = datetime.now()
```

UTC：

```python
from datetime import UTC, datetime


now = datetime.now(UTC)
```

推荐对跨系统时间使用明确时区。

---

## 19.2 naive 与 aware datetime

naive：

```python
datetime.now()
```

没有时区信息。

aware：

```python
datetime.now(UTC)
```

带时区。

项目中需要统一约定，例如：

```text
数据库和服务内部统一 UTC
展示层转换到用户时区
```

---

## 19.3 ISO 8601

输出：

```python
now.isoformat()
```

解析：

```python
datetime.fromisoformat(text)
```

系统接口中应优先使用明确、标准、带时区的时间表达方式。

---

## 19.4 zoneinfo

```python
from datetime import datetime
from zoneinfo import ZoneInfo


los_angeles = ZoneInfo(
    "America/Los_Angeles"
)

now = datetime.now(los_angeles)
```

不要自己维护：

```text
UTC+8
夏令时加 1 小时
```

这样的规则。

---

# 20. 正则表达式

正则适合模式匹配，但不应替代清晰的字符串处理逻辑。

---

## 20.1 基础

```python
import re


pattern = re.compile(
    r"\d{4}-\d{2}-\d{2}"
)

match = pattern.search(text)
```

---

## 20.2 常用 API

查找一个：

```python
re.search(pattern, text)
```

从开头匹配：

```python
re.match(pattern, text)
```

完整匹配：

```python
re.fullmatch(pattern, text)
```

查找全部：

```python
re.findall(pattern, text)
```

替换：

```python
re.sub(pattern, replacement, text)
```

---

## 20.3 使用 raw string

推荐：

```python
r"\d+\.\d+"
```

避免反斜杠转义层次混乱。

---

## 20.4 命名分组

```python
pattern = re.compile(
    r"(?P<host>[^:]+):(?P<port>\d+)"
)

match = pattern.fullmatch(
    "127.0.0.1:8080"
)

host = match.group("host")
port = int(match.group("port"))
```

---

# 21. 日志 logging

项目开发不要使用大量 `print()` 代替日志。

---

## 21.1 获取 logger

每个模块：

```python
import logging


logger = logging.getLogger(__name__)
```

记录：

```python
logger.debug("debug message")
logger.info("service started")
logger.warning("retrying request")
logger.error("request failed")
logger.exception("unexpected error")
```

---

## 21.2 日志级别

```text
DEBUG
INFO
WARNING
ERROR
CRITICAL
```

建议理解：

- DEBUG：调试细节；
- INFO：正常业务生命周期事件；
- WARNING：异常但系统还能继续；
- ERROR：本次操作失败；
- CRITICAL：系统级严重故障。

---

## 21.3 logger.exception

在异常上下文中：

```python
try:
    process()
except Exception:
    logger.exception(
        "failed to process task"
    )
    raise
```

会包含 traceback。

不要：

```python
logger.error(str(exc))
```

然后丢失调用栈。

---

## 21.4 参数化日志

推荐：

```python
logger.info(
    "user created: user_id=%s",
    user_id,
)
```

而不是总是提前拼接：

```python
logger.info(
    f"user created: user_id={user_id}"
)
```

参数化日志可以推迟格式化工作，并符合 logging 常见使用习惯。

---

## 21.5 日志应记录什么

好日志：

```text
发生了什么
关键对象是谁
请求/任务标识是什么
结果是什么
耗时多久
异常原因是什么
```

例如：

```python
logger.info(
    "task completed: task_id=%s duration_ms=%s",
    task_id,
    duration_ms,
)
```

避免：

```python
logger.info("step 1")
logger.info("here")
logger.info("error")
```

---

## 21.6 不要记录敏感信息

避免记录：

- 密码；
- token；
- Cookie；
- 私钥；
- 完整身份证号；
- 不必要的个人敏感数据。

---

## 21.7 配置集中管理

应用代码中：

```python
logger = logging.getLogger(__name__)
```

入口处统一配置 handler、格式、级别。

不要每个模块都：

```python
logging.basicConfig(...)
```

在多模块应用中，logger 具有层次关系，统一配置更可控。

---

# 22. 测试 pytest

Python 标准库有 `unittest`，但许多项目更常使用 pytest。这里重点掌握 pytest 风格。

---

## 22.1 最小测试

```python
def add(a: int, b: int) -> int:
    return a + b
```

测试：

```python
def test_add():
    assert add(1, 2) == 3
```

运行：

```bash
pytest
```

或者：

```bash
python -m pytest
```

---

## 22.2 测试文件命名

常见：

```text
test_user_service.py
test_config.py
```

测试函数：

```python
def test_create_user():
    ...
```

---

## 22.3 测试异常

```python
import pytest


def test_invalid_amount():
    with pytest.raises(ValueError):
        withdraw(
            balance=100,
            amount=-1,
        )
```

---

## 22.4 fixture

```python
import pytest


@pytest.fixture
def user():
    return User(
        user_id=1,
        name="Alice",
    )
```

使用：

```python
def test_user_display_name(user):
    assert user.display_name() == "1:Alice"
```

fixture 适合管理：

- 测试数据；
- 临时目录；
- 数据库连接；
- 客户端；
- mock 服务；
- 初始化与清理。

---

## 22.5 参数化测试

```python
import pytest


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("1", 1),
        ("10", 10),
        ("100", 100),
    ],
)
def test_parse_int(value, expected):
    assert int(value) == expected
```

减少重复测试代码。

---

## 22.6 mock 的原则

mock 适合隔离：

- HTTP 服务；
- 数据库；
- 文件系统；
- 时间；
- 随机数；
- 消息系统。

但不要把整个内部系统全部 mock 掉。

否则测试只证明：

```text
mock 按照你写的方式返回了你指定的值
```

推荐测试金字塔思想：

```text
少量 E2E
适量集成测试
大量快速单元测试
```

---

## 22.7 测试什么

重点测试：

- 核心业务规则；
- 边界条件；
- 异常分支；
- 数据转换；
- 幂等性；
- 重试行为；
- 空值；
- 极端输入；
- 外部依赖失败。

不要追求“每个 getter 都测试”。

---

# 23. 并发：线程、进程与 asyncio

这是项目开发中最容易混淆的知识之一。

首先建立三个模型：

```text
线程 threading
    适合很多 I/O 并发场景

进程 multiprocessing
    适合 CPU 密集型并行

asyncio
    适合大量协作式异步 I/O
```

实际选择还与所用库、部署模型和 Python 运行时有关。

---

## 23.1 I/O 密集与 CPU 密集

I/O 密集：

- HTTP 请求；
- 数据库；
- 文件；
- Socket；
- 等待消息队列。

CPU 密集：

- 图像处理；
- 压缩计算；
- 大量数学计算；
- 编码；
- 复杂纯 Python 计算。

---

## 23.2 threading

```python
from concurrent.futures import ThreadPoolExecutor


def fetch(url: str) -> str:
    ...


with ThreadPoolExecutor(
    max_workers=10
) as executor:
    results = list(
        executor.map(fetch, urls)
    )
```

适合已有同步 I/O API 的并发调用。

### 线程安全问题

共享可变状态：

```python
counter = 0
```

多个线程修改时，需要考虑同步。

```python
from threading import Lock


lock = Lock()

with lock:
    update_shared_state()
```

更好的方式往往是：

- 减少共享状态；
- 消息传递；
- 队列；
- 不可变对象。

---

## 23.3 multiprocessing

```python
from concurrent.futures import ProcessPoolExecutor


def calculate(value: int) -> int:
    ...


with ProcessPoolExecutor() as executor:
    results = list(
        executor.map(
            calculate,
            values,
        )
    )
```

适合 CPU 密集任务。

注意：

- 进程创建有成本；
- 数据需要跨进程传递；
- 对象需要可序列化；
- 不适合非常小的任务频繁分发。

---

## 23.4 asyncio

定义异步函数：

```python
async def fetch_data():
    ...
```

等待异步操作：

```python
result = await fetch_data()
```

注意：

> `async def` 不等于自动并发。

串行：

```python
first = await fetch_one()
second = await fetch_two()
```

并发：

```python
import asyncio


first, second = await asyncio.gather(
    fetch_one(),
    fetch_two(),
)
```

---

## 23.5 asyncio 的关键心智模型

可以粗略理解：

```text
任务 A 执行
↓
遇到 await 等待 I/O
↓
事件循环切换到任务 B
↓
任务 B 遇到 await
↓
执行其他就绪任务
```

这是协作式并发。

如果在异步函数里执行长时间阻塞代码：

```python
async def handler():
    time.sleep(10)
```

会阻塞事件循环。

应该使用异步版本：

```python
await asyncio.sleep(10)
```

或者将确实阻塞的同步工作适当转移。

---

## 23.6 不要混淆 async 与多线程

```text
asyncio：
一个事件循环管理大量协作任务

threading：
操作系统线程并发执行

multiprocessing：
多个进程并行执行
```

真实系统中也可能组合使用。

---

## 23.7 如何选择

| 场景 | 优先考虑 |
|---|---|
| 普通脚本，任务量小 | 同步代码 |
| 大量同步 HTTP I/O | 线程池 |
| 框架本身是 async 生态 | asyncio |
| CPU 密集计算 | 进程池 |
| 外部命令并行 | 视 API 选择线程/async subprocess |
| 需要最简单可靠实现 | 先同步，再基于瓶颈演进 |

非常重要：

> 不要因为“异步看起来高级”就把所有函数改成 async。

---

# 24. 配置、环境变量与项目启动

## 24.1 配置分层

一个常见思路：

```text
默认配置
    ↓
配置文件
    ↓
环境变量
    ↓
命令行参数
```

越往下优先级越高。

---

## 24.2 环境变量

```python
import os


host = os.getenv(
    "APP_HOST",
    "127.0.0.1",
)
```

整数需要转换：

```python
port = int(
    os.getenv("APP_PORT", "8080")
)
```

布尔值不要简单：

```python
bool(os.getenv("DEBUG"))
```

因为：

```python
bool("false")
```

也是 `True`。

应显式解析：

```python
def parse_bool(value: str) -> bool:
    normalized = value.strip().lower()

    if normalized in {
        "1",
        "true",
        "yes",
        "on",
    }:
        return True

    if normalized in {
        "0",
        "false",
        "no",
        "off",
    }:
        return False

    raise ValueError(
        f"invalid boolean: {value!r}"
    )
```

---

## 24.3 使用配置对象

不推荐到处：

```python
os.getenv("DB_HOST")
```

更推荐：

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    db_host: str
    db_port: int


def load_settings() -> Settings:
    return Settings(
        db_host=os.getenv(
            "DB_HOST",
            "127.0.0.1",
        ),
        db_port=int(
            os.getenv(
                "DB_PORT",
                "5432",
            )
        ),
    )
```

在应用启动阶段统一加载：

```python
settings = load_settings()
```

然后显式传递。

---

## 24.4 main 入口

```python
def main() -> int:
    settings = load_settings()
    app = create_app(settings)

    app.run()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

这种结构便于：

- 测试；
- 管理退出码；
- 控制初始化顺序；
- 避免 import 副作用。

---

# 25. Python 项目结构与工程化

## 25.1 一个推荐的中小型服务结构

```text
demo-service/
├── pyproject.toml
├── README.md
├── .gitignore
├── src/
│   └── demo_service/
│       ├── __init__.py
│       ├── __main__.py
│       ├── config.py
│       ├── domain/
│       │   ├── __init__.py
│       │   └── user.py
│       ├── service/
│       │   ├── __init__.py
│       │   └── user_service.py
│       ├── repository/
│       │   ├── __init__.py
│       │   └── user_repository.py
│       └── infrastructure/
│           ├── __init__.py
│           └── mysql_user_repository.py
└── tests/
    ├── unit/
    └── integration/
```

这不是唯一结构。

核心原则：

> 目录应该反映职责边界，而不是为了“看起来专业”建立十几层空目录。

---

## 25.2 `src` 布局

使用：

```text
src/demo_service/
```

而不是：

```text
demo_service/
```

放在项目根目录的一种重要目的，是减少开发环境中由于当前目录导致的意外 import，让测试更接近安装后的真实行为。

---

## 25.3 领域代码与基础设施代码分离

示例：

```text
domain/
    User
    Order
    BusinessRule

service/
    业务编排

repository/
    抽象接口

infrastructure/
    MySQL
    Redis
    HTTP Client
```

不必机械套用 DDD，但应保持：

```text
业务规则
≠
数据库驱动细节
≠
HTTP 框架细节
```

---

## 25.4 依赖方向

推荐：

```text
入口层
    ↓
应用/业务层
    ↓
领域模型与抽象

基础设施实现
    ──实现──→ 抽象
```

业务层不要到处直接：

```python
import pymysql
import redis
import requests
```

否则核心业务与技术细节强耦合。

---

## 25.5 依赖注入不一定需要框架

```python
repository = MysqlUserRepository(
    connection_pool
)

service = UserService(
    repository=repository
)
```

这已经是依赖注入。

Python 项目里不要默认认为：

> 必须引入重量级 DI 容器才叫依赖注入。

---

## 25.6 pyproject.toml 作为项目中心配置

现代项目中可集中配置：

```text
构建
依赖
pytest
静态检查
格式化
lint
coverage
```

例如示意：

```toml
[project]
name = "demo-service"
version = "0.1.0"
requires-python = ">=3.12"

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q"
```

不同工具的具体配置应以对应工具当前文档为准。

---

## 25.7 开发工具的职责边界

常见工具类别：

| 类别 | 作用 |
|---|---|
| formatter | 自动格式化代码 |
| linter | 检查可疑代码和风格问题 |
| type checker | 静态类型检查 |
| test runner | 运行测试 |
| coverage | 测试覆盖率 |
| build backend | 构建发行包 |

不要把这些概念混为一谈。

---

# 26. 编码规范与可维护性实践

## 26.1 函数保持单一职责

不推荐：

```python
def process_user():
    # 读配置
    # 查数据库
    # 校验
    # 发 HTTP
    # 写文件
    # 发送消息
    # 更新状态
```

应该分解：

```python
def load_user(...)
def validate_user(...)
def sync_user(...)
def persist_result(...)
```

但也不要过度拆成大量只有一行且没有语义价值的函数。

---

## 26.2 控制函数参数数量

不推荐：

```python
def create_task(
    id,
    name,
    owner,
    priority,
    retry,
    timeout,
    labels,
    callback,
    logger,
    client,
):
    ...
```

考虑：

- 配置对象；
- dataclass；
- 领域对象；
- 依赖对象。

---

## 26.3 避免布尔参数迷惑

调用：

```python
create_user(
    "Alice",
    True,
    False,
)
```

无法理解。

至少：

```python
create_user(
    name="Alice",
    enabled=True,
    send_email=False,
)
```

更进一步，如果布尔值代表复杂模式，可以使用 Enum。

---

## 26.4 提前返回

不推荐：

```python
def process(user):
    if user is not None:
        if user.enabled:
            if user.has_permission:
                execute(user)
```

推荐：

```python
def process(user):
    if user is None:
        return

    if not user.enabled:
        return

    if not user.has_permission:
        return

    execute(user)
```

减少嵌套。

---

## 26.5 明确边界

例如外部 API：

```python
response = client.get(...)
```

不要让第三方库响应对象一路传遍所有业务层。

尽早转换成自己的对象：

```python
user = ExternalUserResponse.from_dict(
    response.json()
)
```

这样第三方协议变化的影响范围更清晰。

---

## 26.6 不要滥用 dict 传递所有数据

快速原型：

```python
user = {
    "id": 1,
    "name": "Alice",
}
```

很方便。

但大型项目中大量：

```python
data["xxx"]["yyy"]["zzz"]
```

会导致：

- 字段拼写错误运行时才发现；
- 重构困难；
- 语义弱；
- IDE 支持差。

核心领域对象可考虑：

- dataclass；
- 类型化模型；
- 明确 DTO。

---

## 26.7 错误信息要带上下文

差：

```python
raise ValueError("invalid value")
```

更好：

```python
raise ValueError(
    f"invalid port: {port!r}"
)
```

外部请求错误：

```python
raise ExternalServiceError(
    f"failed to fetch user: "
    f"user_id={user_id}, "
    f"status_code={status_code}"
)
```

注意不要泄露敏感信息。

---

# 27. 性能意识与常见优化方向

Python 学习初期不要过度优化，但应具备基本性能意识。

---

## 27.1 先测量再优化

不要凭感觉修改。

常用：

```python
import time


start = time.perf_counter()

execute()

elapsed = time.perf_counter() - start
```

微基准：

```bash
python -m timeit "sum(range(1000))"
```

分析函数级性能可以使用：

```text
cProfile
```

---

## 27.2 选择正确数据结构

高频成员判断：

```python
if item in large_list:
```

可能不如：

```python
if item in item_set:
```

核心不是“set 永远更快”，而是：

> 数据结构应该匹配操作模式。

---

## 27.3 避免不必要的大列表

```python
values = [
    transform(x)
    for x in huge_source
]
```

如果只需要流式消费：

```python
values = (
    transform(x)
    for x in huge_source
)
```

使用生成器。

---

## 27.4 避免 N+1 I/O

例如：

```python
for user_id in user_ids:
    user = query_user(user_id)
```

可能产生 1000 次数据库查询。

应考虑：

```python
users = query_users(user_ids)
```

很多系统性能问题来自：

- 数据库往返；
- 网络调用；
- 磁盘 I/O；
- 序列化；
- 锁竞争；

而不是 Python 某个局部语法慢几纳秒。

---

## 27.5 批处理

外部调用支持批量时：

```text
1000 次单条请求
```

通常应考虑：

```text
10 次，每次 100 条
```

但需要综合：

- 超时；
- 重试；
- 内存；
- 请求体大小；
- 服务端限制。

---

# 28. 调试与问题定位

## 28.1 print 只适合临时探索

短脚本：

```python
print(value)
```

没有问题。

正式项目应逐步使用：

- 日志；
- 调试器；
- 测试；
- profiling；
- 指标。

---

## 28.2 breakpoint

代码中：

```python
breakpoint()
```

运行到这里进入调试。

常用命令：

```text
n    下一行
s    进入函数
c    继续
p x  打印 x
q    退出
```

---

## 28.3 查看 traceback

不要只看最后一行：

```text
ValueError: ...
```

应该从 traceback 理解：

```text
入口
↓
调用链
↓
实际失败位置
↓
异常类型
↓
异常消息
```

---

## 28.4 最小复现

复杂项目故障时，将问题缩小：

```text
完整服务故障
↓
单个模块
↓
单个函数
↓
最小输入
↓
最短复现脚本
```

这对以下问题尤其有效：

- 编码；
- 网络库；
- 正则；
- 时间；
- JSON；
- 第三方 SDK；
- 并发。

---

## 28.5 环境问题排查

常用：

```bash
python --version
python -c "import sys; print(sys.executable)"
python -c "import sys; print(sys.path)"
python -m pip --version
python -m pip list
```

确认：

```text
谁在运行？
从哪里 import？
依赖装在哪里？
```

---

# 29. Java 开发者最需要注意的差异

这是本学习文档最值得反复阅读的一章。

---

## 29.1 变量模型不同

Java：

```text
变量声明时通常具有静态类型
```

Python：

```text
名字在运行时绑定到对象
```

不要把 Python 变量机械理解为 Java 局部变量盒子。

---

## 29.2 没有 private 强制封装的同等机制

Python：

```python
_internal_method()
```

下划线主要表达：

```text
这是内部实现，不建议外部调用
```

双下划线：

```python
__name
```

会触发 name mangling，但仍不等于 Java `private`。

Python 社区更依赖：

- 约定；
- 文档；
- API 边界；
- 模块边界。

---

## 29.3 Getter / Setter 不应机械复制

Java：

```java
getName()
setName()
```

Python 通常：

```python
user.name
```

需要控制时使用 property：

```python
@property
def name(self):
    ...
```

不要先写一堆没有逻辑的 getter/setter。

---

## 29.4 Interface 不总需要显式继承

Python 中可以：

- 鸭子类型；
- Protocol；
- ABC。

根据需求选择，而不是所有依赖都建立 ABC。

---

## 29.5 checked exception 不存在

Python 不要求在函数签名中声明：

```text
throws XxxException
```

因此异常契约需要通过：

- 文档；
- 测试；
- 明确边界；
- 统一异常层次；

来维护。

---

## 29.6 Optional 思维仍然重要

虽然没有 Java `Optional<T>` 的完全对应强制模式，但：

```python
User | None
```

应明确处理：

```python
if user is None:
```

不要假设永远存在。

---

## 29.7 Stream API 对应思路不同

Java：

```java
users.stream()
    .filter(User::isEnabled)
    .map(User::getName)
    .toList();
```

Python：

```python
names = [
    user.name
    for user in users
    if user.enabled
]
```

或者生成器：

```python
names = (
    user.name
    for user in users
    if user.enabled
)
```

不要把所有 Java Stream 链机械翻译成：

```python
map(filter(...))
```

推导式通常更可读。

---

## 29.8 equals 与 identity 不同

Java：

```text
equals
==
```

Python：

```text
==
is
```

记住：

```python
value == other
```

比较值。

```python
value is None
```

判断对象身份。

---

## 29.9 Python 更容易出现共享可变对象陷阱

函数默认参数：

```python
def f(items=[]):
```

类属性：

```python
class A:
    items = []
```

浅复制：

```python
copy = source.copy()
```

嵌套对象共享。

这是必须重点练习的一组知识。

---

## 29.10 import 有执行语义

Java import 主要用于类型引用。

Python：

```python
import module
```

模块顶层代码会在首次导入时执行。

因此：

- 避免导入副作用；
- 注意循环依赖；
- 启动逻辑集中到入口。

---

## 29.11 Python 不鼓励为了模式而模式

Java 常见经典模式仍然有价值，但 Python 的：

- 函数是一等对象；
- 模块本身就是命名空间；
- 装饰器；
- 上下文管理器；
- 鸭子类型；
- 动态分发；

让一些模式可以更简单。

例如策略模式：

```python
strategies = {
    "round_robin": round_robin,
    "random": random_select,
}
```

不一定需要：

```text
Strategy
AbstractStrategy
RoundRobinStrategy
RandomStrategy
StrategyFactory
```

当然，如果策略有复杂状态和生命周期，类仍然合理。

---

# 30. 建议的实战学习路径

建议按下面顺序，不要一次同时学习 Web、AI、爬虫、数据分析、异步编程。

---

## 阶段 1：语言核心

目标：

```text
能独立写 300～500 行可靠脚本
```

重点：

1. 变量与对象；
2. str / bytes；
3. list / tuple / dict / set；
4. if / for / while；
5. 函数；
6. 异常；
7. 文件与 JSON；
8. 模块与 import。

练习项目：

> 编写日志统计 CLI。

功能：

```text
读取日志文件
按级别统计数量
按关键字过滤
统计 Top N 错误
输出 JSON 报告
支持命令行参数
```

---

## 阶段 2：项目编程

目标：

```text
能写结构清晰、可测试的小型项目
```

重点：

1. 类；
2. dataclass；
3. Protocol / ABC；
4. typing；
5. pathlib；
6. logging；
7. pytest；
8. 虚拟环境；
9. pyproject.toml；
10. 项目目录结构。

练习项目：

> 编写一个 HTTP 接口自动化测试执行器。

模块：

```text
config/
case_loader/
executor/
validator/
reporter/
cli/
tests/
```

功能：

```text
读取测试用例
构造 HTTP 请求
校验状态码
校验 JSON 字段
生成测试报告
日志记录
失败重试
```

这与你未来构建 AI Agent 测试工具也有衔接价值。

---

## 阶段 3：并发与系统集成

目标：

```text
能处理批量 I/O、远程系统调用和并发任务
```

重点：

1. ThreadPoolExecutor；
2. ProcessPoolExecutor；
3. asyncio；
4. subprocess；
5. HTTP Client；
6. 超时；
7. 重试；
8. 限流；
9. 幂等；
10. 任务取消与资源清理。

练习项目：

> 编写多节点巡检工具。

功能：

```text
读取节点配置
并发 SSH/HTTP 检查
执行命令
采集结果
超时控制
失败重试
结构化日志
生成 JSON/HTML 报告
```

---

## 阶段 4：进入具体领域

根据你的项目方向再选择：

### AI Agent / 自动化测试

继续学习：

```text
HTTP 客户端
JSON Schema
Pydantic 类数据建模工具
pytest 扩展
asyncio
LLM SDK
MCP / Skills / Plugin 架构
Agent 工具调用
结构化输出
重试与校验
```

### K8s / 系统工具

继续学习：

```text
subprocess
socket
asyncio
Linux namespace
netlink 相关库
Kubernetes Client
配置与守护进程
signal
进程管理
日志与指标
```

### Web 后端

继续学习：

```text
ASGI
Web 框架
数据库 ORM
迁移工具
缓存
认证鉴权
任务队列
可观察性
部署
```

---

# 31. 项目开发核心检查清单

开始一个 Python 项目前，确认：

## 运行环境

- [ ] 明确最低 Python 版本
- [ ] 使用独立虚拟环境
- [ ] `.venv` 未提交 Git
- [ ] IDE 解释器与终端解释器一致
- [ ] 依赖声明清晰

## 代码结构

- [ ] 入口函数明确
- [ ] 模块职责清晰
- [ ] 没有大量 import 副作用
- [ ] 没有明显循环依赖
- [ ] 核心业务与基础设施细节适度分离

## 类型与数据

- [ ] 公共函数有合理类型提示
- [ ] `None` 情况被明确处理
- [ ] 没有可变默认参数
- [ ] 没有无意共享类级可变对象
- [ ] 关键领域数据没有全部依赖裸 dict

## 异常

- [ ] 捕获具体异常
- [ ] 没有静默 `except: pass`
- [ ] 异常消息带关键上下文
- [ ] 需要时保留异常链
- [ ] 不重复记录同一个异常多次

## 日志

- [ ] 使用模块级 logger
- [ ] 入口统一配置日志
- [ ] 错误日志包含 traceback
- [ ] 日志可关联 request_id / task_id
- [ ] 不记录密码、token 等敏感数据

## 测试

- [ ] 核心规则有单元测试
- [ ] 外部依赖失败场景有测试
- [ ] 边界条件有测试
- [ ] 重要集成路径有集成测试
- [ ] mock 没有替代所有真实行为

## 并发

- [ ] 确认任务是 CPU 密集还是 I/O 密集
- [ ] 没有为了“高级”而滥用 async
- [ ] 异步代码中没有明显阻塞调用
- [ ] 有超时
- [ ] 有取消/清理策略
- [ ] 共享状态有明确同步策略

## 安全

- [ ] subprocess 不拼接不可信 shell 输入
- [ ] 不反序列化不可信 pickle
- [ ] 外部输入被校验
- [ ] 密钥来自安全配置来源
- [ ] 日志和异常响应不泄露秘密

---

# 32. 推荐继续阅读的官方资料

以下资料适合作为长期参考，而不是要求一次读完。

## Python 官方文档

- Python Tutorial  
  https://docs.python.org/3/tutorial/

- Python Standard Library  
  https://docs.python.org/3/library/

- Python Language Reference  
  https://docs.python.org/3/reference/

- Typing  
  https://docs.python.org/3/library/typing.html

- asyncio  
  https://docs.python.org/3/library/asyncio.html

- logging HOWTO  
  https://docs.python.org/3/howto/logging.html

- Logging Cookbook  
  https://docs.python.org/3/howto/logging-cookbook.html

## Python Packaging Authority

- Python Packaging User Guide  
  https://packaging.python.org/

- pyproject.toml guide  
  https://packaging.python.org/en/latest/guides/writing-pyproject-toml/

- pip + venv guide  
  https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/

## pytest

- pytest documentation  
  https://docs.pytest.org/

- Getting Started  
  https://docs.pytest.org/en/stable/getting-started.html

---

# 结语：真正需要形成的 Python 项目开发能力

学完这份文档，不应该只是记住：

```text
list 怎么 append
dict 怎么 get
class 怎么定义
async 怎么写
```

真正需要形成的是下面这套判断能力：

```text
数据应该使用 list、dict 还是 set？
             ↓
代码应该写函数、模块还是类？
             ↓
数据对象是否需要 dataclass？
             ↓
接口约束需要 ABC、Protocol，还是根本不需要抽象？
             ↓
错误应该在哪里转换、在哪里捕获、在哪里记录？
             ↓
这个任务需要同步、线程、进程还是 asyncio？
             ↓
依赖、配置、日志、测试和启动方式是否清晰？
             ↓
代码是否容易被别人读懂、测试、修改和排错？
```

对于有 Java 项目经验的开发者，Python 的真正学习重点不是“从零重新学编程”，而是完成以下思维迁移：

```text
从静态类型约束
→ 动态语言 + 类型提示

从类中心
→ 函数、模块、对象按复杂度逐步选择

从显式接口继承
→ 鸭子类型、Protocol 与 ABC 按需使用

从 Stream 链式操作
→ 推导式、生成器与迭代协议

从 try-finally 管理资源
→ with 与上下文管理器

从重型设计模式
→ 使用函数、一等对象、装饰器和组合表达设计
```

最有效的学习方式是：

> 用一个真实项目持续写代码，在每次遇到问题时回到对应章节，反复理解 Python 的对象模型、容器、函数、异常、模块、类型、测试与工程边界。

这几组知识真正掌握后，就已经具备进入 Python 项目开发的核心基础。
