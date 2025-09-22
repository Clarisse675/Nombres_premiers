"""
Module principal pour la vérification et l'affichage des nombres premiers.
"""

def isprime(p):
    """
indique si le nombre p est premier.
p est un nombre positif.
    """
    if p in (1, 0):
        return False
    for i in range(2,p) :
        if p%i == 0 :
            return False
    return True
#### Fonction principale


def main():
    """
affichage de la liste des nombres premiers inférieurs à 100
    """

    # vos appels à la fonction secondaire ici

    for n in range(100):
        if isprime(n):
            print(n, end=", ")

    print()


if __name__ == "__main__":
    main()
