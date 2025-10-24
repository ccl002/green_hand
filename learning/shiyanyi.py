# a=10;b=20
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a%b)
# a=input('请输入你的名字:')
# b=float(input('请输入你的身高（米）:'))
# c=float(input('请输入你的体重(kg):'))
# bmi=c/b**2
# if bmi<18.5:
#     print('过轻')
# elif bmi<25:
#     print('正常')
# elif bmi<28:
#     print('过重')
# elif bmi<32:
#     print('肥胖')
# else:
#     print('严重肥胖')

# c=[]
# def calmuate(b):
#     for i in b:
#         if i%2==0:
#             m=i**2
#             c.append(m)
#         else:
#             continue
# a=[2,5,8,6,3]
# calmuate(a)


class square():
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def sqare(self):
        sqare = self.length * self.width
        return sqare

    def sum_square(self):
        sum = 2 * (self.length + self.width)
        return sum


a = square(12, 8)
square.sqare(a)
square.sum_square(a)
print('面积为：', square.sqare(a), '周长为：', square.sum_square(a))


