import math
a=int(input('请输入参数a'))
b=int(input('请输入参数b'))
c=int(input('请输入参数c'))
r=b*b-4*a*c
if a==0:
    print('方程为一次方程，x=',-c/b)
elif r<0:
    print('方程无实根')
else:
    print('方程的根是x1,x2',(-b-r**0.5)/2*a)