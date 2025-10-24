import numpy as np
matrix1=np.array([[80,15,90],[75,12,85],[70,10,95]])   #m*n的矩阵
print(f'每行为不同项目，列为不同指标，第二列为负指标\n{matrix1}')
#对负指标正向化
matrix1[:,1]=-matrix1[:,1]    #对矩阵索引为1的列进行处理
print(matrix1)
#对数据标准化
normalized_matrix1=(matrix1-np.min(matrix1,axis=0))/(np.max(matrix1,axis=0)-np.min(matrix1,axis=0))

#利用正向化指标公式计算，axis=0表示按列操作，=1的话表示按行操作
#计算每个指标下的各个比重，按列算
percentage_matrix1=(normalized_matrix1)/(np.sum(normalized_matrix1,axis=0))
previous_matrix1=percentage_matrix1      #保留一个比重矩阵
percentage_matrix1[percentage_matrix1==0]=1
changed_matrix1=percentage_matrix1     #由于指数运算时，零没有定义，所以将0换为1，根据公式取对数时为0不影响结果
#计算熵值
k=1/(np.log(3))   #三代表的是矩阵的行数
p=np.log(changed_matrix1)
e=-k*np.sum(previous_matrix1*p,axis=0)     #计算出不同指标的熵值
print(e)
#计算差异系数
g=1-e     #g返回的是一个矩阵
print(g)
w=g/np.sum(g)     #计算不同指标的权重
print(w)     #w返回的也是一个行矩阵
     #最终得分=不同指标权重乘不同方案的标准化矩阵
final=np.array([w,w,w])     #对一行矩阵扩充转为相同类型的矩阵
f=normalized_matrix1*final
score1=sum(f[0])
score2=sum(f[1])
score3=sum(f[2])
print(score1,score2,score3)



























