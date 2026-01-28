"""
演示Python递归操作
需求:通过递归，找出一个指定文件夹内的全部文件

思路： 写一个函数，列出文件夹内的全部内容，如果是文件收集到list
如果是文件夹 就递归调用自己，再次判断
"""

import os

def get_file_recursion_from_dir(path):
    """
     从指定的文件夹中使用递归的方式，获取全部的文件列表
    :param path:  被判断的文件夹
    :return: 包含全部的文件，如果目录不存在或者吴文杰就返回一个空list
    """
    file_list = []
    if os.path.exists(path):
        for f in os.listdir(path):
            new_path = path + "/" + f
            if os.path.isdir(new_path):
                file_list += get_file_recursion_from_dir(new_path)
            else:
                file_list.append(new_path)
    else:
        print(f"目录不存在")
        return []
    return file_list


if __name__ == '__main__':
    print(get_file_recursion_from_dir("D:/test"))