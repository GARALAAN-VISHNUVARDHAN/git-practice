# class computer:
#     def __init__(self,cpu,ram):
#         self.cpu=cpu
#         self.ram=ram
#         print("init")
#     def mouse(self):
#         print("move",self.cpu,self.ram)

# com=computer("i5",16)
# computer.mouse(com)
# com.mouse()
# a=6

class car:
    def __init__(self):
        self.mil=10
        self.com="bmw"
c1=car()
c2=car()

print(c1.mil,c1.com)

class student:
    def __init__(self,name,rollno):
        self.name=name
        self.rollno=rollno
    def show(self):
        print(self.name,self.rollno)

s1=student("vishnu",21)
s2=student("d",11)
s1.show()
        