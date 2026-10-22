numbers=list(map(int,input("Enter numbers seperated by comma:"   ).split(",")))
odd_numbers=[]

for n in numbers:
    if n % 2 !=0:
        odd_numbers.append(n)
print("List after removing even numbers:",odd_numbers)
        
