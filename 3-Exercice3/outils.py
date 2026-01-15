class Outils:
    def __init__(self):
        self.nombres = []

    def saisir(self):
        self.nombres = []
        print("Saisir 10 nombres :")
        for i in range(10):
            n = int(input(f"Nombre {i+1} : "))
            self.nombres.append(n)

    def min(self):
        m = self.nombres[0]
        for n in self.nombres:
            if n < m:
                m = n
        return m

    def max(self):
        m = self.nombres[0]
        for n in self.nombres:
            if n > m:
                m = n
        return m

    def somme(self):
        s = 0
        for n in self.nombres:
            s += n
        return s

    def moyenne(self):
        return self.somme() / len(self.nombres)