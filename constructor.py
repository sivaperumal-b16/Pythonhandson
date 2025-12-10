#Example 1 - Declaring a simple constructor
class myClass:
    def __init__(self):
        print("Vanakam da mapla!! from constructor")
    def m1(self,x,y):
        print(x+y)

obj = myClass()     #this will invoke constructor automatically and print in console. 
obj.m1(10,20)       #call this explicitly to return method m1


#Example 2 - Declaring a constructor with parameters
class myClass1:
    name = 'siva'               #class variable
    def __init__(self,name):
        print(name)             
        print(self.name)        #local variable

myClass1('Perumal')             #passing parameters

#Example 3 - 
''' 
Req - create a Emp class with constructor that accepts
id,name,sal as arguments. and create a method to display the same
'''
class Emp:
    def __init__(self,eid,ename,sal):
        '''create class variables inside constructor as per below'''
        self.eid=eid
        self.ename=ename
        self.sal=sal
    def display(self):
        print(self.eid,self.ename,self.sal)

e1 = Emp(205256,'siva',300000)
e1.display()

e2 = Emp(205257,'sundar',400000)
e2.display()

e3 = Emp(205258,'Rajesh',500000)
e3.display()

#Example 4 - string constructor __str__

class Emp:
    def __init__(self,eid,ename,sal):
        '''create class variables inside constructor as per below'''
        self.eid=eid
        self.ename=ename
        self.sal=sal
    def __str__(self):             #str constructor will only returns the string type
        return(self.ename)

e1 = Emp(205256,'siva',300000)
print(e1)
print('**********************************')


#Example 3 - 
class Vehicle:
    def __init__(self,name,model):
        self.name = name
        self.model = model
    def display(self):
        print(f" Vehicle is {self.name} and its model : {self.model}")


class Bike(Vehicle):                #Bike inherits Vehicle
    def favBike(self):
        print('Yamaha')

'''lets says if car has more information, then we can follow below approcah'''
class Car(Vehicle):                         #Car inherits Vehicle
    def __init__(self, name, model,color):
        super().__init__(name, model)       #name and model is used from parent class
        self.color=color                    #color is additional info, hence used self

    def favCar(self):
        print('Tata')
        print(f"Car's colour is : {self.color}")


bikes = Bike("Yahama","2025")      #parameters of Vehicle class
bikes.display()
bikes.favBike()

cars = Car("Tata", "2025","Blue")
cars.display()
cars.favCar()


        

        
    

