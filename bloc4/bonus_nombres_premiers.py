def est_premier(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True
def compter_premiers(limite):
    compteur = 0

    for nombre in range(2, limite + 1):
        if est_premier(nombre):
            compteur = compteur + 1

    return compteur