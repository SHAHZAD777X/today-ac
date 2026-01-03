x = frozenset([1,2,3,4,5])
y = frozenset([3,4,5,6,7])

print(x.isdisjoint(y)) #not common

print(x.difference(y)) #x-y

print(x | y)   #union