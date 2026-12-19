number  = input("enter numbers: ").split()
arr = []

for i in number:
    arr.append(int(i))
    
print(arr)

# logic start
duplicates = []
for i in arr:
    if arr.count(i)>1 and i not in duplicates:
        duplicates.append(i)
        
print("duplicate : ", duplicates)
    