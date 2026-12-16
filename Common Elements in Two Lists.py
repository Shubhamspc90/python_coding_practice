a = list(map(int,input("enter a  first list: ").split()))
b = list(map(int,input("enter a  second list: ").split()))

common = []

for i in a:
    if i in b and i not in common:
        common.append(i)
        
print(common)