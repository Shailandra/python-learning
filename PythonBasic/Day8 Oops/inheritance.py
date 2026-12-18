# #Example 1

# class A:
#     def m1(self):
#         print("This is the m1 method from parent classs")
        
# class B(A):
#     def m2(self):
#         print("This is the m2 method from child class")

# bobj = B()
# bobj.m1()
# bobj.m2()

# #Example 2

# class A:
#     def m1(self):
#         print("This is the m1 method from parent classs")
        
# class B(A):
#     def m1(self):
#         print("This is the m2 method from child class")
    
#     def display(self):
#         super().m1()
        

# bobj = B()
# bobj.m1()
# bobj.display()

# #Example 3

# class A:
#     a,b=10,20
#     def m1(self):
#         print("This is the m1 method from parent classs")
        
# class B(A):
#     x,y=200,100
#     def m2(self):
#         print("This is the m2 method from child class")
#         print(self.x-self.y)
#         print(self.a*self.b)

# bobj = B()
# bobj.m2()
# bobj.m1()

# #Example 4

# class A:
#     a,b=10,20
#     def m1(self):
#         print("This is the m1 method from parent classs")
        
# class B(A):
#     a,b=200,100
#     def m2(self):
#         print("This is the m2 method from child class")
#         print(self.a-self.b)
#         print(super().a*super().b)

# bobj = B()
# bobj.m2()
# bobj.m1()

#Example 5

class A:
    a,b=10,20
    def m1(self):
        print("This is the m1 method from parent classs")
        
class B(A):
    a,b=20,10
    def m2(self):
        print("This is the m2 method from class B")
        print(self.a-self.b)
        print(super().a*super().b)

class C(B):
    a,b=50,10
    def m3(self):
        print("This is the m3 method from class C")
        print(self.a-self.b)
        print(super().a*super().b)
        
        
cobj = C()
bobj = B()

cobj.m3()
cobj.m2()
cobj.m1()

