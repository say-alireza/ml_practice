print("please enter your sentence")
x = input().split()

ls = list(x)
dict = {}
for i in ls :
    dict [i] = ls.count(i) 

print(dict)