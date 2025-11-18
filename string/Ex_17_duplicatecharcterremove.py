s1=input("Enter a string= ")
duplicate=""
for ch in s1:
    if ch not in duplicate:
        duplicate+=ch
print(duplicate)