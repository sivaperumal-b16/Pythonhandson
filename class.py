#Example 1  - Define class and invoke class with objects
class myFirstClass:
    def greet(self):       #The self parameter is a reference to the current instance of the class, and is used to access variables that belong to the class.
        pass               #pass means empty function..which does't returns any
    def myFun(self,name):
        print(name)
   
obj1 = myFirstClass()
obj2 = myFirstClass()

obj1.greet()
obj2.myFun("Siva")


#Example 2 - Types of methods ----instance vs static methods
class mySecondClass:
    def m1(self):
        print('This is Instance method...')

    @staticmethod
    def m2(x,y):       #self is not required while declaring a static method
       return x+y

obj1 = mySecondClass()
obj1.m1()

output = mySecondClass.m2(10,20)   #calling static method directly through class not object
print(output)




        
