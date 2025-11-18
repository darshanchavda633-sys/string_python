s1=input("Enter a string = ")

vowel="aeiouAEIOU"
new=""
for ch in s1:
    if ch not in vowel:
        new+=ch
print(new)
