x1 = float(input("Entrez la coordonnée x du premier point : "))
y1 = float(input("Entrez la coordonnée y du premier point : "))
x2 = float(input("Entrez la coordonnée x du deuxième point : "))
y2 = float(input("Entrez la coordonnée y du deuxième point : "))
distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
print(f"La distance entre les deux points est : {distance:.2f}")
