import numpy as np
matrix1=np.array([[1,2,4],[1/2,1,2],[1/4,1/2,1]])     #不同指标的权重
eigenvalues, eigenvectors = np.linalg.eig(matrix1) #找到方阵的特征值和特征向量
max_eigenvalue_idx = np.argmax(eigenvalues)      #找到最大特征值
CI=(max(eigenvalues)-3)/(3-1)              #进行一直性检验，3为方阵的阶数
RI=0.58                           #查表得RI
a=  CI/RI
print(a)
max_eigenvector1 = eigenvectors[:, max_eigenvalue_idx]     #对应的特征向量
x_max=np.max(max_eigenvector1)       #矩阵进行归一化
x_min=np.min(max_eigenvector1)
normalized_matrix1=(max_eigenvector1-x_min)/(x_max-x_min)
print("最大特征值对应的特征向量:", max_eigenvector1)
print('最大特征值：',max(eigenvalues))


matrix2=np.array([[1,2,3],[1/2,1,4],[1/3,1/4,1]])     #相同指标1，不同的方案
eigenvalues, eigenvectors = np.linalg.eig(matrix2) #找到方阵的特征值和特征向量
max_eigenvalue_idx = np.argmax(eigenvalues)      #找到最大特征值
CI=(max(eigenvalues)-3)/(3-1)              #进行一直性检验，
RI=0.58                           #查表得RI
a=  CI/RI
print(a)
max_eigenvector2 = eigenvectors[:, max_eigenvalue_idx]     #对应的特征向量
x_max=np.max(max_eigenvector2)       #矩阵进行归一化
x_min=np.min(max_eigenvector2)
normalized_matrix2=(max_eigenvector2-x_min)/(x_max-x_min)
print("最大特征值对应的特征向量:", max_eigenvector2)
print('最大特征值：',max(eigenvalues))


matrix3=np.array([[1,2,3],[1/2,1,2],[1/3,1/2,1]])     #相同指标2，不同的方案
eigenvalues, eigenvectors = np.linalg.eig(matrix3) #找到方阵的特征值和特征向量
max_eigenvalue_idx = np.argmax(eigenvalues)      #找到最大特征值
CI=(max(eigenvalues)-3)/(3-1)              #进行一直性检验，
RI=0.58                           #查表得RI
a=  CI/RI
print(a)
max_eigenvector3 = eigenvectors[:, max_eigenvalue_idx]     #对应的特征向量
x_max=np.max(max_eigenvector3)       #矩阵进行归一化
x_min=np.min(max_eigenvector3)
normalized_matrix3=(max_eigenvector3-x_min)/(x_max-x_min)
print("最大特征值对应的特征向量:", max_eigenvector3)
print('最大特征值：',max(eigenvalues))

matrix4=np.array([[1,4,2],[1/4,1,1/2],[1/2,2,1]])     #相同指标3，不同的方案
eigenvalues, eigenvectors = np.linalg.eig(matrix4) #找到方阵的特征值和特征向量
max_eigenvalue_idx = np.argmax(eigenvalues)      #找到最大特征值
CI=(max(eigenvalues)-3)/(3-1)              #进行一直性检验，
RI=0.58                           #查表得RI
a=  CI/RI
print(a)
max_eigenvector4 = eigenvectors[:, max_eigenvalue_idx]     #对应的特征向量
x_max=np.max(max_eigenvector4)       #矩阵进行归一化
x_min=np.min(max_eigenvector4)
normalized_matrix4=(max_eigenvector4-x_min)/(x_max-x_min)
print("最大特征值对应的特征向量:", max_eigenvector4)
print('最大特征值：',max(eigenvalues))


car_matrix=np.array([max_eigenvector2,max_eigenvector3,max_eigenvector4])   #构成方案为列，指标因素为行的矩阵
max_eigenvector1=np.array([max_eigenvector1,max_eigenvector1,max_eigenvector1])    #将一行矩阵扩充为三行矩阵
max_eigenvector1_1= max_eigenvector1.T   #行矩阵转置为列矩阵，使他们一一对应
final=car_matrix*max_eigenvector1_1        #与不同的权重指标相乘得出最后的大小
print(final)
car_1=np.sum(final[:,0])      #对列元素进行求和
car_2=np.sum(final[:,1])
car_3=np.sum(final[:2])
print(car_1,car_2,car_3)

