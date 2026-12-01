"""工程库汉化：测试 / 模拟 / 并发 / 邮件 / 归档 / 压缩流 / 堆 / 二分 / XML / CSV"""
模块 = {
    '单元测试': 'unittest',
    '模拟库': 'unittest.mock',
    '并发执行': 'concurrent.futures',
    '邮件发送': 'smtplib',
    '邮件消息': 'email.message',
    '归档文件': 'tarfile',
    '压缩流': 'gzip',
    '堆操作': 'heapq',
    '二分查找': 'bisect',
    'XML': 'xml.etree.ElementTree',
    '分隔表格': 'csv',
}
成员 = {
    '单元测试': {'测试用例': 'TestCase', '主函数': 'main', '跳过': 'skip', '预期失败': 'expectedFailure', '跳过测试': 'SkipTest', '断言错误': 'AssertionError'},
    '模拟库': {'模拟对象': 'Mock', '魔法模拟': 'MagicMock', '补丁': 'patch', '调用': 'call', '任意': 'ANY', '副作用': 'side_effect'},
    '并发执行': {'线程池': 'ThreadPoolExecutor', '进程池': 'ProcessPoolExecutor', '等待': 'wait', '全部完成': 'as_completed', '超时错误': 'TimeoutError'},
    '邮件发送': {'SMTP': 'SMTP', '加密SMTP': 'SMTP_SSL', '认证错误': 'SMTPAuthenticationError', '异常': 'SMTPException'},
    '邮件消息': {'邮件消息': 'EmailMessage', '从字符串': 'message_from_string', '从字节': 'message_from_bytes'},
    '归档文件': {'打开': 'open', '添加': 'add', '解压': 'extractall', '列出': 'getnames', '关闭': 'close'},
    '压缩流': {'打开': 'open', '压缩': 'compress', '解压': 'decompress', '是压缩': 'is_gzip'},
    '堆操作': {'推入': 'heappush', '弹出': 'heappop', '建堆': 'heapify', '替换': 'heapreplace', '最大几个': 'nlargest', '最小几个': 'nsmallest'},
    '二分查找': {'左': 'bisect_left', '右': 'bisect_right', '插入左': 'insort_left', '插入右': 'insort_right'},
    'XML': {'解析': 'fromstring', '解析文件': 'parse', '元素': 'Element', '子元素': 'SubElement', '树': 'ElementTree', '转文本': 'tostring'},
    '分隔表格': {'读': 'reader', '写': 'writer', '字典读': 'DictReader', '字典写': 'DictWriter'},
}
