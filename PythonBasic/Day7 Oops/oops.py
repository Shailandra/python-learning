# Example 1: How to create a class

# class myClass:
#     def myfun(self):  # self means a perticular methond belog to the same class
#         pass   # pass is nothing but none
#     def display(self,name):
#         print(name)
        
# # How to create an object of class

# myclass1 = myClass()
# myclass2 = myClass()
# myclass3 = myClass()

# myclass1.myfun()
# myclass1.display("Shailandra")


# # Example 2: *******************************************************************

# class myClass:
#     def m1(self): #we can invoke by using object only
#         print("this is instance method.....")
        
#     @staticmethod #we can invoke by using class directly 
#     def m2(self,num):
#         print(self, num)

# mc1 = myClass()
# mc1.m1()
# mc1.m2(100,200)
# myClass.m2(100,200)

# Example 3: *********************************************************************

# Global Variable
# Local Variables 
# Class Variables 

# class myClass:
#     a, b = 10,20 #class variables
#     #class varibale we can not access inside the method directly we need to use self.a like that
    
#     def add(self):
#         print(self.a,self.b)
        
#     def mul(self):
#         print(self.a*self.b)
        
# c1=myClass()
# c1.add()
# c1.mul()

# #Example 4 :

# i,j = 15,25
# class myClass:
#     a,b= 10,20
#     def add(self,x,y):
#         print(x+y)
#         print(self.a+self.b)
#         print(i,j)
        
# c1 = myClass()
# c1.add(30,40)

# #Example 5 :

# a,b = 15,25
# class myClass:
#     a,b= 10,20
#     def add(self,a,b):
#         print(a,b) #local Variable
#         print(self.a+self.b) # class variable
#         print(globals()['a']+globals()['b'])


        
# c1 = myClass()
# c1.add(30,40)

# #Example 6 : one class can have multiple objects 

# class myClass:
#     def display(self,name):
#         print("this is display method..........")
#         print(name)


# obj1 = myClass()
# obj1.display("John")

# obj2 = myClass()
# obj2.display("Shailandra")


#Example 6 : one class can have multiple objects 

class myClass:
    def display(self,name):
        print("this is display method..........")
        print(name)


obj1 = myClass()
obj1.display("John")

obj2 = myClass()
obj2.display("Shailandra")