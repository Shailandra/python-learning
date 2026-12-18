# Global and Local Variables 
#1. The variables created out side the function are called as global variables
#2. The variables created inside the function are called as Local variables
#3. We can create a gloabl variable inside the function as well using global keyword

#Example 1
# global_var = 20 

# def func():
#     local_var = 20
#     global_var = 10
#     print(global_var)
#     print(local_var)

# func()
# print(global_var)
# #print(local_var)

# #Example 2
# xy = 100 

# def cool():
#     xy = 200
#     print(xy)

# cool()

# #Example 3
# xy = 100 

# def cool():
#     global xy
#     xy = 200 #global variable
#     print(xy)
    

# cool()
# print(xy)

# #Example 4
# ab = 100 

# def cool():
#     global ab
#     xy = 200
#     print(xy)
#     print(ab)
    

# cool()

#Example 5

def cool():
    global x
    x = 100
    print(x)
    
cool()
print(x)