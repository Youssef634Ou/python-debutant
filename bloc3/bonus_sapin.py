hauteur = int(input("Entrez l'hauteur : "))
for i in range(hauteur):
    espaces = hauteur - i - 1
    etoiles = 2 * i + 1
    print(" " * espaces + "*" * etoiles)
    

