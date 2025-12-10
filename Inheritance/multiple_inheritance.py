#Multiple inheritance- same child classes having different parent

class A():
    a,b=100,200
    def add(self):
        return self.a + self.b
class B():
    x,y=2000,1000
    def sub(self):
        return self.x - self.y
class C(A,B):
    i,j=10,20
    def mul(self):
        return self.i * self.j
    
obj1 = C()
print('***************Multiple Inheritance***************')
print(obj1.add())
print(obj1.sub())
print(obj1.mul())