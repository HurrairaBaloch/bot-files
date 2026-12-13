import copy
a = [[1], [2]]
b = a.copy()
b[0].append(9)
print(a)
a = [[1], [2]]
c = copy.deepcopy(a)
c[0].append(9)
print(a)
