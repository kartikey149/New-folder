# class Student:
#     def __init__(self,name):
#         self.name=name
#     @staticmethod
#     def car():
#         print("this car is fortuner")
# s1=Student("kartik")
# print(s1.name)
# del s1.name
# # print(s1.name)
# s1.car()

# class Car:
#     color="white"
#     def park(self):
#         print("car is parked")
#     def start(self):
#         print("car is started")
# class Mustang(Car):
#     def __init__(self,name):
#         self.name=name

# s=Mustang("gt")
# print(s.name)
# s=Mustang("hello")
# print(s.name)
# print(s.park())
class student:
    def __init__(self,phy,chhem,math):
        self.phy=phy
        self.chhem=chhem
        self.math=math
    @property    
    def percentage(self):
        return str((self.math+self.phy+self.chhem)/3)
phy=float(input("enter no."))
math=float(input("enter no."))
chhem=float(input("enter no."))
s=student(phy,chhem,math)
print(s.percentage())
s.chhem=222
print(s.percentage())