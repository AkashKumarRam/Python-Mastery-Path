import copy

original = [54, 68, 76, [67, 19, 20, 78], 98, 100, 3]

# Ei trick use kore kono object er value ke copy korte parbo
shallow = copy.copy(original)


"""
Shallow copy only bairer mutable object er value copy kore ar address copy 
kore, kintu jodi mutable object er bhetore aro mutable object thake tahole
setar address ar original jar kach theke copy kore hoyeche setar address
same thake tai value change korle original ero value change oi 
"""
# Ekhane object er bhetorer object value change korte gele orignal ar copy
# dutotei change hoye jai
shallow[3][1] = 999

# Kintu nested object er bairer value change korle copy tei change hoi
# original e change hoina
shallow[5] = 1800

print(original, id(original))
print(shallow, id(shallow))

"""
jodi chau object er bhetorer nested mutable object ero value copy hoye jai 
tahole shallow copy use na kore deep copy use korte hoi
"""
deep = copy.deepcopy(original)

deep[3][1] = 899
print(deep, id(deep))
print(original, id(original))

"""
** Shalow Copy Fast hoi ar Deep Copy Slow hoi
"""
