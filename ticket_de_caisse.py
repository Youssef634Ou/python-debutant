article = input("Article : ")
prix = float(input("Prix : "))
quantité = int(input("Quantité : "))
remise = float(input("Remise (en %) : "))
total = prix * quantité
remise_montant = total * (remise / 100)
payer = total - remise_montant
print(f"{quantité} x {article}")
print(f"Total   : {total:.2f} DH")
print(f"Remise  : {remise_montant:.2f} DH")
print(f"À payer : {payer:.2f} DH")

