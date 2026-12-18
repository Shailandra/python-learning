# #Approach 1
# import a,b

# obj1=a.Animal()
# obj1.display()

# obj2=b.Bird()
# obj2.display()

# #Approach 2
# from a import Animal
# from b import Bird

# obj1=Animal()
# obj1.display()

# obj2=Bird()
# obj2.display()

#Approach 3
from a import *
from b import *

obj1=Animal()
obj1.display()

obj2=Bird()
obj2.display()