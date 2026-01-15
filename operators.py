#operators
#arithmetic operators
a=3
b=4
print(a+b) #add
print(a-b) #subtract
print(a*b) #multiply
print(a/b) #divide
print(a%b) #module
print(a**b) #power

#relational operator
x=10
y=40
print(x==y) #false 
print(x!=y) #true
print(x>=y) #false
print(x<=y) #true
print(x>y) #false
print(x<y) #true

#assignment number
number = 69
number = number + 69
num = number * 67
print(num)

#logical operator
#not
s= 67
t=76
print(not (s>=t)) #true
print(not (s<t)) #false
print(not False) #true
print(not True) #false

#and operator
a = True
b = True
print("and operator:", a and b) # true

#or operator
a = False
b = False
print("and operator:", a or b) # false

#conversion
#Type conversion
a=2
b=8.9
print(a+b) #int change into flaot automaticallly but not contain string

a=int("2") # string only take by this
b=8.9
print(type(a))
print(a+b) 

#input in python
name = input("enter your name:")
print("welcome to python world:", name)
age= input("what is your age:")
print("my age is:", age)
favorite=input("what's your favorite food?")
print("my favorite food is:", favorite)

name = input("enter name: ")
age = int(input("enter age: "))
marks = float(input("enter marks: "))

print("welcome", name)
print("age =", age)
print("marks =", marks)

#write a program to input 2 number and print their sum
first = int(input("enter first number:"))
second= int(input("enter second number:"))
print("sum=", first+second)

#write a program input side of a square and print its area
side=float(input("enter your side:"))
print("area=", side*side)

#write a program input 2 flaoting point number and print their average
a = float(input("enter your first number:"))
b = float(input("enter your second number:"))
print("average=", ((a+b)/2))

#WAP to input 2 int number a and b print true if  a is greater than or equal to b. if not print fasle
x= float(input("enter your first number:"))
y = float(input("enter your second number:"))
print(x>=y)