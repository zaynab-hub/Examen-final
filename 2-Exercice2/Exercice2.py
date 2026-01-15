from PyQt5 import QtCore, QtGui, QtWidgets
import sys

class Ui_Form(object):

    def action(self):
        valeur = self.lineEdit.text()

        if valeur == "":
            self.lineEdit_2.setText("Erreur")
            return

        if not valeur.isdigit():
            self.lineEdit_2.setText("Erreur")
            return

        n = int(valeur)
        resultat = n * 2
        self.lineEdit_2.setText(str(resultat))

    def sauvegarder(self):
        valeur = self.lineEdit_2.text()
        if valeur == "":
            return

        fichier = open("resultats.txt", "w")
        fichier.write(valeur)
        fichier.close()

    def charger(self):
        try:
            fichier = open("resultats.txt", "r")
            valeur = fichier.read()
            fichier.close()
            self.lineEdit_2.setText(valeur)
        except:
            self.lineEdit_2.setText("Erreur")

    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(400, 220)

        self.label = QtWidgets.QLabel(Form)
        self.label.setGeometry(QtCore.QRect(20, 30, 150, 30))
        self.label.setText("Entrer la valeur de N")

        self.label_2 = QtWidgets.QLabel(Form)
        self.label_2.setGeometry(QtCore.QRect(20, 80, 150, 30))
        self.label_2.setText("Voici le double")

        self.lineEdit = QtWidgets.QLineEdit(Form)
        self.lineEdit.setGeometry(QtCore.QRect(180, 30, 180, 30))

        self.lineEdit_2 = QtWidgets.QLineEdit(Form)
        self.lineEdit_2.setGeometry(QtCore.QRect(180, 80, 180, 30))

        self.pushButton = QtWidgets.QPushButton(Form)
        self.pushButton.setGeometry(QtCore.QRect(100, 130, 200, 30))
        self.pushButton.setText("Valider l'opération")
        self.pushButton.clicked.connect(self.action)

        self.btnSave = QtWidgets.QPushButton(Form)
        self.btnSave.setGeometry(QtCore.QRect(50, 170, 120, 30))
        self.btnSave.setText("Sauvegarder")
        self.btnSave.clicked.connect(self.sauvegarder)

        self.btnLoad = QtWidgets.QPushButton(Form)
        self.btnLoad.setGeometry(QtCore.QRect(220, 170, 120, 30))
        self.btnLoad.setText("Charger")
        self.btnLoad.clicked.connect(self.charger)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    Form = QtWidgets.QWidget()
    ui = Ui_Form()
    ui.setupUi(Form)
    Form.show()
    sys.exit(app.exec_())

from bibliotheque.bibliotheque import Bibliotheque

b = Bibliotheque()

while True:
    print("\n1 Ajouter document")
    print("0 Quitter")
    c = input("Choix : ")

    if c == "1":
        b.ajouter_document()
    elif c == "0":
        break