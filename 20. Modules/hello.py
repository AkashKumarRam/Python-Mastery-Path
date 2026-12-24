# This is the best way to import ---

import math as m

print(m.sqrt(16))
print(m.floor(5.9))
print(m.ceil(6.1))


# Another Way to import modules but this is not recommended
# from math import sqrt

# print(sqrt(100))


# Very bad way to import. This mean i import all functions at once
# from math import *

# print(sqrt(100))
# print(floor(100.4))
# print(ceil(100.1))


import random

# Eta 0.0 - 1.0 porjonto random number debe
print(random.random())

print(random.randint(1, 10))

my_list = ["Akash", "Anjali", "Monu", "Subarat"]

# Choice akta list nei ar randomly sei list er bhetorer value ke print kore
print(random.choice(my_list))

random.shuffle(my_list)
print(my_list)


import datetime

today = datetime.date.today()
print(today)

now = datetime.datetime.now()
print(now)
