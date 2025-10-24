# import time
# m=time.time()
# for a in range(1,10):
#     for b in range(0,10):
#         for c in range(0,10):
#             if a ** 3 + b ** 3 + c ** 3 == int(f'{a}{b}{c}'):
#                 print(f'{a}{b}{c
class Person:
    def __init__(self, name,id):    #id代表编号
        self.name = name
        self.id = id
    def print_name(self):
        print('他的名字是', self.name,'编号', self.id)
class Athlete(Person):
    def __init__(self, name,id,sport,grade):
        Person.__init__(self, id, name)
        self.sport = sport
        self.grade = grade
    def print_name1(self):
        print('他的名字是', self.name,'编号', self.id,'参加项目',self.sport,'成绩', self.grade)
class Coach(Person):
    def __init__(self, name,id,teached_sport,teached_time):
        Person.__init__(self, id, name)
        self.teached_sport = teached_sport
        self.teached_time = teached_time
    def print_name2(self):
            print('他的名字是', self.name, '编号', self.id, '教授项目', self.teached_sport, '教授时间', self.teached_time)
class Referee(Person):
    def __init__(self, name,id,regulated_sport,regulated_grade):
        Person.__init__(self, id, name)
        self.regulated_sport = regulated_sport
        self.regulated_grade = regulated_grade
    def print_name3(self):
        print('他的名字是', self.name,'编号', self.id,'执行项目',self.regulated_sport,'执行等级', self.regulated_grade)
a=Athlete('zhang',10086,"跑步",9.80)
b=Coach('li',9090,'跑步','9年')
c=Referee('wang',889,"篮球","A")
a.print_name1()
b.print_name2()
c.print_name3()





















