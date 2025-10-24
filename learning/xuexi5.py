dict={'YYDS':'对好的事物夸赞','byd':'对坏的事物摒弃嫌弃','mlgb':'辱骂词汇'}
dict ["诗人握持"] = '对某些行为不像是人为的称呼'
del dict['byd']
print('YYDS'in dict)


answer=input("请输入你想要查询的流行语：")
if answer in dict:
    print('你查询的'+answer+'含义如下：')
    print(dict[answer])
else:
    print('抱歉，未找到你所查询的流行语')
    print('当前本词条收录词条为：'+str(len(dict)) +'条')
    #简易字典制作
name=input('请输入你的名字：')
print(name)