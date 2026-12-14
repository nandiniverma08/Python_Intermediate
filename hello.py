print("hey")

# print(2+3)

# name = "nandini" 
# print(name[2])

# word = "apple"
# print(word[-1])
# print(len(word))
# print(word.upper())
# print(word.lower())
# print(word.split(" "))
# print(len(word.center(50)))
# print(word.count("l"))
# print(word.endswith("!!"))
# print(word.find("isjnf"))


# name = 'Abhishek'
# for chara in name:
#     print(chara)
#     if(chara =="b"):
#         print("this is")


# for k in range(2, 7, 1):
#     print(k)

# i=0
# while(i<5):
#     print(i)
#     i = i+1

    

def greaterThan(a,b):
    if(a>b):
        print("a is greater")
    else:
        print("b is greater")   


greaterThan(4,5)   


country = "India"
nme = "nandini"

print(f"hey my name is {nme} and I am from {country}")



# doc String , Pep 8

# def square(n):
#     """Return sum"""
#     return a+b


#Recursion

def Recursion(n):
    if(n==0 or n==1):
        return 1
    else:
        return n*Recursion(n-1)

# print(Recursion(3))    


#dictionary

dict = { "a": "bro", "b": "hey"}
# print(dict["b"])

# print(dict)
# print(dict["a"])
# print(dict.keys())

# for info in dict.keys():
#     print(dict[info])



# print(dict.items())
# for key, value in dict.items():
#     print(f"The value to {key} is {value}")



# dict methods
ep1 = {122:45, 565:43, 900:67, 677:54}
ep2 = {322:34, 878:50}

# ep1.update(ep2)
# ep1.clear()
# ep1.pop(122)
# ep2.popitem()
# del ep1[677]
# print(ep1)
# print(ep2)


# #for ke sath else
# for i in range(6):
#     print(i)
#     # if (i==4):
#     #     break

# else:
#     print("sorry no i")



#exception


# a = input("Enter you number: ")
# print(f"Multiplication table of {a} is : ")

# try:
#     for i in range(1,11):
#         print(f"{int(a)} X {i} = {int(a)*i}")
# except Exception as e:
#     print("sorry some error")



#finally
# def func():
#     try:
#         l = [1,5,6,7]
#         i = int(input("enter number: "))
#         print(l[i])
#         return 1
#     except:
#         print("sorry some error")
#         return 0
#     finally:
#         print("whats up")


# x = func()
# print(x)



#enumerate

# marks = [12,56,7,4,98,65]


# for index, mark in enumerate(marks):
#     print(mark)
#     if(index == 4):
#         print("nice job")
    
    


import harry as hr

# s = hr.welcome()
# print(s)


#used for import
# if __name__ == "__main__":



# file handling in python

#reading


# f = open('myfile.text', 'r')

# text = f.read()
# print(text)


# #writing a file

# faa = open('myfile.text', 'w')
# faa.write('Hello')
# faa.close()


#readlines
# file = open('myfile.text', 'r')
# i = 0
# while True:
#     i = i+1
#     line = file.readline()
#     if not line:
#         break
#     m1 = line.split(",")[0]
#     m2 = line.split(",")[1]
#     m3 = line.split(",")[2]
    
#     print(f"Marks of student {i} in maths is {m1}")
#     print(f"Marks of student {i} in maths is {m2}")
#     print(f"Marks of student {i} in maths is {m3}")
        
    
    

#writelines

# bro = open('myfile2.txt', 'w')
# lines = ['line 1\n', 'line 2\n', 'line 3\n']
# bro.writelines(lines)
# bro.close()

#tuple
coordinates = (10, 20, 10)
# print(coordinates[0])  # Output: 10
# coordinates[0] = 99 
# # Raises TypeError: 'tuple' object does not support item assignment



#sets
tags = {"python", "coding", "python"}
print(tags)          # Output: {'python', 'coding'}

tags.add("data")     # Adds 'data'
tags.discard("java") # Safely removes 'java' if present without raising an error


# List, Dictionary & Set Comprehensions
squares = [x * x for x in range(6) if x % 2 == 0]
print(squares)
# [0, 4, 16]

words = ["apple","banana","grape"]
length = { w: len(w) for w in words}
print(length)


#arguments

def intro(name, role="Developer"):
    print(f"{name} is a {role}")
    
intro("alice")


#*args

# def summary(customer , *items, **details):
#     print(f"Customer: {customer}")
#     print(f"tuple:  {items}")
#     print(f"dict : {details}")
    
    
# summary("Sam", "Book", "Pen", Express=True, Gift=False)    


# lambda 

add = lambda x,y:x+y
print(add(3,4))

# map 

# numbers = [1,2,3,4]
# squared = list(map(lambda x: x**2, numbers))
# print(squared)


# filter 

# nums = [0,1,2,3,4,5,6]
# mod = list(filter(lambda x: x%2 == 0, nums))
# print(mod)

# sorting 

# letter = ["banana", "apple", "pie", "book", "zebra"]
# letter.sort()
# print(letter)

# sorted(letter, reverse=True)
# print(letter)

# shallow vs deep copy 

import copy

# original = [[1,2], [3,4]]

# shallow = copy.copy(original)
# shallow[0].append(99)

# print(original)
# print(shallow)

# deep = copy.deepcopy(original)
# deep[1].append(88)

# print(original)
# print(deep)

# class Dog:
#     species = "Cannis family"
    
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
        
        
#     def bark(self):
#         return f"{self.name} says woof !"    
        

# dog1 = Dog("pug", 10)
# dog2 = Dog("bud", 5)

# print(dog1.age)
# print(dog2.species)
# print(dog1.bark())


# Inheritance 

# class Animal:
    
#     def __init__(self,name):
#         self.name = name
        
     
#     def speak(self):
#         return f"{self.name} is sound"
    
     
# class Peacock(Animal):
#     def fetch(self):
#         return f"{self.name} is fetching ball"
    
    
# pea = Peacock("Buddy")
# print(pea.speak())    





# polymorphism 

# class Animal:
#     def __init__(self, name):
#         self.name = name

#     def speak(self):
#         return f"{self.name} makes a sound."

# class Dog(Animal):
#     def speak(self):  # Same method name, different behavior
#         return f"{self.name} barks."

# class Cat(Animal):
#     def speak(self):  # Same method name, different behavior
#         return f"{self.name} meows."

# # One loop handles different object types identically
# animals = [Dog("Buddy"), Cat("Whiskers")]

# for animal in animals:
#     print(animal.speak())


# Encapsulation 

# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner          # Public
#         self.__balance = balance    # Private attribute

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount

#     def get_balance(self):          # Controlled read access
#         return self.__balance

# acc = BankAccount("Alex", 1000)
# acc.deposit(500)
# print(acc.get_balance())  # Output: 1500

# print(acc.__balance)    # Raises AttributeError (blocked!)


# Abstraction

from abc import ABC, abstractmethod

# Abstract Class (Blueprint)
# class Payment(ABC):
#     @abstractmethod
#     def pay(self, amount):
#         pass  # Child classes MUST implement this method

# # Concrete Class hiding the complex payment gateway logic
# class CreditCardPayment(Payment):
#     def pay(self, amount):
#         print(f"Processing ${amount} via Credit Card encryption...")

# class UPIPayment(Payment):
#     def pay(self, amount):
#         print(f"Processing ${amount} via UPI PIN verification...")

# # User only interacts with the simple .pay() interface
# payment = UPIPayment()
# payment.pay(250)  # Output: Processing $250 via UPI PIN verification...




# Iterator and iterables 

# rows = ["name, age", "Alice, 25", "bob, 24"]
# it = iter(rows)
# next(it)

# for word in it:
#     print(word)
    
    

# Generator 

# def generator():
#     yield "First"
#     yield "second"
#     yield "third"
    
# my_gen = generator()
# print(next(my_gen)) 
# print(next(my_gen))


# decorator 

def my_decorator(func):
    def wrapper():
        print("before")
        func()
        print("after")
    return wrapper
    
        
        
@my_decorator
def say_Hello():
    print("hello")
    
say_Hello()


# Context managers (with)

# without with 
file = open("text.txt", "w")
file.write("hello python")
file.close()
print("file closed manually")

# with with 
# with open("text.txt", "w") as file:
#     file.write("hello with context manager")
    
# print("file close with with")


with open("text.txt", "r") as file:
    content = file.read()
    print("read contents" , content)
    
    
    
# Closure     

def outer():
    message = "brooooooo"
    def inner():
        print(message)
    
    return inner
        

my_f = outer()

my_f()
        
        
        
def add(a,b):
    sum = a+b
    def ans():
        print(sum)
    
    return ans

ansfinal = add(6,5)

ansfinal() 


# Regex 
import re

text = "my age is 25, bro agr is 43"
result = re.search(r"\d" , text)
res = re.search(r"\d+" , text)
age = re.findall(r"\d+" , text)
print(result.group()) # single digit
print(res.group()) # multiple digit
print(age)

txt = "hello 56 python 32"

pattern = re.sub(r"\d+" , "*", txt)
print(pattern)

sentence = "apple,banana,grape"
sen = re.split(r"[,;]", sentence)
print(sen)


email = "nandini818@gmail.com"

pat = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
if re.match(pat, email):
    print("valid email")
else:
    print("invalid")
    
    
# Multithreading 
import threading 
import time

# without arguement 

# def task():
#     print("Task 1 started")
#     time.sleep(2)
#     print("Task 2 now")

# t1 = threading.Thread(target=task)
# t1.start()

# with arguement 

# def task2(name):
#     print(f"{name} started")
#     time.sleep(2)
#     print(f"{name} completed")

# thr = threading.Thread(target=task2, args=("Task1",))
# thr2 = threading.Thread(target=task2, args=("Task2",))

# thr.start()
# thr2.start()

# thr.join()
# thr2.join()
# print("all completed !!!!")



# Multiprocessing 

import multiprocessing
import time

# def process(name):
#     print(f"{name} started !!!!!!!")
#     time.sleep(2)
#     print(f"{name} completed !!!!!!")
    
# if __name__ == "__main__":
#     pro1 = multiprocessing.Process(target=process, args=("Task 1",))
#     pro2 = multiprocessing.Process(target=process, args=("Task 2",))
    
#     pro1.start()
#     pro2.start()
    
#     pro1.join()
#     pro2.join()

#     print("All tasks completed")


# Async Await 
import asyncio

# async def call():
#     print("task started")
#     await asyncio.sleep(2)
#     print("task completed")

# asyncio.run(call())


# for multiple task 

# async def calling(name):
#     print(f"{name} started")
#     await asyncio.sleep(4)
#     print(f"{name} done !!!!")
    
# async def main():
#     await asyncio.gather(
#         calling("task1"),
#         calling("task2")
#     )

# asyncio.run(main())    

# Json & API 

import json

user = {
    "name": "nandini",
    "course": "pyhton",
    "age" : 25,
    "subject": ["java","python","sql"]
}

# conversion from python dict to json object
json_data = json.dumps(user)
print(json_data)
print(type(json_data))


# conversion back from json object to python dict 
backtoDict = json.loads(json_data)
print(backtoDict)
print(type(backtoDict))


student = {
    "name": "Nandini",
    "course": "Python",
    "marks": 92,
    "skills": ["Java", "Python", "SQL"]
}

# Convert dictionary into JSON string
json_string = json.dumps(student, indent=4)

print(json_string)

# Convert JSON string back into dictionary
data = json.loads(json_string)

print(data["name"])
print(data["skills"])


# to write json content in file 

emp = {
    "name": "Nandini",
    "age": 25,
    "skills": ["Java", "Python", "SQL"]
}

with open("student.json", "w") as file:
    json.dump(emp, file, indent=4)
    
    

# reading json from file 

with open("student.json", "r") as file:
    emp = json.load(file)
    
print(emp)

    
    



    
    
    

    


    





    
    














