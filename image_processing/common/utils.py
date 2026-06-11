# 工具函数
import torch
import numpy as np
import os
import random

# 对所有库设置相同的随机数种子，保证训练过程可复现
def seed_everything(seed):
    random.seed(seed)   # Python内置随机数种子
    os.environ['PYTHONHASHSEED'] = str(seed)    # 设置哈希种子
    np.random.seed(seed)    # Numpy随机数种子
    torch.manual_seed(seed) # PyTorch随机数种子
    torch.cuda.manual_seed(seed)    # 当前GPU随机数种子

    torch.backends.cudnn.deterministic = True   # 保证CuDNN操作确定性
    torch.backends.cudnn.benchmark = False      # 禁用自动选择优化算法

import re

# 将文件名的列表，按照字母和数字进行排序
def sorted_alphanum(file_names):
    # 定义转换函数：将数字转为int，非数字转为小写形式
    convert = lambda str: int(str) if str.isdigit() else str.lower()
    # 获取排序键函数：列表表达式，将原文件名切分开，并转换
    alphanum_key = lambda name: [ convert(str) for str in re.split('([0-9]+)', name) ]
    # 将原文件名列表，按键排序，并返回
    return sorted(file_names, key=alphanum_key)
