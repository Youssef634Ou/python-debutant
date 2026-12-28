montant = int(input("Entrez le montant à rendre : "))
Billets_de_50 = montant // 50
montant = montant % 50
Billets_de_20 = montant // 20
montant = montant % 20
Billets_de_10 = montant // 10
montant = montant % 10
Billets_de_5 = montant // 5
montant = montant % 5
Pièces_de_2 = montant // 2
montant = montant % 2
Pièces_de_1 = montant

print(f"Billets de 50 : {Billets_de_50}")
print(f"Billets de 20 : {Billets_de_20}")
print(f"Billets de 10 : {Billets_de_10}")
print(f"Billets de 5 : {Billets_de_5}")
print(f"Pièces de 2 : {Pièces_de_2}")
print(f"Pièces de 1 : {Pièces_de_1}")