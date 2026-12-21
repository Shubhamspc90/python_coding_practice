
def factorial(num):
    if num==0 or num==1:
        return 1
    else:
        return num * factorial(num-1)
    
    

n= int(input("Enter a number  "))
if n<0:
    print("invalid input")
else:
    print(factorial(n))