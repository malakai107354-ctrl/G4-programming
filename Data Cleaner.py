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

    if isinstance(raw_data[i],bool): # returns true if raw_data[i] is a boolean
        Booleans.append(raw_data[i])

    elif isinstance(raw_data[i], int):  # returns true if raw_data[i] is a boolean
        Numbers.append(float(raw_data[i]))

    elif isinstance(raw_data[i], str):  # returns true if raw_data[i] is a boolean
        Strings.append(raw_data[i])

print(Booleans)
print(Numbers)
print(Strings)



