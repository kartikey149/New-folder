# class Student:
#     #default constructors
#     def __init__(self):
#         pass
#     college_name='smpps'#obj attr
#     #parameterizeddd constructors
#     def __init__(self,fullname,marks):#fullname marks are the attribute of the class like variables other than self
#         self.name=fullname#object attribute
#         self.marks=marks
#         print("adding new student to database")
# s=Student("kartikey",23)#object
# print(s.name,s.marks)
# s1=Student("vinayak",21)#object
# print(s1.name,s1.marks)
# class Student:
#     def __init__(self,name,marks1,marks2,marks3):
#         self.name=name
#         self.marks1=marks1
#         self.marks2=marks2
#         self.marks3=marks3
#         self.averag=(self.marks1+self.marks2+self.marks3)/3
        
#     def average(self):
#         print(f" {self.name}  you got {self.marks1} , {self.marks2} , {self.marks3} and your average is {self.averag}")
# name=input("enter your name: ")
# marks1=float(input("enter your marks in sub 1: "))
# marks2=float(input("enter your marks in sub 2: "))
# marks3=float(input("enter your marks in sub 3: "))
# d=Student(name,marks1,marks2,marks3)
# d.average()
class Account:
    def __init__(self,balance,accountno):
        self.balance=balance
        self.accountno=accountno
    
    def debit(self,amount):
        self.amount=amount
        self.balance=self.balance+self.amount
        print(f"succesfully credited and your updated balance is {self.balance}")
    def credit(self,amoun):
        self.amoun=amoun
        if self.balance>=self.amoun:

            self.balance=self.balance-self.amoun
            print(f"succesfully debited {self.amoun} from your account and youur updated balance is {self.balance}")
        else:
            print("enter valid amount")


s=Account(1000,123456)
while True:

    a=int(input("""enter choice:
                1. debit
                2. credit:
                """))

    if a==1:
        amount=int(input("enter amount to deposit: "))
        s.debit(amount)
    elif a==2:
        amoun=int(input("enter amount to withdraw: "))
        s.credit(amoun)
    else:
        print("valid amount")
        break