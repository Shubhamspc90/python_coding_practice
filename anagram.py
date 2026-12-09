s1=input("enter a 1st string  ")
s2=input("enter a 2nd string  ")
 
if len(s1)!=len(s2):
    print("not anagram")
else:
    str1=sorted(s1)
    str2=sorted(s2)
    
    if str1==str2:
        print("Anagram ")
    else:
        print("Not Anagram")