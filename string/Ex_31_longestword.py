s1 = input("Enter a string : ")
words = s1.split()

longest = max(words, key=len)

print("Longest word =", longest)
