#1. a = int(input("enter a number :"))
# for i in range(a):
#     print("hello world:")

# 2. question
# a = int(input("enter a value "))
# for i in range(a+1):
#     print(i)

# 3. question.
# n = int(input("enter a value "))
# for i in range(n,0,-1):
#     print(i)

# #4. questions.
# n = int(input("enter a value "))
# for i in range (1,11):
#     print(f"{n} * {i} ={n*i}")

# n = int(input("enter a value "))
# sum = 0
# for i in range(n+1):
#     sum+=i
# print(sum)    

# n = int(input("enter a value "))
# sum = 1
# for i in range(1,n+1):
#     sum*=i
# print(sum)    


# n = int(input("enter a value "))
# even = 0
# odd=0
# for i in range(1,n+1):
#     if i%2==0:
#         even+=i
#     else:
#         odd+=i    
# print(f"your even number is {even} and odd number is {odd}")    

# n = int(input("enter a number :"))
# for i in range(1,n+1):
#     if n%i==0:
#         print(i)

# n = int(input("enter a value :"))
# sum = 0
# for i in range(1,n):
#     if n%i == 0:
#         sum+=i
# print(sum)        
# if sum == n:
#     print("perfect number :")
# else :
#     print("not perfect number :")            


# n = int(input("enter a number :"))
# count =0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
# if count==2:
#     print("prime number :")
# else:
#     print("not prime ") 

# name = "KISHAN"   
# print(name[::-1])           

# name = input("enter a number :")  
# b=""
# for i in range(len(name)-1,-1,-1):
#     b+=name[i]
    
# if name==b :
#     print("pallindrome string") 
# else:
#     print("not pallindrome string :")    


# str1= "P@#yn26at^&i5ve"
# char = 0
# digit = 0
# spchar=0
# for i in str1:
#     if i.isdigit():
#         digit+=1
#     elif i.isalpha():
#         char+=1
#     else:
#         spchar+=1    
# print(f"your char is {char} , your digit is {digit} and your spchar is {spchar}")


# while loop questions .
# a = int(input("enter a number :"))
# while a>0:
#     print(a%10)
#     a=a//10

# a = int(input("enter a number:"))
# rev = 0
# while a>0:
#     rev = rev*10+a%10
#     a = a//10
# print(rev)    


# a = int(input("enter a number:"))
# copy = a
# rev = 0
# while a>0:
#     rev=rev*10+a%10
#     a//=10
# if rev==copy:
#     print("pallindrom number :")
# else:
#     print("not pallindrome number:")        
   


# guess number game in pyhton .
# import random
# num = random.randint(1,100)
# print(num)
# tries=0

# while True:


#     guess = int(input("please guess your number between 1 and 100 "))
#     if tries >3:
#         print("your limit exceed")
       
#     else:
#         if num==guess:
#             print("you are right your guessed the number is")
#             tries+=1
#             break
#         elif num<guess:
#             print("go a little lower")  
#             tries+=1
#         elif num>guess:
#             print("go a little higher") 
#             tries+=1     
#         else:
#             print("you are wrong guessed ")
#             tries+=1


           
    
    # if num==guess:
    #     print("you are right your guessed the number is")
    #     tries+=1
    #     break
    # elif num<guess:
    #     print("go a little lower")  
    #     tries+=1
    # elif num>guess:
    #     print("go a little higher") 
    #     tries+=1     
    # else:
    #     print("you are wrong guessed ")
    #     tries+=1



# functions in pyhton .
# 1.positional .,2. keyword argument  3. default argument.
# positional .
# def kishan(a,b):
#     print(f"your sum is {a+b}")
# kishan(1,2)    


# # 2. keyword argument .

# def kishan(name , age):
#     print(f"your name is {name} and your age is {age}")
# kishan(age =22, name = "kissu")    

# 3. default argument .
# def add(a,b=25):
#     print(f"your sum is {a+b}")
# add(11)    


# palllidrome number . 
# def pallindrome(str):
#     rev = ""
#     for i in range(len(str)-1,-1,-1):
#         rev = rev+str[i]
#     if rev==str:
#         print("pallindrome  :")
#     else:
#         print("not pallindrome  :")    
# pallindrome(121)


# def pall(num):
#     copy = num
#     rev = ""
    
#     while num>0:
#         print(num%10)
#         num//=10
#     if rev==num:
#         print(f"pallindorme numnber {copy}:") 
#     else:
#         print(f"not pallindrome number {copy}:")
# pall(121)               


# def hello():
#     return " hello how are you"
# print(hello())