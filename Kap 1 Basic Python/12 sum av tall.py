# Be brukeren om et tall, og
# print ut summen av alle tallene 
# 1+2+3+4.... opp til og med det tallet 

# Eksempel: 
# 3 => 1+2+3 -  print 6 
# 4 => 1+2+3+4 -  print 10  
n = int(input("Gi meg et tall"))
sum = 0
for i in range(1, n+1):
    sum += i
print(f"Summen av tallene opp til og med {n} er {sum}")