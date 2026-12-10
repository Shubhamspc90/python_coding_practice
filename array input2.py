# 2. Using split() + For Loop

number = input("Enter numbers : ").split()

arr =[]

for i in number:
    arr.append(int(i))
    
print(arr)