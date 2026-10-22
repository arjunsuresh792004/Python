list1=input("Enter colors in list1:  ").split(",")
list2=input("Enter colors in list2:  ").split(",")
for color in list1:
    if color not in list2:
         print(color)
