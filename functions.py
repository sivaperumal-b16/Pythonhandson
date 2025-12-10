#Example 1
def my_name(name):
    print("Hi" , name)

my_name('Siva')

#Example 2:
def calc(a,b):
    return a+b
print(calc(10,10))

#Example 3:
''''
if we don't know how many arguments will be passed while calling the function, then we can use *
'''
def multiple_args(*args):
    print(args)                 #('Siva', 'sundar', 'Rajesh')
    print(type(args))           #tuple

multiple_args("Siva","sundar","Rajesh")

#Example 4:
def multi_args(**kwargs):
    print(kwargs)                 #('Siva', 'sundar', 'Rajesh')
    print(type(kwargs))           #tuple

multi_args(firstname="Siva", lastname="Perumal")

