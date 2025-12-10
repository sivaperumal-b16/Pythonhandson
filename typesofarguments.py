#Exmaple 1 - Types of arguments
def arguments(i,j):
    print(i,j)          

arguments(10,20)        #10 20   ---Positional arguments
arguments(j=20,i=10);   #10 20   ---keyword arguments

#Exmaple 2 - Default value assigned to positonal arguments
def arguments(i,j=10):
    print(i,j) 

arguments(10,20)        #10 20
arguments(10)           #10 10

#Example 3 - Keyword arguments
def greeting(name,greet):
    print(greet,name)

greeting(greet='Hi',name='Siva')

#Example 4 - 
def func(a,b,c):
    print(a,b,c)


func(10,b=20,c=30)
#func(a=10,b=20,30) ------ compile time Error : Positional argument cannot appear after keyword arguments
#func(10,20,b=30)    ------ run time error  : got multiple values for argument 'b'

