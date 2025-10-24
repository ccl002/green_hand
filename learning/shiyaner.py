#1为金牌会员，2为银牌会员，3为铜牌会员，4为普通会员
# a=int(input('请输入会员等级（数字只能是1，2，3，4）:'))
# b=float(input('请输入金额（数字）:'))
# if b<100:
#     print(f'您的支付金额为{b}元')
# elif b<500:
#     if a==1:
#         c=b*0.8
#     elif a==2:
#         c=b*0.85
#     elif a==3:
#         c=b*0.9
#     else:
#         c=b*0.95
#     print(f'您的支付金额为{c}元')
# else:
#     if a == 1:
#         c = b * 0.75
#     elif a == 2:
#         c = b * 8
#     elif a == 3:
#         c = b * 0.85
#     else:
#         c = b * 0.9
#     print(f'您的支付金额为{c}元')


def multiply(a):
    c=[]
    for i in a:
        i=i*2
        c.append(i)
    print(a)
    print(c)
a=[2,5,6,4,8]
multiply(a)




