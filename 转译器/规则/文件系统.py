"""文件系统规则：shutil 的中文化

    导入 文件系统

    文件系统.复制("a.txt", "备份/a.txt")
    文件系统.复制目录("模板", "新项目")
    文件系统.移动("旧目录", "新目录")
    文件系统.删除目录树("临时")
    打印（文件系统.磁盘用量("."))
    文件系统.打包("备份", "zip", "备份.zip")

关键字参数仍写英文（`file系统.copy2(src, dst)` 没有特殊参数，这里不涉及）。
"""

模块 = {
    '文件系统': 'shutil',
}

成员 = {
    '文件系统': {
        '复制': 'copy2',
        '复制文件': 'copy2',
        '复制内容': 'copyfile',
        '复制目录': 'copytree',
        '复制权限': 'copymode',
        '复制元数据': 'copystat',
        '移动': 'move',
        '删除目录树': 'rmtree',
        '删除目录': 'rmtree',
        '磁盘用量': 'disk_usage',
        '打包': 'make_archive',
        '解压': 'unpack_archive',
        '哪找程序': 'which',
        '终端大小': 'get_terminal_size',
    },
}
