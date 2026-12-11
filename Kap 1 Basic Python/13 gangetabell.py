# Print gangetabellen:
"""
   ------------------  
 1 |    1   2   3   4
 2 |    2   4   6   8
 3 |    3   6   9  12
 4 |    4   8  12  16
"""

antall_tall = 5

# print overskriften
print("   ", end="")
for i in range(1, antall_tall+1):
    print(f"{i}  ", end="")
print()
# print -------------
print("-"*antall_tall*3)

for i in range(1, antall_tall+1):
    print(f"{i:2} | ", end="")
    for j in range(1, antall_tall+1):
        print(f"{i*j:2}", end=" ")
    print()

