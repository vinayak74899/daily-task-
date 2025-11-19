# Write a Python program to reverse a string.
# Write a Python program to check if a number is prime.
# Write a program to count vowels in a string.
# Write a Python program to find factorial of a number.
# Write a program to check palindrome string.
# Write a program to print Fibonacci series.
# Write a program to count frequency of words in a sentence.
# Write a program to swap two numbers without using a third variable.
# Write a Python program to find largest of three numbers.
# Write a program to print all even numbers between 1 and 100.

# prime number .
# num = int(input("enter a number:"))
# prime=0
# for i in range(1,num+1):
#     if num%i==0:
#        prime+=1
# if prime==2:
#     print(" prime number:") 
# else:
#     print("not prime number:")       

# count vowels .
# n=input("enter a string ")
# a = "aeioudjbra"
# count =0
# for i in n:
#     if  i in a:
#         count+=1
# print(count)        

# factorial number.
# n = int(input("enter a number"))
# fac=1
# for i in range(1,n+1):
#     fac=fac*i
    
# print(fac)    

# # pallindrome string .
# name = "KISHAN"
# for i in name[::-1]:
#     print(i, end="")
# if i==name:
#     print(f"pallindrome string",{i})
# else:
#     print(f"not pallindrome string:,{i}")

# print(name[::-1])       

# pallindrome number .
# n = int(input("enter a number :"))
# copy = n
# rev = 0
# while n>0:
#     rev =rev*10+n%10
#     n//=10
# if copy==rev:
#     print("pallindrome number:")
# else:
#     print("not pallindrome number :")        




li = [1,2,3,4,5]
li2=[5,6,8,9,3]
add = li+li2
print(add)



print("hello")
print("world!")4