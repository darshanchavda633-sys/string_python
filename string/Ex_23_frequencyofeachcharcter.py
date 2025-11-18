s1=input("Enter a string=")
freq=""

for ch in s1:
    if ch not in freq:
        print(ch,"=",s1.count(ch))
        freq+=ch
