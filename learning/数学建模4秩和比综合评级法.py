import numpy as np
import pandas as pd
def conclusion(data,weight=None):    #行为方案，列为因素
    pervious_data=data
    data[:,1]=-data[:,1]     #对1（x）列取反，索引号
    #标准化
    normalized_data = (data - np.min(data, axis=0)) / (np.max(data, axis=0) - np.min(data, axis=0))
    #编秩
    ranked_data = data.copy()     #来一个复制本，不改变原来的值
    for col in data.columns:
        values = data[col].tolist()
        sorted_values = sorted(values)
        ranks = [sorted_values.index(v) + 1 for v in values]
        ranked_data[col] = ranks
    #计算秩和比
    n = len(ranked_data)
    m = len(ranked_data.columns)
    rsr = ranked_data.sum(axis=1) / (m * n)
    return rsr
data=np.array([[1,2,3],[2,4,6],[1,9,10]])
conclusion(data)
