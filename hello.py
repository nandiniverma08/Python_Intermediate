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

def summary(customer , *items, **details):
    print(f"Customer: {customer}")
    print(f"tuple:  {items}")
    print(f"dict : {details}")
    
    
summary("Sam", "Book", "Pen", Express=True, Gift=False)    




    
    














