n = int(input("Saisir le nombre de lignes : "))

symbole1 = "*"
symbole2 = "*"

for i in range(n):
    print(symbole1.ljust(n + 3) + symbole2)
    symbole1 = symbole1 + "*"
    symbole2 = symbole2 + "*"