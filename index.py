# num1 = float(input("Enter first number: "))
# operator = input("Enter operator (+, -, *, /, **,) ")
# num2 = float(input("Enter second number: "))
# if operator == "+":
#     result = num1 + num2
# elif operator == "-":
#     result = num1 - num2
# elif operator == "*":
#     result = num1 * num2
# elif operator == "/":
#     if num2 == 0:
#         result = "Cannot divide by zero"
#     else:
#         result = num1 / num2
# elif operator == "**":
#     result = num1 ** num2
# else:
#     result = "Invalid operator"
# print("Result:", result)

# def show(*args):

#     print(type(args)) 
#     print(sum(args))

# show(100,200,300)

# age = 18
# if age >= 18:
#     print("You are eligible to vote")
# else:
#     print("You are not eligible to vote")

# age = int(input("enter ur age"))
# if age >= 18:
#     print("You are eligible to vote")
# else:
#     print("You are not eligible to vote")

# age = int(input("enter ur age"))
# if age >= 18:
#     print("You are eligible to vote")
# elif age<18:
#     print('baccha')
# else:
#     print("You are not eligible to vote")

# print(type(__name__))
# print(__name__)
# print(type(__name__=="__main__"))
# print(__name__=="__main__")
# def sum(a,b):
#     print(a+b)
# sum(7,8)
# if __name__ == "__main__":

#     print("program execute")

# def main():
#     print("hello from app")
# if __name__=="__main__":
#     main()

# def sum(a,b):
#     print(a+b)
# sum(7,9)

# def main():
#     print("hello from app")
#     if __name__=="__main__":
#         main()

# def sum(a,b):
#     print(a+b)
# sum(8,3)

# l = int(input("enter a length"))
# b = int(input("enter the breath"))
# area = l * b
# print("Area of rectangle =", area)

# class student :
#     collegename="galgotia"
#     name="keshav"#class attribute
#     def __init__(self,name,age):
#         self.name=name#abj attribute > class attribute
#         self.age=age
#         print("adding new data in databse")
#     def welcome(self):
#         print("self student,",self.name)
# s1=student("karan",67)
# s2=student("ayaz",19)
# print(s1.name , s1.age)
# print(s1.collegename)
# s2.welcome()

# side = int(input("Enter the side of the cube: "))
# area_cube = 6 * side**2 
# print("Surface area of cube =", area_cube)

# result=None
# print(result)
# print(type(result))
# data={
#     "ayaz",19,"keshav,[1,2,3,99]"
# }
# print(data)
# print(type(data))

# value=None
# if value:
#     print("VALUE EXIST")
# else:
#     print("VALUE IS MISSING")

# student="rahul"
# marks=None
# if marks is None:
#     print("result is pending")
# else:
#     print('marks',marks)

# def gree(name=None):
#     if name is None:
#         print("hello guest")
#     else:
#         print("hello,",name)
# gree()
# gree("ayaz")

# age=19
# if age>=18 or age<20:
#     print("you are young")

# a=10
# b=20
# print(a>5 and b>15)
# print(a>18 and b>17)

# age = int(input("enter your age:"))
# if age>17 and age<20:
#     print("you are eligible for nda exam")

# marks = int(input("enter your marks:"))
# if marks>=90 or marks<100:
#     print("grade A")
# elif marks>75 and marks<90:
#     print("grade b")

# print("hello",1,2,3,True,sep='/')
# print("hello",1,2,3,True)
# print(84868395756866363576)
# print(1e309)
# print(True)
# print(type(9))
# a="ayaz"
# a,b,c=19,99,44
# print(a,b,c)
# a=b=c=99
# print(a,b,c)

# for i in range(1,5):
#   for j in range(1,5):
#     print(i,j)

# student = "rahul:20:bca"
# student.partition(":")
# name,details,seperator=student.partition(":")
# print(name)
# print(age)
# print(details)

# for i in range(10,2,-3):
#     print(i)

# for i in range(1,11):
#     print(i*2)

# a=1
# while a<=10:
#     print(a*2)
#     a =a+1

# for i in range(1,19):
#     if i%2!=0:
        # print(i)

i = 10
count = 0

# while i < 20:
#     if i % 2 != 0:
#         # print(i)
#         count += 1
#     i += 1

# print(count)

# Find the length of a given string without using the len() function

# s = input('enter the string')

# counter = 0

# for i in s:
#   counter += 1

# print('length of string is',counter)


# Extract username from a given email. 
# Eg if the email is nitish24singh@gmail.com 
# then the username should be nitish24singh

# s = input('enter the email')

# pos = s.index('@')
# print(s[0:pos])

# Count the frequency of a particular character in a provided string. 
# Eg 'hello how are you' is the string, the frequency of h in this string is 2.

s = input('enter the email')
# term = input('what would like to search for')

# counter = 0
# for i in s:
#   if i == term:
#     counter += 1

# print('frequency',counter)


# Write a program which can remove a particular character from a string.
# s = input('enter the string')
# term = input('what would like to remove')

# result = ''

# for i in s:
#   if i != term:
#     result = result + i

# print(result)

# Write a program that can check whether a given string is palindrome or not.
# abba
# malayalam

# s = input('enter the string')
# flag = True
# for i in range(0,len(s)//2):
#   if s[i] != s[len(s) - i -1]:
#     flag = False
#     print('Not a Palindrome')
#     break

# if flag:
#   print('Palindrome')


# s = input('enter the string')
# L = []
# temp = ''
# for i in s:

#   if i != ' ':
#     temp = temp + i
#   else:
#     L.append(temp)
#     temp = ''

# L.append(temp)
# print(L)

# editing with indexing
# L[-1] = 500

# editing with slicing
# L[1:4] = [200,300,400]

# print(L)
# for i in range(6,0,-1):
#     for j in range(i):
#         print('*',end="")   
#     print()

# for i in range(5,0,-1):
#     print(" "*(5-i),end=" ")
#     print("* "*i)

#----------ovject---------
# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks = marks
#     def compare(self,other):
#         if self.marks>other.marks:
#             print(f'{self.name} got higher than {other.name}')
#         else:
#             print(f'{other.name}did better than {self.name}')
# s1=student('karan',8)
# s2=student('Aditya',7)
# s1.compare(s2)

# class employee:
#     org ='quadai'
#     adress = 'patna'
#     def register(self,name,mail,dept,salary):
#         self.n=name
#         self.mail=mail
#         self.dept=dept
#         self.salary=salary
#         print(f'{self.n} registered succesfully')
# e1=employee()
# e1.register('nashit','ar@gmail.com','it',23213)
# e1.org


# ---------------garbage collection-----------
# data =[10,23,45,67]
# data = None # data trace --output none so thee is no need of your original data and value
# print(data)

# a =[]
# b =[1]
# a.append(b)
# b.append(a)
# print(a)
# print(b)# circular refrence ki baat ho rhi hai ... ka mtlbv 
# del a
# del b
# print(a)
# print(b)

# l =[1,2,3,4]
# l.append(9)
# print(l)

# L = [1,2,3]
# print(L.append(4))
# print(L)

# import sys
# print(sys.argv)
# print(sys.orig_argv)
# print(sys.version_info)
# print(sys.version_info.major)
# print(sys.version_info.minor)
# print(sys.version_info.micro)
# print(sys.executable)
# print(sys.platform)
# print(sys.prefix)
# print(sys.modules .keys())

# -------------------------garbage collection -------------------------
# import sys
# a=[1,2,3,4,5]
# print(sys.getrefcount(a))
# y =a
# print(sys.getrefcount(y))
# z=y
# print(sys.getrefcount(z))



# --------------------------------------------------
def is_even(num):
  """
  This function returns if a given number is odd or even
  input - any valid integer
  output - odd/even
  created on - 16th Nov 2022
  """
  if type(num) == int:
    if num % 2 == 0:
      return 'even'
    else:
      return 'odd'
  else:
    return 'pagal hai kya?'

# function
# function_name(input)
for i in range(1,11):
  x = is_even(i)
  print(x)


# -----------------------------------------------------
# *args
# allows us to pass a variable number of non-keyword arguments to a function.

def multiply(*kwargs):
  product = 1

  for i in kwargs:
    product = product * i

  print(kwargs)
  return product

# ------------------------------------------------------
# **kwargs
# **kwargs allows us to pass any number of keyword arguments.
# Keyword arguments mean that they contain a key-value pair, like a Python dictionary.

def display(**salman):

  for (key,value) in salman.items():
    print(key,'->',value)

# --------------------------------------------------------
# check if a string has 'a'
a = lambda s:'a' in s
a('hello')


# ===================================================
# Example

# def square(x):
#   return x**2

# def cube(x):
#   return x**3

# HOF
def transform(f,L):
  output = []
  for i in L:
    output.append(f(i))

  print(output)

L = [1,2,3,4,5]

transform(lambda x:x**3,L)
# ---------------------------------------------


# odd/even labelling of list items
L = [1,2,3,4,5]
list(map(lambda x:'even' if x%2 == 0 else 'odd',L))

# ----------------------------------------------
# fetch names from a list of dict

users = [
    {
        'name':'Rahul',
        'age':45,
        'gender':'male'
    },
    {
        'name':'Nitish',
        'age':33,
        'gender':'male'
    },
    {
        'name':'Ankita',
        'age':50,
        'gender':'female'
    }
]

list(map(lambda users:users['gender'],users))

# list(map(lambda users:users['gender'],users))

# ------------------------------------------------
# number = {20,30,55}
# h = set([1,2,3,4])
# print(number)
# print(h)
# s = {}
# print(type(s))
# number.add(50)
# number.add(99)
# print(number)
set1 = {12,23,45,11}
set2 ={33,11,2222}
# print(set1|set2)
# print(set1.remove(12))
# print(set1)
# set1.discard(9999)
# print(set1)
# set1.pop()
# print(set1)
# print(set1&set2)


# class Fraction:

#   # parameterized constructor
#   def __init__(self,x,y):
#     self.num = x
#     self.den = y

#   def __str__(self):
#     return '{}/{}'.format(self.num,self.den)

#   def __add__(self,other):
#     new_num = self.num*other.den + other.num*self.den
#     new_den = self.den*other.den

#     return '{}/{}'.format(new_num,new_den)

#   def __sub__(self,other):
#     new_num = self.num*other.den - other.num*self.den
#     new_den = self.den*other.den

#     return '{}/{}'.format(new_num,new_den)

#   def __mul__(self,other):
#     new_num = self.num*other.num
#     new_den = self.den*other.den

#     return '{}/{}'.format(new_num,new_den)

#   def __truediv__(self,other):
#     new_num = self.num*other.den
#     new_den = self.den*other.num.  

#     return '{}/{}'.format(new_num,new_den)

#   def convert_to_decimal(self):
#     return self.num/self.den


# class Atm:

#     # Constructor
#     def __init__(self):
#         print(id(self))
#         self.pin = ''
#         self.balance = 0

#     def menu(self):
#         user_input = input("""
#         Hi, how can I help you?
#         1. Press 1 to create pin
#         2. Press 2 to change pin
#         3. Press 3 to check balance
#         4. Press 4 to withdraw
#         5. Anything else to exit
#         """)

#         if user_input == '1':
#             self.create_pin()
#         elif user_input == '2':
#             self.change_pin()
#         elif user_input == '3':
#             self.check_balance()
#         elif user_input == '4':
#             self.withdraw()
#         else:
#             print("Thank you for using ATM!")

#     def create_pin(self):
#         user_pin = input('Enter your pin: ')
#         self.pin = user_pin

#         user_balance = int(input('Enter balance: '))
#         self.balance = user_balance

#         print('Pin created successfully')
#         self.menu()

#     def change_pin(self):
#         old_pin = input('Enter old pin: ')

#         if old_pin == self.pin:
#             new_pin = input('Enter new pin: ')
#             self.pin = new_pin
#             print('Pin change successful')
#         else:
#             print('Incorrect old pin')

#         self.menu()

#     def check_balance(self):
#         user_pin = input('Enter your pin: ')

#         if user_pin == self.pin:
#             print('Your balance is:', self.balance)
#         else:
#             print('Incorrect pin')

#         self.menu()

#     def withdraw(self):
#         user_pin = input('Enter your pin: ')

#         if user_pin == self.pin:
#             amount = int(input('Enter the amount: '))

#             if amount > 0 and amount <= self.balance:
#                 self.balance = self.balance - amount
#                 print('Withdrawal successful. Balance is:', self.balance)
#             else:
#                 print('Insufficient balance or invalid amount')
#         else:
#             print('Incorrect pin')

#         self.menu()


# Creating object
# sbi = Atm()
# sbi.menu()
class Atm:

    # Constructor
    def __init__(self):
        print(id(self))
        self.pin = ''
        self.balance = 0

    def menu(self):
        user_input = input("""
        Hi, how can I help you?
        1. Press 1 to create pin
        2. Press 2 to change pin
        3. Press 3 to check balance
        4. Press 4 to withdraw
        5. Anything else to exit
        """)

        if user_input == '1':
            self.create_pin()
        elif user_input == '2':
            self.change_pin()
        elif user_input == '3':
            self.check_balance()
        elif user_input == '4':
            self.withdraw()
        else:
            print("Thank you for using ATM!")

    def create_pin(self):
        user_pin = input('Enter your pin: ')
        self.pin = user_pin

        user_balance = int(input('Enter balance: '))
        self.balance = user_balance

        print('Pin created successfully')
        self.menu()

    def change_pin(self):
        old_pin = input('Enter old pin: ')

        if old_pin == self.pin:
            new_pin = input('Enter new pin: ')
            self.pin = new_pin
            print('Pin change successful')
        else:
            print('Incorrect old pin')

        self.menu()

    def check_balance(self):
        user_pin = input('Enter your pin: ')

        if user_pin == self.pin:
            print('Your balance is:', self.balance)
        else:
            print('Incorrect pin')

        self.menu()

    def withdraw(self):
        user_pin = input('Enter your pin: ')

        if user_pin == self.pin:
            amount = int(input('Enter the amount: '))

            if amount > 0 and amount <= self.balance:
                self.balance = self.balance - amount
                print('Withdrawal successful. Balance is:', self.balance)
            else:
                print('Insufficient balance or invalid amount')
        else:
            print('Incorrect pin')

        self.menu()


# Creating object
sbi = Atm()
sbi.menu()


# object ki mutability
class Person:

  def __init__(self,name,gender):
    self.name = name
    self.gender = gender

# outside the class -> function
def greet(person):
  person.name = 'ankit'
  return person

p = Person('nitish','male')
print(id(p))
p1 = greet(p)
print(id(p1))

# encapsulation
# instance var -> python tutor
class Person:

  def __init__(self,name_input,country_input):
    self.name = name_input
    self.country = country_input

p1 = Person('nitish','india')
p2 = Person('steve','australia')
print(p1)
