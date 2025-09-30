# num = int(input("enter a number:"))
# rev = 0
# a = num
# while(num>0):
#     digit = num%10
#     rev += digit*digit*digit
#     num = num//10
    
# if(rev==a):
#     print("armstrong number")
# else:
#     print("not armstrong number ")    

# num = int(input("enter a number:"))
# ans = 0
# a = num
# while(num>0):
#     digit = num%10
#     ans += digit**3
#     num=num//10
# if(ans == a):
#     print("armstrong number :")
# else:
#     print("not armstrong number:")    

# num = input("enter a number :")
# power=(len(num))
# num = int(num)
# ans = 0
# a = num
# while(num>0):
#     digit=num%10
#     ans += digit**power
#     num = num//10
# if(ans==a):
#     print("armstrong number:")
# else:
#     print("not a amstrong number :")        


# remove duplicate from a list.# ex - [1,1,2,2,3,4,5,3]
li = [1,1,2,2,3,4,5,3]
ans = []
for i in li:
    if i not in ans:
        ans.append(i)

print(ans)