'''
This is about how to handle modules and packages.

scripts present as per below folder structure ie.,scripts exists in two different packages and we're
trying to access and run from this client.py file'''

#Package1=>Module1=>display()
#Package1=>Package2=>Module2=>show()

#sys is inbuilt python function to access functions in different packages
import sys
sys.path.append("C:/Users/478264/OneDrive - dsm-firmenich/Documents/Pythonhandson/Modules/Package1")
sys.path.append("C:/Users/478264/OneDrive - dsm-firmenich/Documents/Pythonhandson/Modules/Package1/Package2")

import module1
module1.display()

import module2
module2.show()
