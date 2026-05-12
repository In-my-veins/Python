print("Hello,Python")
print("My first Python program")
print("I am learning Python using VS Code")
print("My name is Asifiwe Mucyo Pacifique")
print("I am 16 years old")
print("My country is Rwanda")

#Variables in python

name = "Asifiwe"
age = 16
print(name)
print(age)

#Data types in python

#Strings

country = "Rwanda"
sentence = "I am learning Python"
age_text = "16"
print(name)
print("My name is " + name)
print(sentence)

#Multiple strings
print(f"My name is {name} from {country} and I am {age} years old")

#In multiple lines
print("Hello\nPython\nVS Code")
multiline ="""Hello
Python
VS Code"""
print(multiline)

#Numbers(integers)

age = 16
students = 45
temperature = -3
change = 0
print(age)
print(students)
print(age)

#Type checking
 
print(type(age))      #<class 'int'>
print(type(sentence))   #<class 'str'>

#Floats

height = 1.875
weight = 60.5
temp = -3.5
number = 5.0

print(weight)
print(height)   
print(temp)
print(number)

print(type(weight))
print(type(height))       # <class 'float'>
print(type(temp))
print(type(number))


#User input

name = input("Enter your name: ")
print("Hello " + name)

age = input("Enter your age: ")
print(type(age))

#inputing specific data types

age = int(input("Enter your age: "))
print(age ,type(age))

height = float(input("Enter your height: "))
print(height, type(height))

print(f"My name is {name} and {age} years old")