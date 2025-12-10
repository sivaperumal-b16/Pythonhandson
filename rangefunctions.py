# it will list from 0 to n-1 range
print(list(range(10)))  #[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

#to print values between the range
print(list(range(2,10))) #[2, 3, 4, 5, 6, 7, 8, 9]

#print only even numbers from 1 to 10
print(list(range(2,10,2))) #[2, 4, 6, 8]

#print only odd numbers from 1 to 10
print(list(range(1,10,2))) #[1, 3, 5, 7, 9]

#print decending order from 1 to 10
print(list(range(10,1,-1))) #[10, 9, 8, 7, 6, 5, 4, 3, 2]

#print ascending order from 1 to 10
print(list(range(1,10,1))) #[1, 2, 3, 4, 5, 6, 7, 8, 9]

# -10 -9 -8 -7 -6 -5 -4 -3 -2 -1 0 1 2 3 4 5 6 7 8 9
print(list(range(-10,-1,2))) #[-10,-8,-6,-4,-2]

# -10 -9 -8 -7 -6 -5 -4 -3 -2 -1 0 1 2 3 4 5 6 7 8 9
print(list(range(-10,1,2))) #[-10,-8,-6,-4,-2, 0]
