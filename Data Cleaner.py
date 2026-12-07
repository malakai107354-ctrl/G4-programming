"""
Filename: <Date Cleaner.py>>
Author: Croft, Malakai>
Created: 12/7/2026
Instructor: Burgess
"""


raw_data = [42, "3.14", True, "error", 100, False, "25", 9.81, "N/A", 0]


Booleans = []
Numbers = []
Strings = []


for i in range(len(raw_data)):
     #Booleans.append(raw_data[i])
     #Numbers.append(raw_data[i])
     #Strings.append(raw_data[i])

     if type(raw_data [i]) == bool:  # returns True
         raw_data[i] = "True"
x=25
print(type(x)) #prints

isinstance("data, data_type")
# Check a single built-in type
isinstance(42, int)          # True
isinstance("hello", int)     # False
if isinstance(raw_data[i],bool): # returns true if raw_data[i] is a boolean

