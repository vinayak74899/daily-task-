# return type with argument .
# def plusone (num):
#     return num+1
# ans = plusone(9)
# print(ans)
# def plusone(num):
#     print(num+1)
# plusone(9)
# def addition(a,b):
#     return (a+b)
# num1 = int(input("enter a number :"))
# num2 = int(input("enter a number :"))
# ans = addition(num1,num2)
# print(ans)

# non return type with argument
# def plusone(num):
#     print(num+1)
# plusone(11)
# def hello():
#     print("hello")
# hello()        
# def hello():
#     return "hello"
# print(hello())

# factorial. 

# def factorial(num):
#     ans = 1
#     for i in range(1,num+1):
#         ans*=i
#     return ans
# print(factorial(5))
# a = factorial(6)
# print(a)        


# def fac(num):
#     ans =1 
#     for i in range(1,num+1):
#         ans*=i
#     return ans
# a = fac(8)
# print(a)    


# return type without argumnet.
# def print1to10():
#     for i in range(1,11):
#         return i
    
# print(print1to10)

# 1- prime number . 
# def prime(num):

        
            
        

        
                       





    


 
# # # 2- sum of n natural number .
# def sum(num):
#     ans = 0
    

#     for i in range(1,num+1):
#         ans+=i
#     return ans
# a=sum(22) 
# print(a)   

# 3- reverse a number .
# def rev(num):
#     re = 0
#     while num>0:
#         digit = num%10
#         re = re*10+digit
#         num = num//10
#     return re
# ans = rev(123)
# print(ans)    

        

# 4 - pallindrome .
# def rev(num):
#     rev = 0
#     ans = num
#     while num>0:
#         digit = num%10
#         rev = rev*10+digit
#         num = num//10
#     if rev==ans:
#         print("pallindorme")
#     else:
#         print("not pallindrome") 

#     return num
# rev(121)
# # 5 - amstrong .

# def rev(num):
#     rev = 0
#     ans = num
#     while num>0:
#         digit = num%10
#         rev += digit**3
#         num = num//10
#     if rev==ans:
#         print("armstrong number")
#     else:
#         print("not armstrong number") 

#     return num
# rev(155)

# rev number.
# def reverse(num):
#      return str(num)[::-1]
# print(reverse(123))

#  pallindrome.

# def pallindrome(num):
#     if str(num)==str(num)[::-1]:
#          return "pallindrome"
#     else:
#          return "not pallindorme"
# print(pallindrome("kaman"))    


# armstrong number:
# def amstrong(num):
#     ans =0
#     a = num
#     while num>0:
#         digits = num%10
#         ans += digits**3
#         num = num//10
#     if a==ans:
#         return "amstrong number "
#     else:
#         return "not amstrong number :" 
# b= int(input("enter a 3 digit  number only :"))    
# print(amstrong(b))       



# sum of element in list using function.
# def li(num):
#     ans = 0
#     for i in  num:
#         ans+=i
#     return ans
# l = [1,2,3,4,5,7]
# ans = li(l)
# print(ans)



# def print1to10():
#     for i in range (1,11):
#         yield i 

# ans = print1to10()
# #print(next(ans))
# for i in ans:
#     print(i,end=" ")    


# types of argument .
# 1 - positional argument .
# def student_data(name, rollno):
#     print(f"hello {name} your roll no{rollno}")
# student_data(1021,"raj")

# # 2- keyword argument.
# def student_data(name, rollno):
#     print(f"hello {name} your roll no{rollno}")
# student_data(rollno=1021,name="raj")


# 3- default argument .
# def addition (a=0,b=0):
#     if b==0 and a!=0:
#         print(a+b)
#     if a==0 and b==0:
#         print("both the values is not given ")
#     if a!=0 and b!=0:
#         print(a+b)
# addition()                


#4-  variable length argument .
#5- keyword variable length argument.