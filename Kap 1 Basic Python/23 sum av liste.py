tall = [1,4,6,3,1]
# Finn summen av tallene ved hjelp av en
# for-løkke
sum = 0
for x in tall:
    sum += x
print("Summen er", sum)

# Finn det største tallet i lista:
største = tall[0]
for x in tall:
    if x > største:
        største = x
print(f"Det største tallet i lista er {største}")
