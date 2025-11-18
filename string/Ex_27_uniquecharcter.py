s1=input("Enter a string = ")

unique=""

for ch in s1:
    if s1.count(ch)==1:
        unique+=ch
print("unique charcater is = ",unique)