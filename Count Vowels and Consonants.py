s = input (" Enter the string  ")

vowel =0 
consonant = 0

for ch in s.lower():
    if ch.isalpha():
        if ch in "aeiou":
            vowel+=1
        else:
            consonant+=1
                        
print("vowels: ", vowel)
print("consonant: ",consonant)