'''
In this we're invoking functions which contains classes as well
'''

#packA=>employee.py=>Employee()=>displayemp()
#packB=>student.py=>Student()=>displaystu()


import sys
sys.path.append("C:/Users/478264/OneDrive - dsm-firmenich/Documents/Pythonhandson/Modules/packA")
sys.path.append("C:/Users/478264/OneDrive - dsm-firmenich/Documents/Pythonhandson/Modules/packB")

import employee
obj1=employee.Employee("288", "Siva", "300000")
obj1.displayemp()

import student
obj1=student.Student("123", "sundar")
obj1.displaystu()