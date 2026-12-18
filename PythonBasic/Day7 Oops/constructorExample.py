# #Example 7 after the Example 6 form opps.py

# class myClass:
#     def __init__(self):
#         print("This is constructor..")
        
#     def m1(self):
#         print("this is method")
    
#     def m2(self,x,y):
#             return x+y

# c1 = myClass()  
# c1.m1()
# print(c1.m2(10,20))


# #Example 8 : 
# class myClass:
#     name = "John"
#     def __init__(self,name):
#         print(name)
#         print(self.name)
    

# c1 = myClass("Shailandra")

# #Example 9
# #Req : Emp Class --> create one consturctor eid,ename,esal print the data by writing someother method display

# class Emp:
#     def __init__(self, eid, ename, esal):
#         self.eid =eid
#         self.ename=ename
#         self.esal = esal
        
#     def display(self):
#         print(self.eid, self.ename, self.esal)

# c1 = Emp(123,"Shailandra",250000)
# c1.display()

# c2 = Emp(124,"John",150000)
# c2.display()

#Example 10
#Req : Emp Class --> create one consturctor eid,ename,esal print the data by writing someother method display

class Emp:
    def __init__(self, eid, ename, esal):
        self.eid =eid
        self.ename=ename
        self.esal = esal
        
    def __str__(self):
        return (self.ename)
    

    # def display(self):
    #     print(self.eid, self.ename, self.esal)

c1 = Emp(123,"Shailandra",250000)
print(c1)
        