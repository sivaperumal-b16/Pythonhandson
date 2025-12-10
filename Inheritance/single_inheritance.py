#Example 1 - Single inheritance

class A():
    a,b=100,200
    def add(self):
        return self.a + self.b
class B(A):
    x,y=2000,1000
    def sub(self):
        return self.x - self.y


print('***************Single Inheritance***************')    
obj = B()
print(obj.add())
print(obj.sub())


#Example 2 - Accessing variables from one class to another while inheritance
class A():
    a,b=100,200

class B(A):
    i,j=2000,1000
    def calc(self,x,y):
        print('Add :' , x+y)                #local variables
        print('Sub :' , self.i - self.j)    #class variables of child class(B)
        print('Mul : ', self.a * self.b)    #class variables of Parent class(A)

    
    
print('***************Accessing variables from one class to another while inheritance***************')    
obj = B()
obj.calc(10,20)
