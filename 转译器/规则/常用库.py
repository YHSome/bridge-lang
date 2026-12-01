"""常用库汉化：文件匹配 / 配置 / TOML / 标识 / 安全随机 / 网址 / 精确小数 / 平台 / 函数工具"""
模块 = {
    '文件匹配': 'glob',
    '通配': 'fnmatch',
    '配置文件': 'configparser',
    'TOML': 'tomllib',
    '唯一标识': 'uuid',
    '安全随机': 'secrets',
    '网址工具': 'urllib.parse',
    '精确小数': 'decimal',
    '平台信息': 'platform',
    '函数工具': 'functools',
}
成员 = {
    '文件匹配': {'全部': 'glob', '逐个': 'iglob', '转义': 'escape'},
    '通配': {'匹配': 'fnmatch', '过滤': 'filter', '转正则': 'translate'},
    '配置文件': {'解析器': 'ConfigParser', '错误': 'Error', '缺段错误': 'NoSectionError', '缺项错误': 'NoOptionError'},
    'TOML': {'读': 'load', '读文本': 'loads', '解码错误': 'TOMLDecodeError'},
    '唯一标识': {'一': 'uuid1', '三': 'uuid3', '四': 'uuid4', '五': 'uuid5', '从字符串': 'UUID', '域名空间': 'NAMESPACE_DNS', '网址空间': 'NAMESPACE_URL', '空空间': 'NAMESPACE_OID'},
    '安全随机': {'令牌字节': 'token_bytes', '令牌文本': 'token_hex', '网址令牌': 'token_urlsafe', '选一个': 'choice', '下方随机': 'randbelow', '比较': 'compare_digest'},
    '网址工具': {'编码': 'quote', '解码': 'unquote', '编码字节': 'quote_from_bytes', '解码字节': 'unquote_to_bytes', '拼查询': 'urlencode', '拆查询': 'parse_qs', '拆查询列表': 'parse_qsl', '拆网址': 'urlsplit', '拼网址': 'urlunsplit', '连接': 'urljoin', '拆结果': 'ParseResult'},
    '精确小数': {'数': 'Decimal', '上下文': 'getcontext', '四舍五入': 'ROUND_HALF_UP', '向下舍入': 'ROUND_DOWN', '除零错误': 'DivisionByZero', '无效操作': 'InvalidOperation'},
    '平台信息': {'系统': 'system', '版本': 'version', '机器': 'machine', '节点': 'node', '发布': 'release', '处理器': 'processor', 'Python版本': 'python_version', '平台': 'platform', '架构': 'architecture', '全部信息': 'uname'},
    '函数工具': {'缓存': 'lru_cache', '缓存简单': 'cache', '偏函数': 'partial', '归约': 'reduce', '包装': 'wraps', '全比较': 'total_ordering', '单分派': 'singledispatch'},
}
