#Example 2
'''slicing strings
starting index starts from  0
Ending index starts from 1 '''

str='Welcome'
print(str[1:3])  #el
print(str[1:4])  #elc
print(str[1:])   #elcome
print(str[:3])   #Wel
print(str[1:-1]) #elcom  --- -1 will remove from last character
print(str[1:-2]) #elco  --- -2 will remove from last characters

#Example 3
str = 'welcome'
print(max(str))  #w
print(min(str))  #c
print(len(str))  #c

#Example 4
str='Welcome'
print('Wel' in str)  #True
print('wel' in str)  #False
print('lme' in str)  #False

print('Wel' not in str)  #False
print('wel' not in str)  #True
print('lme' not in str)  #True

#Example 8 - String comparision
print("time" ==" tim")      #False
print("right" >= "left")    #True
print("free"!="freedom")    #True
print("arrow">"arron")      #True      since the length is same, python will check the alphabetical order.As 'w' is greater than 'n' it should return true
print("teeth" < "tee")      #False
print("teeth" > "")         #True
print('*************************')

#Example 9
str = 'WELCOMETOPYTHON2025'
print(str.isalnum())       #True
print(str.isalpha())       #False
print(str.islower())       #False
print(str.isupper())       #True
print("foryou".isidentifier()) #True. Since 'for' reserved keyword
print(str.isspace())
print(str.startswith('WEL')) #True
print(str.endswith('2026'))  #False
print(str.count('T'))        #2 ---It will look for the no.of occurence in string
print('*************************')

#Example 10 - String conversion
str = "WelcoMe tO pYthon"
print(str.capitalize())     #Welcome to python
print(str.upper())          #WELCOME TO PYTHON
print(str.lower())          #welcome to python
print(str.title())          #Welcome To Python
print(str.replace("tO pYthon", "to my python")) #WelcoMe to my python
print(str.swapcase())       #wELCOmE To PyTHON