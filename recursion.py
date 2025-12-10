def recursion(num):
    if num>=9 :
        return num + 1
    total = num + 1
    print(total)
    return recursion(total)           #recursion - function calling itself

lastdigit = recursion(0)
print(lastdigit)    
