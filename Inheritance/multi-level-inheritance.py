#Example 2 - Multi level inheritance

from single_inheritance import A


class B(A):
    x,y=2000,1000
    def sub(self):
        return self.x - self.y
class C(B):
    i,j=10,20
    def mul(self):
        return self.i * self.j

    
obj = C()
print('***************Multi-Level Inheritance***************')
print(obj.mul())
print(obj.add())
print(obj.sub())