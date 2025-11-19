# 1.accept an integer and print hello world n times .
# num = int(input("enter a number:"))
# for i in range(num):
#     print("hello world")
# 2.print natural number up to n.
# num = int(input("enter a number:"))
# for i in range (1,num+1):
#     print("natural number ",i)    

# 3.reverse for loop print n to 1.
# n = int(input("enter a number :"))
# for i in range(n,0,-1) :
#     print(i)

# 4.take a number as input and print its table .
# n = int(input("enter a number :"))
# for i in range(1,11):
#     print(f"{n}*{i} ={n*i}")

# 5.sum up to n terms .
# sum = int(input("enter a number:"))
# ans = 0
# for i in range(1,sum+1):
#     ans= ans+i
# print(f"your sum is{ans}")

# 6. factorial number.
# fac = int(input("enter a number :"))
# ans = 1
# for i in range(1,fac+1):
#     ans = ans*i
# print(f"the factorial number is {ans}")    

# 7.print all the sum of all even & odd numbers in a range separately.
# n = int(input("enter a number :"))
# even = 0
# odd = 0
# for i in range(1,n+1):
#     if(i%2==0):
#         even +=i
#     else:
#         odd+=i    
        
           
# print(f"your even and odd sum{even},{odd}")

# 8.print all the factors of a number.
# n = int(input("enter a number :"))
# for i in range(1,n+1):
#     if n%i==0:
#         print(f"factor is {i}")

#9. accept a number and check if it a perfect number or not .
# n = int(input("enter a number :"))
# sum = 0
# for i in range(1,n):
#     if n%i==0:
#         sum = sum + i
# if sum==n:
#     print("perfect number: ")
# else:
#     print("not perfect number:")    

# 10.check wether the number is prime or not .
# n = int(input("enter a number :"))
# count = 0
# for i in range(1,n+1):
#     if n%i == 0:
#        count = count+1
# if count == 2:
#     print("your number prime")
# else:
#     print("not prime number")                     
# 11.reverse  a string without using in build function.
# a = "kishan"
# b = ""
# for i in range(len(a)-1,-1,-1):
#     b = b+a[i]
# print(b)      
    
# 12.check string is pallindrome or not .
# a = "naman"
# b = ""
# for i in range(len(a)-1,-1,-1):
#     b = b+a[i]
# if b==a:
#        print("pallindorm ")
# else:
#     print("not pallindorm")          

# 13. count all letter , digit ,and special symbols from a given string 
# given ::str1 = "P@#yn26at^&i5ve" expected outcome : total counts of char,digit,and symbol chars=8 digits = 3 symbol =4
# name = "P@#yn26at^&i5ve"
# char = 0
# digit =0 
# spchar = 0
# for i in name:
#     if i.isdigit():
#         digit+=1
#     elif i.isalpha():
#         char+=1
#     else:
#         spchar+=1
# print(f"you digit is{digit}\n,your character{char}\n,your special character{spchar}")        

# 1.accept an integer and print hello world n times .
# n = int(input("enter a nummber :"))
# for i in range(1,n+1):
#     print("hello world")

# # 2.print natural number up to n.
# n = int(input("enter a nummber :"))
# for i in range(1,n+1):
#     print(i)


# 3.reverse for loop print n to 1.
# n = int(input("enter a nummber :"))
# for i in range(n,0,-1):
#     print(i)

# # 4.take a number as input and print its table .
# n = int(input("enter a nummber :"))
# for i in range(1,11):
#     print(f"{n}*{i}={n*i}")

# 5.sum up to n terms .
# n = int(input("enter a nummber :"))
# sum = 0
# for i in range(1,n+1):
#     sum+=i
# print(f"your sum number is: {sum}")

# 6. factorial number.
# n = int(input("enter a nummber :"))
# ans = 1
# for i in range(1,n+1):
#     ans*=i
# print(f"your factorial is : {ans}")

# 7.print all the sum of all even & odd numbers in a range separately.
# n = int(input("enter a nummber :"))
# even = 0
# odd = 0
# for i in range(1,n+1):
#     if i%2==0:
#         even+=1
#     else:
#         odd+=1
# print(f"your even number count is {even},your odd number count is{odd}")            

# 8.print all the factors of a number.
# fac = int(input("enter a nummber :"))
# for i in range(1,fac+1):
#     if fac%i==0:
#         print(f"your factor is :{i}")

#9. accept a number and check if it a perfect number or not .
# n = int(input("enter a nummber :"))
# sum = 0
# for i in range(1,n):
#     if n%i==0:
#         sum+=i
        
# if(sum==n):
#     print("perfect number:")
# else:
#     print("not perfect number:")  
# 10.check wether the number is prime or not .
# n = int(input("enter a nummber :"))
# count = 0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
# if count==2:
#     print("prime number :")
# else:
#     print("not prime number:")            

# reverse  a string without using in build function.
# name = "kishan"
# # print(name[::-1])
# for i in range(len(name)-1,-1,-1):
#     print(name[i])

# 12.check string is pallindrome or not .
# name = input("enter a name :")
# b = ""
# for i in range(len(name)-1,-1,-1):
#     b+=name[i]
# if b==name:
#     print("pallindorme string")
# else:
#     print("not pallindorme string")    

# 13. count all letter , digit ,and special symbols from a given string 
# given ::str1 = "P@#yn26at^&i5ve" expected outcome : total counts of char,digit,and symbol chars=8 digits = 3 symbol =4
# name = "P@#yn26at^&i5ve"
# str = "P@#yn26at^&i5ve"
# char = 0
# digit = 0
# spchl = 0
# for i in str:
#     if i.isdigit():
#         digit+=1
#     elif i.isalpha():
#         char+=1
#     else:
#         spchl+=1        
# print(f"your total digit is {digit},your total character is {char},your special character is {spchl}")
