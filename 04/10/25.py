# s = "kishan"
# if s == s[::-1]:
#     print("pallindrom ")
# else:
#     print("pallindrom")    



# num = input("enter a number :")




# check the string is an anagram or not.
s1 = "anagram"
s2 = "aaagrx1"

if len(s1)!= len(s2):
    print("not anagram")
else:
    data1 = {}
    data2 = {}
    for i in s1:
        data1[i]=data1.get(i,0)+1
    for i in s2:
        data2[i]=data2.get(i,0)+1
    if data1==data2:
        print("anagram")
    else:
        print("not anagram")        


# convert lower to upper case and upper to lower case.
# ex- Hello
# hEllo
str = "Hello"
print(str.lower())

s = "Hello"
ans = ""
for i in s:
    if i.islower
