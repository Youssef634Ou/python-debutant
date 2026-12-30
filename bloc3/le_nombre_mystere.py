nombre_mystere = 37
essais = 0
while True:
    nombre = int(input("Entrez un nombre : "))
    essais += 1
    
    if nombre < nombre_mystere:
      print("Le nombre mystère est plus grand.")
    elif nombre > nombre_mystere:
      print("Le nombre mystère est plus petit.")
    else:
        print(f"Bravo, trouvé en {essais} essais")
        break



