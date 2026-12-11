tall = 0
while tall < 1 or tall > 100:
    try:
        tall = int(input("Gi meg et tall mellom 1 og 100: "))
    except ValueError:
        print("Gi meg et tall!")

print("Takk! Du svarte", tall)
