# list -comorehension 
# 1-list 2-set 3- tuple (generator) 4-dictionary
#list name =[i for i in range(1,11)] 
# li= [i for i in range(1,11)]
# print(li)

# for i in range (1,11):
# if else
# data = [i for i in range(1,21)if i%2!=0] ///i%2==0.
# print(data)

# 1 - square of a number from 1 to 10.
# data = [i**2 for i in range(1,11) ]
# print(data)

# # square of  a number which is divisible by 3
# data = [i**2 for i in range(1,21) if i%3==0]
# print(data)

# # square of a number which is divisible by 5 and 6.
# data =[i**2 for i in range(1,100) if i%5==0 and i%6==0]
# print(data)

# # store only vowels from a list.
# data = [i for i in "python world" if i in "oo"]
# print(data)

# # store only positive data in a list.
# data = [i for i in [-1,2,4,-8,7,2,-8,-2] if i>=0  ]
# print(data)


#1.print even odd.
# ans = ["even" if i%2==0 else "odd" for i in range(1,11)]
# print(ans)
# for i in range(1,11):
#     if i%2==0:
#         print("even")
#     else:
#         print("odd")

# 1- check the person is pass or fail passing marks above 33 for ex- [11,56,34,67,89,23,16,90].  [56,67,89,90,34]

# data = [ i for i in [11,56,34,67,89,23,16,90] if i>33]
# print(data)

# data = [  "pass" if i>33 else "fail" for i in [11,56,34,67,89,23,16,90] if i>33]
# print(data)

# # 2- only store a word which length is above 5.  li = ["python","c++","java","cybrom"]  output= ["python","cybrom"]
# data = [i for i in ["python","c++","java","cybrom"] if  len(i)>5]
# print(data)


#1. Generate a list of even numbers from 1 to 20.
# 2. Convert all characters of a string "python" into uppercase.
# 3. Create a list of cubes of odd numbers from 1 to 15.
# 4. Extract vowels from the string "comprehension".
# 5. From a list [10, 25, 30, 45, 60, 75, 90], create a new list containing only numbers
# greater than 40.
# 6. Create a list of the first letter of each word in ["apple", "banana", "cherry"].
# 7. Flatten a nested list [[1,2],[3,4],[5,6]] into a single list.
# 8. Create a list of (x, y) pairs where both are between 1 and 3 (Cartesian product).
# 9. Extract all words longer than 4 letters from "Python list comprehension is powerful".
# 10. From a sentence, extract words that start with a vowel.


# #1. Generate a list of even numbers from 1 to 20.
# data = [ i for i in range(1,21) if i%2==0]
# print(data)

# # 2. Convert all characters of a string "python" into uppercase.
# data = "python"
# ans = [i.upper() for i in  data]
# print(data)

# 3. Create a list of cubes of odd numbers from 1 to 15.
# num = [i**3 for i in range (1,16) if i%2!=0]
# print(num)

# 4. Extract vowels from the string "comprehension".
# li = "comprehension"
# ans = [i for i in li if i in "aeiou"]
# print(ans)

# 5. From a list [10, 25, 30, 45, 60, 75, 90], create a new list containing only numbers
# # greater than 40.
# num = [10, 25, 30, 45, 60, 75, 90]
# ans = [i for i in num if i>=40]
# print(ans)

# 6. Create a list of the first letter of each word in ["apple", "banana", "cherry"].
# list = ["apple", "banana", "cherry"]
# a = [i[0] for i in list]
# print(a)

# 7. Flatten a nested list [[1,2],[3,4],[5,6]] into a single list.
# lis = [[1,2],[3,4],[5,6]]
# b = [ j for i in lis  for j in i ]
# print(b)

# 8. Create a list of (x, y) pairs where both are between 1 and 3 (Cartesian product).
# postponed .

# 9. Extract all words longer than 4 letters from "Python list comprehension is powerful".
# list1 = "Python list comprehension is powerful"
# ans = [i for i in list1.split() if len(i)>4]
# print(ans)


# # 10. From a sentence, extract words that start with a vowel.
# wor = "this is a boy "
# a = [i for i in wor.split() if i[0] in "aeiou"]
# print(a)

# 2. Tuple Comprehension (using tuple())

# 1. Create a tuple of squares from 1 to 5.
# tuple(x**2 for x in range(1,6))
# 2. Create a tuple of even numbers from 2 to 10.
# 3. Convert a list ['a', 'b', 'c'] to uppercase letters as a tuple.
# 4. Create a tuple of cubes of numbers from 1 to 7.
# 5. Create a tuple of lengths of words in ["hi", "python", "list"].
# 6. Generate a tuple of numbers divisible by 7 between 1 and 50.
# 7. Convert the characters of a string "hello" into a tuple.
# 8. Create a tuple of all vowels present in "education".

# 1. Create a tuple of squares from 1 to 5.
# a = tuple(i**2 for i in range(0,9))
# print(a)

# 2. Create a tuple of even numbers from 2 to 10.
# a = tuple(i for i in range(0,50) if i%2==0)
# print(a)

# 3. Convert a list ['a', 'b', 'c'] to uppercase letters as a tuple.
# list= ['a', 'b', 'c'] 

# 4. Create a tuple of cubes of numbers from 1 to 7.
# a = tuple(i**3 for i in range(0,8))
# print(a)

# 5. Create a tuple of lengths of words in ["hi", "python", "list"].
# a = ["hi", "python", "list"]
# ans = tuple(len(i) for i in a)
# print(ans)

# 6. Generate a tuple of numbers divisible by 7 between 1 and 50.
# a = tuple(i for i in range(1,51) if i%7==0)
# print(a)


# 7. Convert the characters of a string "hello" into a tuple.
# a = "hello"
# ans =tuple(i for i in a)
# print(ans)


# 8. Create a tuple of all vowels present in "education".
# a ="education"
# ans = tuple(i for i in a if i in "aeiou")
# print(ans)



# 3. Set Comprehension Questions

# 1. Create a set of squares from 1 to 10.
# {x**2 for x in range(1,11)}
# 2. Create a set of even numbers from 1 to 20.
# 3. Create a set of characters from "banana".
# 4. From [1,2,2,3,4,4,5], create a set of unique elements.
# 5. Create a set of numbers from 1–30 divisible by 3 or 5.
# 6. Generate a set of cubes for numbers 1–10 but only include cubes < 100.
# 7. Create a set of squares for only odd numbers between 1 and 15.


# 1. Create a set of squares from 1 to 10.
# ans = {i**2 for i in range(1,11)}
# print(ans)


# 2. Create a set of even numbers from 1 to 20.
# a=set(i for i in range(1,21) if i%2==0)
# print(a)

# # 3. Create a set of characters from "banana".
# ans =set(i for i in "banana" )
# print(ans)

# # 4. From [1,2,2,3,4,4,5], create a set of unique elements.
# a =set( i for i in [1,2,2,3,4,4,5])
# print(a)

# 5. Create a set of numbers from 1–30 divisible by 3 or 5.
# k = set(i for i in range(1,31)if i%3==0 and i%5==0)
# print(k)

# # 6. Generate a set of cubes for numbers 1–10 but only include cubes < 100.
# a =set(i**3 for i in range(0,11)if i**3<100)
# print(a)

# 7. Create a set of squares for only odd numbers between 1 and 15.
# a = set(i**2 for i in range(1,16)if i%2!=0)
# print(a)



# 4. Dictionary Comprehension Questions
# 1. Create a dictionary where keys are numbers from 1 to 5 and values are their squares.
# {x: x**2 for x in range(1,6)}
# 2. Create a dictionary from two lists:
# keys = ['name', 'age', 'city']
# values = [‘Jatin’, 22, 'Bhopal']
# {‘name’: ‘Jatin’, ‘age’:22, ‘city’: ‘Bhopal’}
# 3. Convert all keys of a dictionary to uppercase.
# 4. Count the frequency of each character in "python".
# 6. Swap keys and values of a dictionary.
# 7. Filter dictionary items where value > 10.
# 8. Create a dictionary of vowels and their ASCII values.
# 11. Create a dictionary mapping each word in a sentence to its length.
# keys = ['a','b','c','d','e']
# values = [1,2,3,4,5]
# 12. Given a dictionary of student marks, extract students who scored above 80.

# 1. Create a dictionary where keys are numbers from 1 to 5 and values are their squares.
# a = {i:i**2 for i in range(0,6)}
# print(a)

# 2. Create a dictionary from two lists:
# keys = ['name', 'age', 'city']
# values = ["Jatin", 22, 'Bhopal']
# ans = {keys[i]:values[i] for i in range(len(keys))}
# print(ans)

# 3. Convert all keys of a dictionary to uppercase.
# keys = {"name":"jatin","age":90,"city":"bhopal"}
# ans={i.upper() for i in keys}
# print(ans)

# 4. Count the frequency of each character in "python".
# di ="python"
# ans = { i: di.count(i) for i in di }
# print(ans)

# 5.Swap keys and values of a dictionary.
# ans ={j:i for i,j in keys.items()}
# print(ans)

# 7. Filter dictionary items where value > 10.
# data ={100:11,99:90,80:70,90:2}
# ans ={ i:j for i,j in data.items() if j>10}
# print(ans)

# 8. Create a dictionary of vowels and their ASCII values.
# a = "pyhton world programming"
# ans ={i:ord(i) for i in a if i in "aeiouAEIOU"}
# print(ans)

# 11. Create a dictionary mapping each word in a sentence to its length.
# keys = ['a','b','c','d','e']
# values = [1,2,3,4,5]
# keys = ['a','b','c','d','e']
# values = [1,2,3,4,5]
# ans = {keys[i]:values[i] for i in range(len(keys))  }
# print(ans)

# 12. Given a dictionary of student marks, extract students who scored above 80.
# keys ={"kishan":98,"shrikant":89,"kpail":100,"raj":89,"ram":99,"ramji":77,"ritik":66}
# ans = {i:j for i,j in  keys.items() if j>80 }
# print(ans)
