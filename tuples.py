my_tuple=('Apple','Mango','Orange')
print(type(my_tuple))
print(my_tuple)

#Example 1 - Modify tuple
'''As tuple is immutable this can't be updated directly
But we can update it by converting tuples to list'''

my_tuple=('Apple','Mango','Orange')
my_list=list(my_tuple)
my_list[0]='kiwi'
my_tuple=tuple(my_list)
print(my_tuple)

# #Example 2 - Insert/Append values tuple is not possible in tuple
# my_tuple=('Apple','Mango','Orange')
# my_tuple[0] = 'kiwi'   #Error - 'tuple' object does not support item assignment

#Example 3 - Removal/Deletion of tuple is not possible
#del my_tuple[0]        #Error - 'tuple' object doesn't support item deletion

#Example 4 - Joining tuple is possible
my_tuple1=('Apple','Mango','Orange')
my_tuple2=(1,2,3)
my_tuple1=my_tuple1 + my_tuple2
print(my_tuple1)

#Example 5 - Compare tuples
my_tuple1=(10,20,30)
my_tuple2=(1,2,3)
if my_tuple1==my_tuple2:
    print('Both tuples are equal')
else:
    print('Both tuples are not equal')
