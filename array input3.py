# 3. Using append() + For Loop

numbers = []
n = int(input("How many numbers: "))

for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)

print(numbers)