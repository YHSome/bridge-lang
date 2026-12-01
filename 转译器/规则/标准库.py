"""标准库规则：内建函数 / 内建类型 / 异常类的中文名

同样是**多对一**：`len` 认 `长度 / 求长度 / 取长度`，`print` 认 `输出 / 打印 / 显示`。
英文原名永远可用，不需要登记。

只映射**全局可见**的名字。`list.append`、`json.dumps` 这种「对象方法 / 模块成员」
不在本表：对象方法看 `方法.py`，模块成员看 `数学.py` / `随机.py` 的 `成员` 表。
"""

内建 = {
    # ---------- 输入输出 ----------
    '输出': 'print',
    '打印': 'print',
    '显示': 'print',
    '输入': 'input',
    '读取输入': 'input',
    # ---------- 类型转换 ----------
    '整数': 'int',
    '转整数': 'int',
    '浮点': 'float',
    '转浮点': 'float',
    '字符串': 'str',
    '转字符串': 'str',
    '布尔': 'bool',
    '转布尔': 'bool',
    '复述': 'repr',
    '四舍五入': 'round',
    '类型': 'type',
    '是实例': 'isinstance',
    '打开': 'open',
    # ---- 桥语言独有：运行别的程序 / 并行 / 读文档 ----
    '运行': '桥运行',
    '并行': '桥并行',
    '主目录': '桥主目录',
    '取文本': '桥取文本',
    '取属性': '桥取属性',
    '找文件': '桥找文件',
    '读取': '桥读取',
    '打开数据库': '桥打开数据库',
    '取网页': '桥取网页',
    '发请求': '桥发请求',
    '新建文档': '桥新建',
    '删除文件': '桥删除',
    '等待完成': '桥等待',
    # ---- 可读性：def __init__(self…) 那套仪式 ----
    # `self` 不是 Python 关键字（体检只校验「关键字」表），所以放内建表
    '自己': 'self',
    '自身': 'self',
    # ---- 可读性：把 lambda / 切片 / with 这些噪音包成中文动词 ----
    '排队': '桥排队',          # 排队(学生, 按="分数", 大的在前=真)
    '前几个': '桥前几个',      # 前几个(名单, 3)      → 名单[:3]
    '最后一个': '桥最后一个',    # 最后一个(名单)       → 名单[-1]
    '第几个到第几个': '桥切片',  # 第几个到第几个(名单, 1, 3) → 名单[0:3]（从 1 数起）
    '倒过来': '桥倒过来',      # 倒过来(名单)         → 名单[::-1]
    '读二进制': '桥读二进制',    # 图片 = 读二进制("a.png")
    '打开压缩包': '桥打开压缩包',  # 包 = 打开压缩包("a.zip")
    '打开目录': '桥打开目录',      # 数据 = 打开目录("数据"); 数据.按后缀("csv")
    '建目录': '桥建目录',          # 建目录("输出/2026")
    '帮助': '桥帮助',          # 帮助("如果")  等价于 写一行 `如果?`
    '迭代': 'iter',
    '下一个': 'next',
    # ---------- 容器类型 ----------
    '列表': 'list',
    '字典': 'dict',
    '集合': 'set',
    '元组': 'tuple',
    # ---------- 常用函数 ----------
    '长度': 'len',
    '求长度': 'len',
    '取长度': 'len',
    '范围': 'range',
    '区间': 'range',
    '绝对值': 'abs',
    '求绝对值': 'abs',
    '求和': 'sum',
    '求总和': 'sum',
    '合计值': 'sum',
    '最大': 'max',
    '求最大值': 'max',
    '取最大': 'max',
    '最小': 'min',
    '求最小值': 'min',
    '取最小': 'min',
    '排序': 'sorted',
    '求排序': 'sorted',
    '排序结果': 'sorted',
    '枚举': 'enumerate',
    '逐个编号': 'enumerate',
    '映射': 'map',
    '过滤': 'filter',
    '任意': 'any',
    '任一为真': 'any',
    '全部': 'all',
    '全为真': 'all',
    '拉链': 'zip',
    '打包': 'zip',
    '商和余': 'divmod',
    '时间差': 'datetime.timedelta',
    # ---------- 常量口语别名（单字 真/假/空 在 关键字.py）----------
    '真值': 'True',
    '假值': 'False',
    '空值': 'None',
    '没有': 'None',
}

异常 = {
    '网络错误': 'URLError',
    'HTTP错误': 'HTTPError',
    '超时错误': 'TimeoutError',
    'JSON错误': 'JSONDecodeError',
    '数据库错误': 'DatabaseError',
    '完整性错误': 'IntegrityError',
    '操作错误': 'OperationalError',
    '权限错误': 'PermissionError',
    '解码错误': 'UnicodeDecodeError',
    '编码失败': 'UnicodeEncodeError',
    '内存错误': 'MemoryError',
    '递归错误': 'RecursionError',
    '键错误': 'KeyError',
    '索引错误': 'IndexError',
    '属性缺失': 'AttributeError',
    '类型不符': 'TypeError',
    '异常': 'Exception',
    '基础异常': 'BaseException',
    '名称错误': 'NameError',
    '名字错误': 'NameError',
    '值错误': 'ValueError',
    '类型错误': 'TypeError',
    '索引错误': 'IndexError',
    '键错误': 'KeyError',
    '属性错误': 'AttributeError',
    '除零错误': 'ZeroDivisionError',
    '除零': 'ZeroDivisionError',
    '文件未找到错误': 'FileNotFoundError',
    '文件没找到': 'FileNotFoundError',
    '断言错误': 'AssertionError',
    '停止迭代': 'StopIteration',
    '递归错误': 'RecursionError',
    '导入错误': 'ImportError',
    '溢出错误': 'OverflowError',
    '内存错误': 'MemoryError',
    '权限错误': 'PermissionError',
    '超时错误': 'TimeoutError',
}
