n = input("Enter numbers: ").split()

arr = []

for i in n:
    arr.append(int(i))

arr.sort()

print(arr)