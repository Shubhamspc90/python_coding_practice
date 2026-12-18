# Dictionary mein data key:value format mein store hota hai.

student = {}

n = int(input("how many  student  "))

for i in range (n):
    name = input(f"Enter the student{i+1} name:  ")
    marks= input(f"Enter student{i+1} marks:  ")
    
    student[name]=marks
    
print("Dictionary: ",student)
    
    
# Ye 4 lines yaad rakhna: 
# # List
# numbers.append(10)

# # Tuple
# numbers = tuple(numbers)

# # Set
# numbers.add(10)

# # Dictionary
# student["Rahul"] = 90