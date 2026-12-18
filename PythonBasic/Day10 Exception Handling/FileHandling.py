#File Handling/Working with the text

# #step1 : Write data in text file
# file = open("C:/Users/Shailandra.Rathore/Downloads/DemoFiles/Test1.txt",'w')
# file.write("this is first statement\n")
# file.write("this is Second statement\n")
# file.write("this is Third statement\n")
# file.close()
# print("File in Closed")


# #step2 : How to Read the data from text file
# file = open("C:/Users/Shailandra.Rathore/Downloads/DemoFiles/Test1.txt",'r')
# print(file.readline())
# file.close()

#step3 : Append the data with Existing data
file = open("C:/Users/Shailandra.Rathore/Downloads/DemoFiles/Test1.txt",'a')
file.write("this is fourth statement\n")
file.write("this is Fifth statement\n")
file.write("this is sixth statement\n")
file.close()
file = open("C:/Users/Shailandra.Rathore/Downloads/DemoFiles/Test1.txt",'r')
print(file.read())
file.close()


