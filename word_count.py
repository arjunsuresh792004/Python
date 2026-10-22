text=input("Enter a line of text :")
words= text.split()
for i in words :
    print(i,":",words.count(i))
