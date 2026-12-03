from functools import reduce
a = [1,2,34,54,65,57,65,24,90]

def greater(a, b):
    if (a>b):
        return a
    return b

print(reduce(greater, a))