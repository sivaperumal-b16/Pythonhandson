'''closure is a function having access to scope of its parent function
after the parent function has retured '''

#or
'''
A closure in Python is a nested function that "remembers" the variables 
from its enclosing scope even after the outer function has finished executing. '''

#Example 1
def parent_function(Person):        #parent_function refers to outer_scope
    coins = 3

    def child_function():           #child_function refers to inner_scope
        nonlocal coins      #nonlocal refers to coins in parent_function
        coins -= 1
        if(coins>1):
            print(f"{Person} has {str(coins)} coins left")         #f_strings
        elif(coins==1):
            print(f"{Person} has {str(coins)} coins left")
        else:
            print('No coins left')
    return child_function

siva = parent_function("Siva")
siva()
siva()

sundar = parent_function("Sundar")
sundar()


#Example 2
def outer_function(x):
    def inner_function(y):
        return x + y  # 'x' is remembered from the outer scope
    return inner_function

# Create a closure
closure = outer_function(10)

# Call the closure
print(closure(5))  # Output: 15
print(closure(20))  # Output: 30