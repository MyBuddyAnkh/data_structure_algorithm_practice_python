"""
==========================================================
PYTHON OOP - UNDERSTANDING "self"
(Java Developer Version)
==========================================================

Think of:

    self  ==  this (Java)

The difference is:

Java passes "this" automatically and hides it.
Python passes "self" automatically BUT YOU MUST WRITE IT.

----------------------------------------------------------
1. What is self?
----------------------------------------------------------
"""

class Dog:

    def bark(self):
        print("Woof!")


dog = Dog()

# This:
dog.bark()

# Python internally does this:
Dog.bark(dog)

# Notice how "dog" became the first parameter.
# That first parameter is called "self".

print("\n----------------------------------")


"""
----------------------------------------------------------
2. self is literally the object itself
----------------------------------------------------------
"""

class Cat:

    def show(self):
        print(self)


cat = Cat()
cat.show()

# Expected:
# <__main__.Cat object at 0x........>

# "self" is the object "cat"

print("\n----------------------------------")


"""
----------------------------------------------------------
3. Local variable vs Object variable
----------------------------------------------------------
"""

class Student:

    def wrong(self, name):
        # Local variable
        name = name

    def correct(self, name):
        # Object variable
        self.name = name


student = Student()

student.correct("Anmol")

print(student.name)

# Expected:
# Anmol

# "self.name" belongs to the object.
# "name" disappears after the function ends.

print("\n----------------------------------")


"""
----------------------------------------------------------
4. Accessing object variables
----------------------------------------------------------
"""

class Person:

    def __init__(self, name, age):

        self.name = name
        self.age = age

    def print_info(self):

        print(self.name)
        print(self.age)


person = Person("Anmol", 22)
person.print_info()

# Expected:
# Anmol
# 22

print("\n----------------------------------")


"""
----------------------------------------------------------
5. Every object has its own self
----------------------------------------------------------
"""

class Car:

    def __init__(self, brand):
        self.brand = brand

    def show(self):
        print(self.brand)


car1 = Car("BMW")
car2 = Car("Audi")

car1.show()
car2.show()

# Expected:
# BMW
# Audi

# Same function.
# Different object.

print("\n----------------------------------")


"""
----------------------------------------------------------
6. Calling another method
----------------------------------------------------------
"""

class Calculator:

    def square(self, x):
        return x * x

    def print_square(self, x):

        # Correct
        print(self.square(x))

        # Wrong
        # print(square(x))


calc = Calculator()
calc.print_square(5)

# Expected:
# 25

# Methods inside the same class are called using self.

print("\n----------------------------------")


"""
----------------------------------------------------------
7. Why your code failed
----------------------------------------------------------
"""

class Example:

    # WRONG
    # def add(a, b):
    #     return a + b

    # CORRECT
    def add(self, a, b):
        return a + b


obj = Example()

print(obj.add(5, 3))

# Expected:
# 8

# Why?

# obj.add(5,3)

# becomes

# Example.add(obj,5,3)

# Therefore every normal method must have self first.

print("\n----------------------------------")


"""
----------------------------------------------------------
8. Accessing object variables
----------------------------------------------------------
"""

class Human:

    def __init__(self):

        self.age = 22
        self.name = "Anmol"

    def print_age(self):

        print(self.age)

    def print_name(self):

        print(self.name)


human = Human()

human.print_age()
human.print_name()

print("\n----------------------------------")


"""
----------------------------------------------------------
9. Local variables do NOT need self
----------------------------------------------------------
"""

class Test:

    def function(self):

        count = 0
        total = 50
        temp = []

        print(count)
        print(total)
        print(temp)


Test().function()

# count
# total
# temp

# are LOCAL variables.

# Never write

# self.count

# unless you want the object to permanently remember it.

print("\n----------------------------------")


"""
----------------------------------------------------------
10. Object variables DO need self
----------------------------------------------------------
"""

class BankAccount:

    def __init__(self):

        self.balance = 0

    def deposit(self, amount):

        self.balance += amount

    def show(self):

        print(self.balance)


account = BankAccount()

account.deposit(100)
account.deposit(50)

account.show()

# Expected:
# 150

# Because balance belongs to the object.

print("\n----------------------------------")


"""
----------------------------------------------------------
11. Constructor (__init__)
----------------------------------------------------------
"""

class Laptop:

    def __init__(self, company):

        self.company = company


lap = Laptop("Apple")

print(lap.company)

# Java equivalent:

# Laptop(String company){
#     this.company = company;
# }

print("\n----------------------------------")


"""
----------------------------------------------------------
12. Static Method
----------------------------------------------------------
"""

class Math:

    @staticmethod
    def add(a, b):

        return a + b


print(Math.add(5, 7))

# Expected:
# 12

# No object needed.

# Because this function does NOT use self.

print("\n----------------------------------")


"""
----------------------------------------------------------
13. Can I rename self?
----------------------------------------------------------
"""

class Animal:

    # Works...
    def speak(me):

        print("Hello")


Animal().speak()

# But NEVER do this.

# Everyone writes:

# self

print("\n----------------------------------")


"""
----------------------------------------------------------
14. Memory Visualization
----------------------------------------------------------

dog = Dog("Max")

dog
 |
 |
 V

+----------------------+
| name = "Max"         |
| age = 5              |
| color = "Black"      |
+----------------------+

Whenever a method is called,

self points here.

"""

print("\n----------------------------------")


"""
----------------------------------------------------------
15. Java vs Python
----------------------------------------------------------

Java

this.name

Python

self.name

-------------------------

Java

this.run()

Python

self.run()

-------------------------

Java

new Dog()

Python

Dog()

-------------------------

Java

Dog(String name)

Python

def __init__(self, name)

-------------------------

Java

static int add()

Python

@staticmethod

-------------------------

Java hides "this"

Python shows "self"

"""

print("\n----------------------------------")


"""
----------------------------------------------------------
16. Rules to Remember
----------------------------------------------------------

Use self when:

self.name

self.age

self.balance

self.print()

self.run()

self.anything


Don't use self when:

count = 0

temp = []

total = 15

i = 5

These are LOCAL variables.

----------------------------------------------------------
FINAL RULE
----------------------------------------------------------

If it BELONGS to the object

        ---> use self

If it only exists INSIDE the function

        ---> DON'T use self

Think:

self == this (Java)

That's 95% of Python OOP.
"""