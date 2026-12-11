bok = {"a": 1, "d": 4, "c": 2,
       "b": 23, "e": 99}
# 1 sorter boka på key:
bok1 = dict(sorted(bok.items()))
print(bok1)
# 2 sorter boka på value:
bok2 = dict( sorted(bok.items(), key=lambda x: x[1], reverse=True) ) 
print(bok2)
