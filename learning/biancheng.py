score=0
print('1.你爱说话吗？')

print('a.不爱说话 b.偶尔说话 c,爱说话')
ans=input()
if ans=='a'or ans=="A":
    score=score+1
elif ans=='b' or ans=='B':
    score=score+2
else:
    score=score+3
print(score)
print('2.你觉得哪种动物能代表你的性格呢？')

print('a.猪 b.猴子 c.狗')
ans=input()
if ans=='a'or ans=="A":
    score=score+1
elif ans=='b' or ans=='B':
    score=score+2
else:
    score=score+3
print(score)
print('3.你觉得自己长得帅吗？')

print('a. 不帅b.一般帅 c,帅')
ans=input()
if ans=='a'or ans=="A":
    score=score+1
elif ans=='b' or ans=='B':
    score=score+2
else:
    score=score+3
print(score)
print('4.你觉得自信吗？')

print('a.不自信b.有点自信 c,自信')
ans=input()
if ans=='a'or ans=="A":
    score=score+1
elif ans=='b' or ans=='B':
    score=score+2
else:
    score=score+3
print(score)
if 4<=score<=6:
    print('你是一个不善于表达的人，但内有乾坤，未来大有可为')
elif 7<=score<=9:
    print('你是一个正常人')
else:
    print('你是一个积极向上的人')