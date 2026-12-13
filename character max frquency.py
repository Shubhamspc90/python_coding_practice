s = "shubham"

max_count = 0
max_char=""

for i in s:
    if s.count(i)>max_count:
        max_count=s.count(i)
        max_char= i
        
print(max_char,max_count)