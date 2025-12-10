class myClass:
    a,b=10,20           #class variables

    def myFunc(self):               #we can't access directly as a+b. we need to call the class instance 'self.a'
        print(self.a + self.b)      #30
        print(self.a * self.b)      #200
obj = myClass()
obj.myFunc()
print('***************************')


#Example 2 - combination of local,class and global variables
a,b=10,20               
class myClass2:
    i,j=100,200         
    def myFun(self,x,y):
        print(x+y)              #local variable
        print(self.i + self.j)  #class variable
        print(a+b)              #global variable

obj1 = myClass2()
obj1.myFun(1000,2000)
print('***************************')


#Example 3 - combination of local,class and global variables when the variable name is same
a,b=10,20               
class myClass2:
    a,b=100,200         
    def myFun(self,a,b):
        print(a+b)                 #local variable
        print(self.a + self.b)     #class variable
        print(globals()['a'] + globals()['b'])                 #global variable

obj1 = myClass2()
obj1.myFun(1000,2000)

