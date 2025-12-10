x=10;
y=10.1;
z="Hi Siva"

print(type(x));
print(type(y));
print(type(z));


########## Example1 ##########
print('########## Example1 ##########');
print(x);
print(y);
print(z);

#instead,print everything in single line
print(x,y,z);



########## Example2 ##########
print('########## Example2 ##########');
#assign values to variables in single line
a,b,c = 10, 20, 'Hi Siva';
print(a,b,c);



########## Example3 ##########
print('########## Example3 ##########');
#if different variables has same value, then assign like this
a=b=c=100;
print(a,b,c);



######### Example4 ##########
#swapping of values
print('########## Example4 ##########');
a=10;
b=20;
print('Before swap:' , a,b);
a,b=b,a;
print('After swap:' , a,b);


######### Example5 ##########
#Assign dynamic values
print('########## Example5 ##########');
a=10;
print(a);
a='Hi Siva';
print(a);

######### Example6 ##########
#Deleting variables
x=10;
y=10.1;
z="Hi Siva"

del y;        #del is the keyword to delete

print(x);
print(y); #error will be thrown as 'NameError: name 'y' is not defined' in runtime
print(z);





