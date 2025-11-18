s1=input("Enter a string : ")

upper=0
lower=0

for ch in s1:
    if ch.isupper():
        upper+=1
    else:
        lower+=1
print("uppercase letter = ",upper)
print("lowecase letter =",lower)