n = input("Enter numbers: ").split()

arr = []

for i in n:
    arr.append(int(i))

# for sorting
arr.sort(reverse=True)
print(arr)