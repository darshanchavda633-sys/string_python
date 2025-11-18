s1=input("Enter a string = ")

alphabet=0
digit=0
special=0

for ch in s1:
    if ch.isalpha():
        alphabet+=1
    elif ch.isdigit():
        digit+=1
    else:
        special+=1
print("alphabet is =",alphabet)
print("digit is =",digit)
print("special is =",special)