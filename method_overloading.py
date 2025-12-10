class Myclass:
    def calc(self,a,b):
        if isinstance(a,str) and isinstance(b,str):
            return a + b        # Concatenation for strings
        elif isinstance(a,int) and isinstance(b,int):
            return a + b        # Addition for numbers
        else:
            return 'Not supported data combinations'

obj = Myclass()

#one thing('calc') has multiple forms which is nothing but polymorphism
print(obj.calc(10,20))
print(obj.calc("Hi "," Siva"))
print(obj.calc("Hi",20))
        
