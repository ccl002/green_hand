# a='天苍苍，野茫茫，风吹草低见牛羊，咩咩咩。'
# from collections import Counter     #计数工具
# char_count=Counter(a)
# print(char_count)
# input('输入你的姓名，开始抽奖吧。')
# import random
# c=list(range(1,11))
# a=random.sample(c,1)
# if  a==10:
#     print('你抽取的是一等奖，恭喜你')
# elif a==9 or a==8:
#     print('你抽取的是二等奖，恭喜你')
# elif a==7 or a==6 or a==5:
#     print('你抽的是三等奖，恭喜你')
# else:
#     print('很遗憾，感谢参与此次活动')
from datetime import datetime
birthday=datetime(2024,12,29)
currentday=datetime(2024,11,5)
days=birthday-currentday
print(days)





