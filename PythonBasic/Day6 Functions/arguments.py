# 1. Positional Argument/ Parameter
# 2. Keyword Argument/ Parameter

#Note : Positional argument must appear before any keywoed argument (positional argument follows keyword argument)

#Example 1 
# def func(i,j):
#     print(i,j)
    
# func(10,20) #Positional Argument
# func(i=30, j =40) #Keyword Argument

# #Example 2

# def func(i, j =10):
#     print(i,j)
    
# func(100,200)  #100, 200
# func(100) # 100, 10

# #Example 3

# def greet(name, greetmsg):
#     print(greetmsg+" "+name)
    
# greet(name = 'John', greetmsg="Hello")
# greet(greetmsg="Hello", name = 'Shailandra')

#Example 4

# def my_func(a,b,c):
#     print(a,b,c)
    
# my_func(10,20,30)
# my_func(a=100,c=300,b=200)
# my_func(c=40,b=50,a=60)
# my_func(90,1,c=31)
# my_func(a=90,1,31) #positional argument follows keyword argument

#Example 5

# def my_func(a,b,c):
#     print(a,b,c)

# my_func(90,1,b=31) #this is having logical Error

def largest(a,b):
    if a>b:
        return a,b
    else:
        return b,a
    
print(largest(10,20))

print(largest(100,20))