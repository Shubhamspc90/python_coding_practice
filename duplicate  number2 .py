number = list(map(int,input("enter number ").split()))

duplicate = []

for i in number:
    if number.count(i)>1 and i not in duplicate:
        duplicate.append(i)


print(duplicate)