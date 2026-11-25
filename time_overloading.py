
class Time:

    def __init__(self, hour, minute, second):
        self.__hour = hour
        self.__minute = minute
        self.__second = second

    def __add__(self, other):

        total = (self.__hour * 3600 + self.__minute * 60 + self.__second) + (other.__hour * 3600 + other.__minute * 60 + other.__second)

        h = total // 3600
        total = total % 3600

        m = total // 60
        s = total % 60

        return Time(h, m, s)

    def display(self):
        print("Time:", self.__hour, ":", self.__minute, ":", self.__second)

h1 = int(input("Enter hour: "))
m1 = int(input("Enter minute: "))
s1 = int(input("Enter second: "))

t1 = Time(h1, m1, s1)
          
h2 = int(input("Enter hour: "))
m2 = int(input("Enter minute: "))
s2 = int(input("Enter second: "))

t2 = Time(h2, m2, s2)

t3 = t1 + t2

print("Sum of two times:")
t3.display()
     
