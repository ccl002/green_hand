import numpy as np
def tposis(data,weight=None):       #行为方案，列为因素
    data = np.array([[6, 8, 7, ], [10, 8, 5], [3, 1, 5]])   #仅练习使用，需要时删除这行并传参
    # 数据归一化
    data = data / np.sqrt((data ** 2).sum(axis=0))    #按列算
    print(data)
    data[:,1] = -data[:,1]  # 对矩阵索引为1(可变)的列进行处理,取反变为正向化指标
    # 确定最优理想解和最劣理想解
    max_vals =data.max(axis=0)        #需要注意的是，指标分为正向性和负向性，确定最优最劣要注意
    min_vals =data.min(axis=0)      #找到最优最劣解
    max_vals[1]=-max_vals[1]           #找到后，需要将原来的指标变回去，不能影响计算
    min_vals[1]=-min_vals[1]
    if weight is None:
        weight=np.ones(data.shape[1])
    #权重，未输出则为一,创建一个长度为data数组第二个维度大小的一维数组，并且这个数组中的所有元素都为 1。
    print(weight)
    z_positive=weight * data      #各因素乘以权重的最大值
    z_negative=weight * data      #各因素乘以权重的最小值
    distance_positive=np.sqrt(((z_positive-data)**2*weight).sum(axis=1))    #按行算
    #得出各个方案距最优解的距离
    distance_negative=np.sqrt(((z_negative-data)**2*weight).sum(axis=1))    #输出结果为个方案距优劣距离的一维列表
    #得出各个方案距最劣解的距离
         #计算相对贴进度
    sum=distance_positive+distance_negative
    final=distance_positive/sum
    return final

