def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2

print("tout va bien")



def mention(note):
    if note >= 16:
        return "Très bien"

    elif note >= 14:
        return "Bien"

    elif note >= 12:
        return "Assez bien"

    elif note >= 10:
        return "Passable"

    else:
        return "Échec"


print(mention(15))
print(mention(8))
print(mention(18))