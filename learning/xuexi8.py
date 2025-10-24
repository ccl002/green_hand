class Student :
    sale=10000
    __discount=5000
    def __init__(self, name,id):
        self.name = name
        self.grade ={'语文':0,'数学':0,'英语':0}
        self.id=id
    def print_grade(self):
        print(f'亲爱的{self.name}同学，学号{self.id},你的各科成绩为')
        for course,grade in self.grade.items():
            print(f'{course}:{grade}分')
zeng=Student('zeng',10086)
zeng.grade['语文']=18
zeng.grade['数学']=99
zeng.grade['英语']=102
zeng.print_grade()
print(zeng.sale)
print(zeng._Student__discount)












































