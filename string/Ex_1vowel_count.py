s1=input("Enter a string :-")
vowel="aeiouAEIOU"
count=0
for ch in s1:
    if ch in vowel:
        count+=1
print("String vowel is : ",count)