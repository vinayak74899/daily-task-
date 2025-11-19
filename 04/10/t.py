# Q.1(a) Write a Python program to change a given string to a newly string
# where the first and last chars have been exchanged.
# Example:
# Input:”welcome”
# Output:”eelcomw”

# Or

# Q.1(b) Write a Python program to count the occurrences of each word in a
# given sentence.
# Example:
# Input:”welcome to cybrom”
# Output:3
# Q.2(a) Write a Python program to check the given number is prime or not.
# Example1 :
# Input:7
# Output:Prime Number
# Example2 :
# Input:70
# Output:Not Prime Number

# Or

# Q.2(b) Write a Python program to print following pattern
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
# Q.3(a) Write a Python program to get the smallest number from a list.
# Example:
# Input:[4,1,5,6,8]
# Output:1

# Or

# Q.3(b) Write a Python program to find the second smallest number in a
# tuple.
# Example:
# Input:(90,32,45,6,1)
# Output:6

# Q.3(a) Write a Python program to get the smallest number from a list.
# Example:
# Input:[4,1,5,6,8]
# Output:1

# Or

# Q.3(b) Write a Python program to find the second smallest number in a
# tuple.
# Example:
# Input:(90,32,45,6,1)
# Output:6
# Q.4(a) Write a program to input basic salary of an employee and calculate
# its Gross salary according to following:
# Basic Salary <= 10000 : HRA = 20%, DA = 80%
# Basic Salary <= 20000 : HRA = 25%, DA = 90%
# Basic Salary > 20000 : HRA = 30%, DA = 95%
# Or

# Q.4(b) Write a program to find the sum of first and last digit of any number.
# Example:
# Input:34256
# Output:9
# Note:(Number should be greater than 2 digits)
# Q.5(a) Write a Python script to concatenate the following dictionaries to
# create a new one.

# Or

# Q.5(b)Write a python program to create class using factorial and power
# function.
# Q.1(b) Write a Python program to count the occurrences of each word in a
# given sentence.
# Example:
# Input:”welcome to cybrom”
# # Output:3
# a = "welcome to python"
# char = 1
# for i in a:
#     if i== " ":
#         char+=1
# print(type(char))    
# # or
# name = "welcome to pyhton"
# ans = len(name.split())
# print(ans)

# Q.1(a) Write a Python program to change a given string to a newly string
# where the first and last chars have been exchanged.
# Example:
# Input:”welcome”
# Output:”eelcomw”


name = "welcome"
first_ch= name[0]
last_ch= name[-1]
new_str=last_ch + name[1:-1]+first_ch
print(new_str)