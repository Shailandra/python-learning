# in pythons functions are different and Methos are different

#function : means set of statement which will perform a task
#1) function declaration
#2) calling the function/invoking function
#3) 

# 1. function does not take argument not return any value (None)
# 2. function does not take argument but return some value
# 3. function take arguments but no return value
# 4. function take arguments and return some value


#def --> used to create function
#functionname()  --> to call the function


#Exapmle 1 
def myfun():
    print('Hello')
    
myfun()

#Exapmle 2 
def myfun(name):
    print('Hello', name)
    
myfun("Shailandra")

#Exapmle 3 
def cal(a,b):
    return (a+b)

print(cal(11,15))
sum = cal(5,6)
print(sum)

# #Example 4 
def func():
    return

print(func())

#Example 5 
def funa():
    i=10

print(funa())
