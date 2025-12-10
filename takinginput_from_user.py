''' input is the function to prompt for the user.
By default python will consider all inputs as string. If we want to convert then use int() as per below
'''

name = input('Enter your name:');
age = input('Enter your age:');

print("Name is: %s Age is: %d"  %(name, int(age)));  #type conversion