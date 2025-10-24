
# import random
# my_list=[]
# n=20
# for n in range(n):
#     num=random.randint(-20,20)
#     my_list.append(num)
#
# my_list1=[]
# my_list2=[]
# my_list3=[]
# for i in my_list:
#     if i>0 :
#         my_list1.append(i)
#     elif i==0 :
#         my_list2.append(i)
#     else:
#         my_list3.append(i)
# my_list=my_list1+my_list2+my_list3
# print(my_list)
# import time
# m=time.time()
# a=list(range(101))
# import random
# c=random.sample(a,3)
# c=sorted(c)
# print(c)
# n=time.time()
# print(m-n)
from datetime import datetime
current_time = datetime(2024,11,5)      #星期三
nexttime=datetime(2025,1,20)
days=nexttime-current_time
print(days)     #相隔76天
day=76%7   #余六天，因此next time为星期二
a=76//7     #十个周期
b=a*5+day-2

print("工作日总时间:",b)




