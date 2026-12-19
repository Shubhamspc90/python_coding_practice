student = {
    "name": "Shubham",
    "age": 24,
    "course": "MCA",
    "marks": 85
}

print(student)

# Access value
print(student["name"])

# Add new key-value
student["city"] = "Delhi"

# Update value
student["age"] = 25

# Remove key-value
student.pop("marks")

# Print all keys
print(student.keys())

# Print all values
print(student.values())

# Print all key-value pairs
print(student.items())

print(student)