n =int(input("enter a number  "))

temp =n
sum =0
pow = len(str(n))

while temp>0:
    r= temp%10
    sum =sum + r**pow
    temp//=10
    
if n == sum:
    print("Armstrong")
else:
    print("Not Armstrong")
    

# armstrong numbers  Concept  :  153 => 1^3 + 5^3 +3^3
# 370,371,407,1634


# n = 1238574
# print(len(n))  # TypeError


num = 1238574

length = len(str(num))
print(f"length of {num}: {length}")
