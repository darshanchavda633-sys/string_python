s1=input("Enter a string = ")
vowel="aeiouAEIOU"

for ch in vowel:
    s1=s1.replace(ch, "*")
    
print(s1)
