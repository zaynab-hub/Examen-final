class Triangle:
    def __init__(self, n):
        self.n = n

    def generer(self):
        lignes = []
        for i in range(1, self.n + 1):
            lignes.append("*" * i)
        return lignes


class Affichage:
    def afficher(self, gauche, droite):
        for i in range(len(gauche)):
            print(gauche[i].ljust(len(gauche[-1]) + 3) + droite[i])


# Programme principal
n = int(input("Entrez un nombre: "))

t1 = Triangle(n)
t2 = Triangle(n)

gauche = t1.generer()
droite = t2.generer()

aff = Affichage()
aff.afficher(gauche, droite)