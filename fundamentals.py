# pyhton is high-level interpreted, object-oriented language known for its readability and simplicity.
print('hello world')

# indendation: indicate block of code

if 5>2:
    print('five is greter than 2')

#Dynamic typing: no need to declare variable type explocity.

x= 10
y = 'hi'
print(type(x))
print(type(y))

# Variable : A variable stores data in memory with a name.
# keywords: are reserved words in python cannot use tham as variable name

name = "kavya"
print(name)

import keyword
print(keyword.kwlist)

#datatypes: int, float,str, bool,list,tuple,set,dict.

print(type(name))

# memory location
a = 12
b = 12
print(id(a))
print(id(b))
print(a is b)

#input fn:
name = input('enter your name : ')
print(name)

#output:
print('hello',name)

#f-string formatting
print(f"hi {name}")

# operators: used to perfoem operations on variable and values.
'''Arithmetic operators : +,-,*,/,%,**,//
Assignment operators: =,+=,-=,*=,/=
Comparison operators: == != > < >= <=
Logical operators: and, or, not
Identity operators: is, is not
Membership operators: in, not in
Bitwise operators & | ^ ~ << >>'''

#Type Casting :

x = int(1)   # x will be 1
y = int(2.8) # y will be 2
z = int("3") # z will be 3
print(x,y,z)

a = float(1)     # a will be 1.0
b = float(2.8)   # b will be 2.8
c = float("3")   # c will be 3.0
d = float("4.2") # d will be 4.2
print(a,b,c,d)

k = str("s1") # k will be 's1'
l = str(2)    # l will be '2'
m = str(3.0)  # m will be '3.0'
print(k,l,m)

print(x+b) # int + float = float
#print(x+k) # int + string = error

x1 = '100'
x2 = 200
y1 = int(x1)+x2
print(y1)

name = input("Enter your name: ")
age = int(input("Enter your age: "))
print('hello',name)
print(f"hi {name}")
print(f"Hello {name}, you are {age} years old.")
