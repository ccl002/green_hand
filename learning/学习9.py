class Employee:
    def __init__(self,id,name):
        self.id=id
        self.name = name
    def print_info(self):
        print (f'员工工号: {self.name}员工名字:{self.id}' )
    def salary(self):
        salary=5000
class Sales(Employee):        #括号里继承的那类
    def __init__(self,id,name,sale_number):          #描述自身属性
        super().__init__(name,id,)  #继承父类写法
        self.sale_number=sale_number
    def calculate_monthly_salary(self):
        sum=self.sale_number*1.1
        return print('你的工资为',sum)
class Manager(Employee):
    def __init__(self,id,name,monthly_salary):          #描述自身属性
        super().__init__(name,id)   #继承父类
        self.monthly_salary=8000
    def calculate_monthly_salary(self):
        return print('你的工资为',self.monthly_salary)
class Sale_Manager(Manager, Sales):
    def __init__(self,id,name,monthly_salary,sale_number):
        self.name = name
        self.id=id
        self.monthly_salary=5000
        self.sale_number=sale_number
    def calculate_monthly_salary(self):
        sum=self.sale_number*1.05+self.monthly_salary
        return print('你的工资为',sum)
张三=Sale_Manager(1001,'张三',5000,500)
张三.print_info()     #调用父类方法
张三.calculate_monthly_salary()






