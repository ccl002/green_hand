temperature_dict={'1510':'36.6','1929':'37.0','1229':'36.7','1240':'36.8','1260':'36.9'}
for staff_id,temperature in temperature_dict.items():#变量名：可迭代对象可对应两个
    if temperature>=str(37):
        print(staff_id)
#经典求和
#total=0
#for i in range(1,101):
 #   total=total +i
#print(total)
#求平均数
total=0
count=0
user_input=input("请输入数字，完成后输入a终止程序:")#
while user_input!="a":
    total=total+int(user_input)
    count =count+1
    user_input = input("请输入数字，完成后输入a终止程序:")
average=int(total)/int(count)
print('你所求的平均数为'+str(average))



