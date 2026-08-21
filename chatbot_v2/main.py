# my flashcards
from script import *

print("Générateur de fiche révision CLI")

print("1. Ajouter une fiche")
print("2. Réviser toutes les fiches")
print("3. Réviser uniquement les fiches ratées")
print("4. Quitter")


try:
    choix = int(input("Choix : "))

    if choix == 1:
        print("Ajouter une fiche: ")
        categorie = input("entrez la catégorie: ")
        categorie.lower().strip()
        question = input("entrez la question: ")
        question.lower().strip()
        answer = input("entrez la answer: ")
        answer.lower().strip()

        ajouter_fiche(categorie, question, answer)

    elif choix == 2:
        print("quelle catégorie: ")
        reviser_fiche("poo")

except NameError, ValueError:

    print("Choix invalide")
