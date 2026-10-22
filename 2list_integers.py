list1=list(map(int, input("Enter first list:  ").split()))
list2=list(map(int, input("Enter second list:  ").split()))
if len(list1) ==len(list2):
    print("Both lists have same length")
else:
    print("lists have different lengths")
if sum(list1) ==sum(list2):
    print("Both lists have same sum")
else:
    print("Lists have different sums")
if set(list1).intersection(set(list2)):
    print("A value occurs in both lists")
else:
    print("No common value")
  
