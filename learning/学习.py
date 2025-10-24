try:
    user_age = float(input("请输入你的年龄:"))
    user_weight = float(input('请输入你的体重（单位千克）:'))
    user_height = float(input('请输入你的身高（单位米）:'))
    user_BMI=(user_weight/(user_height**2))
except ValueError:              #输入可能错误的数据类型
    print('您输入的内容不合理，请重新输入正确的数字，并运行程序')
except ZeroDivisionError:
    print ('身高不能为零，请重新输入')
else:print('你的BMI为：' + str(user_BMI))
finally:
    print('程序结束运行')
user_age=float(input("请输入你的年龄:"))
user_weight=float(input('请输入你的体重（单位千克）:'))
user_height=float(input('请输入你的身高（单位米）:'))
user_BMI=(user_weight/(user_height)**2)
print('你的BMI为：' + str(user_BMI))
if user_BMI<18.5:
    print('你的体重偏瘦')
elif user_BMI<25:
    print('你的体重正常')
else :
    print('你的体重偏重')
