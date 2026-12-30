nombre = int(input("Entrez un nombre : "))
print(f"Table de {nombre} :")
for i in range(1, 11):
    resultat = nombre * i
    print(f"{nombre} x {i} = {resultat}")
    