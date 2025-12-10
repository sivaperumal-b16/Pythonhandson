#Example 1 - Declaring local and global variables
a=100  #Global variable - Defined outside the function

def cal():
    a=200       #local variable - Defined outside the function
    print(a)    #200

cal();

#Example 2 - Using global variable in local variable and update its value
a=100

def cal():
    global a
    a=200
    print(a)
cal();
