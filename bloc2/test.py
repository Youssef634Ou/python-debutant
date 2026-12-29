nombre = int(input("Entrez un nombre : "))
if nombre % 2 == 0:
    print("Le nombre est pair.")
else:
    print("Le nombre est impair.")


note = float(input("Entrez votre note : "))
if note >= 14:
    print("bien.")
elif note >= 10:
    print("admis.")
else:
    print("non admis.")


note = int(input("Entrez une note : "))

if note >= 0 and note <= 20:
    print("Note valide")
else:
    print("Note invalide")



if note < 0 or note > 20:
    print("Note invalide")
else:
    print("Note valide")