#declaring lists
myList1 = ['Apple', 'Orange', 'Mango']
myList2 = ['Apple', 10, 'Mango']
myList3 = []

print(myList1)
print(myList2)
print(myList3)

#Example 1 - Accessing specific values from list
print(myList1[0])   #Apple
print(myList1[2])   #Mango
print(myList1[-1])  #Mango --- negative value returns from the end of list
print('**************')

#Example 2 - Accessing range values from list
myList = ['Apple', 'Orange', 'Mango', 'Jackfruit', 'Kiwi', 'Pomegranate']
print(myList[2:4])  #Mango,Jackfruit
print('***************')

#Example 3 - Loop through the list and update specific value
myList = ['Apple', 'Orange', 'Mango', 'Jackfruit', 'Kiwi', 'Pomegranate']
for i in myList:
    # print(i)
    if i[2] :
        myList[2] = "Avacado"
print(myList)

#Example 4 - check if the value contains in the list
if 'Avacado' in myList : 
    print('Yup, loop worked')
else:
    print('No, you need to improve in looping!!!')
print('**************')

#Example 5 - Add(Append and Insert) items to the list
myList.append('Banana')     #append function will add items at the end
myList.insert(1,'Cherry')   #insert function will add items at the index that we specify
print(myList)
print('**************')

#Example 6 - Return the length of the values inside list
print('Now the total length is:' , len(myList))
print('**************')

#Example 7 - Remove items from the list
#using pop() function
myList.pop(1)           #specify index
print('List after remove item with pop function:',myList)
#using del keyword
del myList[6]
print('List after remove item with del keyword:',myList)
#using clear() function
myList.clear()
print('List after remove item with remove function:',myList)        #[]
print('**************')

#Example 8 - Copy same values to another list
myList1 = ['Apple', 'Orange', 'Mango']
myList2 = list(myList1)
print(myList2)
print('**************')

#Example 9 - Add values from one list to another using looping
myList1 = ['a','b','c']
myList2 = [1,2,3]
for i in myList2:
    myList1.append(i)
print(myList1)
print('**************')

#Example 10 - Add values from one list to another using extend function
myList1 = ['a','b','c']
myList2 = [1,2,3]
myList1.extend(myList2);
print(myList1)
print('**************')



