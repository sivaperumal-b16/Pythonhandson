#Example 1
print("Hi, this is before try")
print("Hi, this is before try")
try:
    print(x)
except:
    print('Exception handled')
print("Hi, this is after try")
print("Hi, this is after try")

#Example 2 - Handling multiple exceptions   ----try,except,else,finally

print("Hi, this is before try")
print("Hi, this is before try")
try:
    result = 10 / int(input("Enter a number: "))
    print(f"Result: {result}")
except ZeroDivisionError:
    print('ZeroDivisionError Exception handled')
except SyntaxError:
    print('SyntaxError Exception handled')
except ValueError:
    print('ValueError occured : Please Enter a valid number')
except:
    print('Default Exception handled')
else:
    print('No exception occured')
finally:
    print('this will always execute')

print("Hi, this is after try")
print("Hi, this is after try")


#Example 3 - Use user own exceptions using 'raise'

def check_num(num):
    if num<0:
        raise ValueError("Only valid numbers were allowed")
    if num%2==0:
        print("Even number")
    else:
        print("Odd number")
try:
    check_num(int(input("Enter your number:")))
finally:
    print('Execution completed')


