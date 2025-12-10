from personnage import personnage
from tabulate import tabulate

joueur1 = personnage("Archer","Guerrier",10, 100, 15, 5)
joueur2 = personnage("Gandalf","Magicien",10,80,5,15)

joueur1.afficher_infos()
joueur2.afficher_infos()

joueur1.attaquer(joueur2)
joueur2.afficher_infos()