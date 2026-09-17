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

print(Recursion(4))    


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


a = input("Enter you number: ")
print(f"Multiplication table of {a} is : ")

try:
    for i in range(1,11):
        print(f"{int(a)} X {i} = {int(a)*i}")
except Exception as e:
    print("sorry some error")



def func():
    try:
        l = [1,5,6,7]
        i = int(input("enter number: "))
        print(l[i])
        return 1
    except:
        print("sorry some error")
        return 0
    finally:
        print("whats up")


x = func()
print(x)












