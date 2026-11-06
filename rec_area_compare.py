class Rectangle:

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)

l1=int(input("Enter the length of the rectangle 1:  "))
b1=int(input("Enter the breadth of the rectangle 1:  "))
l2=int(input("Enter the length of the rectangle 2:  "))
b2=int(input("Enter the breadth of the  rectangle 2:  "))
r1=Rectangle(l1,b1)
r2=Rectangle(l2,b2)
print("Area of reactangle 1:",r1.area())
print("Area of perimeter 1:",r1.perimeter())

print("Area of reactangle 2:",r2.area())
print("Area of perimeter 2:",r2.perimeter())

if r1.area() >r2.area():
     print("Rectangle 1 has greater area")
elif  r2.area() >r1.area():
     print("Rectangle 2 has greater area")
else:
    print("Both reactangles has equal area")
        
