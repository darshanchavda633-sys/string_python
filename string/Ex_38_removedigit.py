s1=input("Enter a string = ")
result=""

for ch in s1:
    if not ch.isdigit():
        result+=ch
print(result)
