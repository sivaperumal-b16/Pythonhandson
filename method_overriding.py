#Example 1 - Method overriding. 

''' 
If the method used in parent class and the same method used in child class is called Method overriding
'''
class A:
    def m1(self):
        print("This is method 1 from Class A")

class B(A):
    def m1(self):
        print("This is method 1 from Class B")

obj = B()
obj.m1()

#Example 2 - Retrive Class A properties using super() function while method overriding

'''
lets's say in method overriding example, if we want to retive the parent class method
then we use super() function'''

class A:
    def m1(self):
        print("This is method 1 from Class A")
class B(A):
    def m1(self):
        print("This is method 1 from Class B")
        super().m1()

obj = B()
obj.m1()
