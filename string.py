Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

=========== RESTART: C:/Users/MCETMCA/Desktop/arjun/python/welcome.py ==========
Welcome to Python Programming
str="welcome to python programming"
print(str[0])
w
print(str[5])
m
print(str[11:17])
python
print(str[11:])
python programming
print(str*3)
welcome to python programmingwelcome to python programmingwelcome to python programming
print(str*2 )
welcome to python programmingwelcome to python programming
print(str +"thank you")
welcome to python programmingthank you
list=['abcd',14,7,2.43,'TOM',74,a]
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    list=['abcd',14,7,2.43,'TOM',74,a]
NameError: name 'a' is not defined
list=['abcd',14,7,2.43,'TOM',74,a]
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    list=['abcd',14,7,2.43,'TOM',74,a]
NameError: name 'a' is not defined

print list[1:3]
SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?
SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?
SyntaxError: invalid syntax

================== RESTART: C:/Users/MCETMCA/Desktop/arjun/python/circle_area.py ==================
enter the radius of a circle5
Traceback (most recent call last):
  File "C:/Users/MCETMCA/Desktop/arjun/python/circle_area.py", line 4, in <module>
    print(area)
NameError: name 'area' is not defined

================== RESTART: C:/Users/MCETMCA/Desktop/arjun/python/circle_area.py ==================
enter the radius of a circle5
78.53981633974483
list['abcd',14,7,2.43,'TOM',73,9]
list['abcd', 14, 7, 2.43, 'TOM', 73, 9]
print(list[0])
list[0]
list= ['abcd', 14, 7, 2.43, 'TOM', 73, 9]
print(list[0])
abcd
print(list[1:3])
[14, 7]
print(list * 2)
['abcd', 14, 7, 2.43, 'TOM', 73, 9, 'abcd', 14, 7, 2.43, 'TOM', 73, 9]
print(list + balls)
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    print(list + balls)
NameError: name 'balls' is not defined
print(list + 'balls')
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    print(list + 'balls')
TypeError: can only concatenate list (not "str") to list
print(list + ['balls'])
['abcd', 14, 7, 2.43, 'TOM', 73, 9, 'balls']
print.append(obj)
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    print.append(obj)
AttributeError: 'builtin_function_or_method' object has no attribute 'append'
print(string.lower())
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    print(string.lower())
NameError: name 'string' is not defined. Did you forget to import 'string'?
string='HELLO'
print(string.lower())
hello
print(string.reverse())
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    print(string.reverse())
AttributeError: 'str' object has no attribute 'reverse'
list= ['abcd', 14, 7, 2.43, 'TOM', 73, 9]
list.append(100)

print(list)
['abcd', 14, 7, 2.43, 'TOM', 73, 9, 100]
list=[10,10,30,10,40,10,50]
print(list.count(10))
4
list[10,20,30,100,340]
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    list[10,20,30,100,340]
TypeError: list indices must be integers or slices, not tuple
list=[10,20,30,100,340]
print(list.remove(100))
None
(list.remove(100))
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    (list.remove(100))
ValueError: list.remove(x): x not in list
print(list)
[10, 20, 30, 340]
(list.remove(340))
print(list)
[10, 20, 30]
list=['N','U','J','R','A']
list.reverse()
print(list)
['A', 'R', 'J', 'U', 'N']
list=[10,30,40,50]
list.insert(1,20)
print(list)
[10, 20, 30, 40, 50]
list=[10,20,30]
list.insert(1, [60,70])
print(list)
[10, [60, 70], 20, 30]
list=[90,80,70,50,20,10]
list.sort()
print(list)
[10, 20, 50, 70, 80, 90]
string= 'hello world'
print(string.upper)
<built-in method upper of str object at 0x0000029B23263EF0>
print(string.upper())
HELLO WORLD
string = "HELLO WORLD"
>>> print(string.lower())
hello world
>>> sring = 'hello world'
>>> print(string.capitalize())
Hello world
>>> string ='Anna ate a banana'
>>> print(string.count(a))
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    print(string.count(a))
NameError: name 'a' is not defined
>>> print(string.count('a'))
6
>>> string= 'hello im under the water please save me, this world will be taken over by AI by 2030'
>>> print(string.find('world'))
46
>>> string= 'i like 7/11'
>>> print(string.replace('7','9'))
i like 9/11
>>> string ='java simple ahn powerful powerfulum ahn'
>>> print(string.split())
['java', 'simple', 'ahn', 'powerful', 'powerfulum', 'ahn']
>>> string = ['we','are','charlie','kirk']
>>> print(' '.join(string))
we are charlie kirk
