liste = [1,2,5, "A", "B",  [7,8,9]   ]

# print ut lista [7,8,9]
print(liste[-1])

# Legg til 10 på slutten av 7,8,9
liste[-1].append(10)
print(liste)

# Kan også gjøre alle de andre "tingene" vi
#  gjorde i stad

# Print bare 7-tallet fra den indre lista
print(liste[-1][0])
