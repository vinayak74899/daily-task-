# oop >> object oriented programming 
# 1. class >> class is a collection of data member and member function . 2. object>> object is a blueprint of the class (or we can say key of the class to acess data).
# oops pillars . 1. encapsulation 2. inheritence 3. polymorphism 4. abstraction . 
# class student :
#     def show_data (self):
#         print(f" the student name is {self.name} and  the roll no is {self.roll}")
#     def student_data(self,name,roll):
#         self.name = name 
#         self.roll = roll
# obj1 = student()
# # obj2 = student()
# obj1.student_data("jatin",103)
# # obj2.student_data("raj",600)
# obj1.show_data()
# # obj2.show_data()            

# class 
# class kishan :
#     name = "kishan"
#     rollno = 181
#     age = 20
#     def student_data(self):
#         print(f"this is name {self.name} and the roll no is {self.rollno} and {self.age}")
# a1= kishan()      
# a1.student_data() 

# class bus :
#     def show_data(self,name,rollno):
#         print(f"this is a {name} and and rollno is {rollno}")
# a1=bus()
# a1.show_data("kishan",181)

# 1. encapsulation>> wrapping of  data in a single unit  is called encapsulation .

# cunstructor .
# special function .
# fucntion with no name we will create using __init__.
# # it will automatically called once the object created .
# class student :
#     def __init__(self):
#         print("constructor")
# obj = student()        

# class student :
#     def __init__(self,a=0,b=0):
#         if a==0 and b==0:
#             print("value is not given ")
#         if a!=0 and b==0:
#             print(a)
#         if a!=0 and b!=0:
#             print(a+b)        

# obj = student( )        



# inheritence 


class employee:
    def __init__ (self,name,id):
        self.name= name 
        self.id = id
class programmer(employee):
    def showll(self):
     print(f"this is a inheritance")    
    def showdata(self):
        print(f"this name of employee {self.id} is {self.name}")

e = programmer("kishan",22)
e.showll()

#1. single inheritance 2., multiple inheritance , 3. multilevel inheritance . 4





# prcatice test paper 
# 1. question .
# n = "welcome"
# n = input("enter a value:")
# ans = n[-1] + n[1:-1] + n[0]
# print(ans)

# name = "welcome to cybrom"

# n = 5 
# for i in range (1,n+1):
#    print(" "*(n-i)+ "*"*i )

   # ascii value 

for i in range (128):
   print(f"the ascii value is {i}")   

   