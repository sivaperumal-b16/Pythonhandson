my_set1={"Apple","Orange","Mango"}
my_set2={1,2,40}
print(my_set1)
print(my_set2)

#Example 1 - Accessing values from set
#my_set1[0]  #specific values can't be accessed from set ---Error - 'set' object is not subscriptable
print('******Example 1***********')
for i in my_set1:
    print(i)

#Example 2 - Add and update values to set
print('******Example 2***********')
my_set1.add("Kiwi")   #add() will only add single value to the set
print(my_set1)       
my_set1.update(["Banana","Lassi"])      #update() will add multiple values to the set
print(my_set1)

#Example 3 - Remove values from the set
#remove() will remove values from set. If no matching values found, then it will throw error
print('******Example 3***********')
my_set1={"Apple","Orange","Mango"}
my_set1.remove("Orange")
#my_set1.remove("njxz")     #KeyError: 'njxz'
print(my_set1)

#Discard() will also remove values from set. If no matching values found, then it won't throw error
my_set1.discard("Apple")
my_set1.discard("jsdjdf")
print(my_set1)

#Example 4 - clear all items from the set
print('******Example 4***********')
my_set={"Apple","Orange","Mango"}
my_set.clear()
print(my_set)               #set()

#Example 5 - Add values from one list to another using union function
print('******Example 5***********')
my_set1={"Apple","Orange","Mango"}
my_set2={1,2,40}
my_set1 = my_set1.union(my_set2)
print(my_set1)      #{'Orange', 1, 'Apple', 2, 40, 'Mango'}

#Example 6 - Add values from one list to another using update function
print('******Example 6***********')
my_set1={"Apple","Orange","Mango"}
my_set2={1,2,40}
my_set1.update(my_set2)
print(my_set1)