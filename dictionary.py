my_dictionary = {"name" : "Siva",
                 "age": 24,
                 "role": "Tester"}

#Example 1 - Access items from dictionary
print('************ Example 1***************')
print(my_dictionary["name"])
print(my_dictionary.get("age"))  #using get()

#Example 2 - Change/update values in dictionary
print('************ Example 2***************')
my_dictionary["role"] = "Quality analyst"
print(my_dictionary)

#Example 3 - Reading values from dictionary using for loop
print('************ Example 3***************')
for i in my_dictionary:
    print(i)                    #prints only key ----name, age, role

#prints only value - method 1
for i in my_dictionary:
    print(my_dictionary[i])    #prints only value -----Siva, 24, Quality analyst

#prints only value - method 2
for i in my_dictionary.values():
    print(i)

#To read values along with key-value pair - Method 1
for x,y in my_dictionary.items():
    print(x,y)
    #print(x,':' ,y)

#To read values along with key-value pair - Method 2
for i in my_dictionary:
        print(i,my_dictionary[i])

#Example 4- Check if particular key exists
print('************ Example 4 ***************')
if "age" in my_dictionary:
    print(True)
else:
    print(False)

#Example 5 - Add items to dictionary
print('************ Example 5***************')
my_dictionary["Experience"] = "4 yrs"
print(my_dictionary)

#Example 6 - remove items from dictionary
print('************ Example 6***************')
my_dictionary.pop("Experience")
print(my_dictionary)

#'del will delete entire dictionary
#del my_dictionary
print(my_dictionary)    #NameError: name 'my_dictionary' is not defined

#'clear() function will just clear the items of dictionary
my_dictionary.clear()
print(my_dictionary)