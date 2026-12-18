#ExceptionHadling
#Exception is an event which will cause program termination

#try except else

# #Example 1
# print("This is a starting point of program...")
# print("This is a starting point of program...")
# print("This is a starting point of program...")
# try:
#     print(x)
# except:
#     print("Execption Occured")
    
# print("This is a end of program...")
# print("This is a end of program...")
# print("This is a end of program...")

# #Example 2
# print("This is a starting point of program...")
# print("program is in progress")
# try:
#     print(10/5)
# except ZeroDivisionError:
#     print("Exception occured..handled..")
# print("program completed..")

# #Example 3 Mutliple except block
# try:
#     num1, num2 = 10,0
#     result = num1/num2
#     print("Result is:",result)
# except ZeroDivisionError:
#     print("Thrown ZeroDivisionError exception......")
# except SyntaxError:
#     print("Thrown SyntaxError exception......")
# except:
#     print("Exception Handled")
# else:
#     print("No Exception occured")
# finally:
#     print("Always Execute")


#Example 4 User Defined Exception

def enterage(num):
    if num<0:
        raise  ValueError("Onlye Integers Allowed")
    if num%2==0:
        print("even")
    else:
        print("Odd")

num= -1
try:
    enterage(num)
except ValueError:
    print("Value Error exception occured and handled")
print("Program Completed")

