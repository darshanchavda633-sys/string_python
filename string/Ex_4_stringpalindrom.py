s1=input("Enter a string = ")

s1=s1.lower()

revstring=s1[::-1]

if revstring==s1:
    print("String is palindrom")
else:
    print("string is not palindrom")