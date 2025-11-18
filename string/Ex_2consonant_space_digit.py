s1=input("Enter a string = ")
consonant=0
space=0
digit=0

for ch in s1:
    if ch.isdigit():
        digit+=1
    elif ch==" ":
        space+=1
    elif ch.isalpha():
        if ch.lower() not in "aeiou":
            consonant+=1
print("digit :",digit)
print("space : ",space)
print("consonant : ",consonant)