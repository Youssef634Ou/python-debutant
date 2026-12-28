duree = int(input("Entrez la durée en secondes : "))
heures = duree // 3600
minutes = (duree % 3600) // 60
secondes = duree % 60
print(f"{heures} h, {minutes} min, {secondes} s")
