class Employee():
    no_of_empls = 0
    raise_amount = 1.04
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '' + last + '@company.com'
        Employee.no_of_empls += 1
    def fullname(self):
        return f'{self.first} {self.last}'
    def pay_raise(self):
        self.pay = int(self.pay * Employee.raise_amount)
         
        
employee_1 = Employee('Glen','Givan',100000)
employee_2 = Employee('Gson','Horace',120000)
print(employee_1.first)
print(employee_2.last)
print(employee_1.email)
print(employee_1.fullname())
print(employee_2.fullname())
print(employee_1.pay)
employee_1.pay_raise()
print(employee_1.pay)
employee_1.raise_amount = 1.05
print(employee_1.__dict__)