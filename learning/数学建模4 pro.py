import pandas as pd

def rsr_method(data):
    # 指标标准化
    df = data.copy()
    for col in df.columns:
        if df[col].max()!= df[col].min():
            if col not in ['平均住院日']:  # 正向指标标准化
                df[col] = (df[col] - df[col].min()) / (df[col].max() - df[col].min())
            else:  # 负向指标标准化
                df[col] = (df[col].max() - df[col]) / (df[col].max() - df[col].min())

    # 编秩
    ranked_df = df.copy()
    for col in df.columns:
        values = df[col].tolist()
        sorted_values = sorted(values)
        ranks = [sorted_values.index(v) + 1 for v in values]    #index(v)查找v元素在排序后的索引且加一求秩
        ranked_df[col] = ranks         #将算好的秩按列重新生成矩阵
    # 计算秩和比
    n = len(ranked_df)
    m = len(ranked_df.columns)
    rsr = ranked_df.sum(axis=1) / (m * n)
    return rsr

data = {
    '病床使用率': [85, 90, 75, 80, 88],
    '平均住院日': [10, 8, 12, 9, 7],
    '治愈率': [90, 92, 88, 85, 91],
    '患者满意度': [95, 92, 90, 93, 94]
}

df = pd.DataFrame(data,index=['A', 'B', 'C','D','E'])
rsr_values = rsr_method(df)
print(f"秩和比:\n{rsr_values}")