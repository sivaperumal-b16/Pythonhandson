#Heirarchy inheritance- Both child classes having same parent

class A():
    a,b=100,200
    def add(self):
        return self.a + self.b
class B(A):
    x,y=2000,1000
    def sub(self):
        return self.x - self.y
class C(A):
    i,j=10,20
    def mul(self):
        return self.i * self.j
    
obj1 = B()
print('***************Heirarchy Inheritance***************')
print(obj1.add())
print(obj1.sub())

obj2 = C()
print(obj2.add())
print(obj2.mul())