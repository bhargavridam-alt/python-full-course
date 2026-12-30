# class Student:
#     # constructor method.(as soon as the object get created this runs.)i.e it is the optimal way to set the details of the instance.
#     # if it is not created then at first the values were same as of attributes.
#     def __init__(self,name:str,roll:int,gender:str,age:int) -> None:
#         self.name = name
#         self.roll = roll
#         self.age = age
#         self.gender = gender


    # class variable.(kind of universal and same for instances just an attribute.)
    # school = "montessori Nargis Dutt public school"


#     #Attributes
#     # name = ""
#     # roll = 0
#     # gender = ""
#     # age = 0
#     # methods
#     # def telldetails(self,name:str,roll:int,gender:str,age:int) -> None:
#     #     self.name = name 
#     #     self.roll = roll
#     #     self.age = age
#     #     self.gender = gender
#     # def setdetails(self):  the way to ask input.
#     #     self.age = int(input("age:"))
#     #     self.roll = int(input("roll"))
#     #     self.gender = input("gender")
#     #     self.name = input("name")
#     #function inside the class is called as method.
#     #the object calls (self is the object i.e it can be Stu1/stu2)
#     def details(self) -> None: 
#         print(self.name)
#         print(self.age)
#         print(self.roll)
#         print(self.gender)


# #Object/instance

# Stu1 = Student()
# Stu1.telldetails("ridam",10,"male",18)
# stu2 = Student()
# stu2.telldetails("amrit",9,"female",19)

# # Stu1.roll = 10
# # Stu1.name = "Ridam Bhargav"
# # Stu1.age = 18
# # Stu1.gender = "Male"
# # stu2.name = "amrit"
# # stu2.roll = 9
# # stu2.gender = "female"
# # stu2.age = 19
# # print(stu2.age) # instance variable.
# # print(Stu1.gender)
# # print(Stu1.roll)
# # print(stu2.name)

# Stu1.details()
# stu2.details()





"""
practice--
"""
# class StudentMark:
#     def __init__(self,name:str,marks:list[int]):
#         self.name = name
#         self.marks = marks
#     def total(self):
#         return sum(self.marks)
#     def avg(self):
#         return sum(self.marks)/len(self.marks)
#     def grade(self):
#         if sum(self.marks)>90:
#             return "A"
#         elif sum(self.marks)>80:
#             return "B"
#         elif sum(self.marks)>50:
#             return "C"
#         elif sum(self.marks)>33:
#             return "D"
#         else:
#             return "Fail"

# stu1 = StudentMark("ridam",[24,22,20,25])
# print(stu1.avg())
# print(stu1.total())
# print(stu1.grade())


# encapsulation.
# class bank:
#     def __init__(self,name:str,balance:int) -> None:
#         self.name = name
#         # self.balance = balance
#         self.__balance = balance #private not accessible.
#     def amount(self,amount: int) -> None:
#         if amount < 0:
#             print("print invalid amount")
#         else:
#             self.__balance += amount
#     def getbal(self):
#         return self.__balance

# cus1 = bank("ridam",2000)
# print(cus1.getbal())
# cus1.amount(1000)
# print(cus1.getbal())

# # here when we use __ actually what happens. python turn this into _bank__balance i.e _class__method
# print(cus1._bank__balance) # it is also known as name mangling.
# # still accessible actually it's not a real security it's just a strong discouragement to tell other developer not to access it.



# getter and setter
# class stu:
#     def __init__(self,name) -> None:
#         self.__name = name

#     # Getter
#     def get_name(self):
#         return self.__name

#     # setter
#     def set_name(self,name):
#         self.__name = name

# stu1 = stu("Ridam")
# stu1.set_name("Rupali") #set new name.
# print(stu1.get_name())



# @property decorater.
# class stu:
#     def __init__(self,name) -> None:
#         self.__name = name
#     @property
#     def name(self):
#         return self.__name

#     @name.setter
#     def name(self,new):
#         self.__name = new
# stu1 = stu("Ridam")
# print(stu1.name) # here i didn't use the brackets for method because now that is not a method anymore it's a property now.
# stu1.name = "Rupali" # set value to rupali without using bracket that is it's a property too.
# print(stu1.name)


# inheritance.
# a class(child class) using methods or attributes of other class(parent class).
#  child = parent + extras.

# class animal:
#     def __init__(self,name:str,age:int) -> None:
#         self.name = name
#         self.age = age
#     def speak(self) -> None:
#         print(f"{self.name} can speak")
#     def sleep(self) -> None:
#         print(f"{self.name} can sleep")

# class cat(animal):
#     def sound(self):
#         print("meow")
#     def leg(self):
#         print(4)

# persian = cat("sonny",7)
# persian.speak()
# persian.sleep()
# persian.sound()
# persian.leg()
# here i called some that weren't on class of cat but they were on the parent class i.e animal.


# method overidding.
# having a same method in parent class as well as in child class.
# the method in child class will override the parent method.



# super() function.
# now, after overriding if we want to access the parent method then we can use super() in place of self.
# e.g
# class animal:
#     def __init__(self,name:str,age:int) -> None:
#         self.name = name
#         self.age = age
#     def speak(self) -> None:
#         print(f"{self.name} can speak")


# class cat(animal):
#     def speak(self) -> None:
#         super().speak()
#         print("it's speaking.")

# c1 = cat("gonny",10)
# c1.speak()
# output - gonny can speak
#          it's speaking.
# super() is most useful in init as what if we want constructor in child then the parent instructor is called in childs instructor.


# multilevel inheritance
# class animal: #grandparent
# class mammal(animal): #parent
# class whale(mammal): # child

# multiple inheritance
# class developer:
# class coder:
# class me(developer,coder): #here if there's same method in developer coder and if we call it in me then the highest priority is of developer as it is first in the bracket.

# hierarical inheritance.
# many children and just one parent.
# class animal:
# class dog(animal):
# class cat(animal):
# class cow(animal):

# to check priority(precedence) we can use mro (method resolution order).
# child.__mro__ (syntax) it returns the order.


# abstraction
from abc import ABC, abstractmethod
class shape(ABC):#now it's an abstract class
    @abstractmethod
    def area(self):# and. this is an abstract method.
        pass
    @abstractmethod
    def peri(self):
        pass

class rectangle(shape):
    def __init__(self,l,b):
        self.length = l
        self.breadth = b
    def area(self):# now as they are abstract methods i have to take area and perimeter in all instances
        return self.length*self.breadth
    def peri(self):
        return 2*(self.length+self.breadth)
    
class circle(shape):
    def __init__(self,r):
        self.radius = r
    def area(self):
        return 3.14*(self.radius**2)
    
rec = rectangle(3,3)
print(rec.area())
print(rec.peri())
