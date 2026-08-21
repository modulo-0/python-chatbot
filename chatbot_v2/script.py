import json, random
import mysql.connector




connexion = mysql.connector.connect(
     host="localhost",
     user="root",
     passwd="",
     database="flashcard",
     use_pure=True
)


curseur = connexion.cursor()


curseur.execute("""
    CREATE TABLE IF NOT EXISTS fiche (
        id INT AUTO_INCREMENT PRIMARY KEY,
        categorie VARCHAR(100) NOT NULL,
        question TEXT NOT NULL,
        answer TEXT NOT NULL
    )
""")

cartes_poo = [
    ("POO", "Qu'est-ce qu'une classe ?", "Un modèle/plan qui définit les attributs et méthodes d'un objet."),
    ("POO", "Qu'est-ce qu'un objet ?", "Une instance concrète d'une classe."),
    ("POO", "Qu'est-ce que l'encapsulation ?", "Le fait de cacher les détails internes d'un objet et de n'exposer que ce qui est nécessaire."),
    ("POO", "Qu'est-ce que le polymorphisme ?", "La capacité d'objets de classes différentes à répondre à la même méthode de manières différentes."),
    ("POO", "Qu'est-ce qu'une classe abstraite ?", "Une classe qui ne peut pas être instanciée directement et sert de base à d'autres classes."),
]

curseur.executemany("""
    INSERT INTO fiche (categorie, question, answer)
    VALUES (%s, %s, %s)
""", cartes_poo)

connexion.commit()








def ajouter_fiche(categorie, question, answer):
    with open("fiche.json", "r") as f:
        fiche = json.load(f)

    carte = fiche["carte"]
    card = {
        "categorie": categorie,
        "question": question,
        "answer": answer
    }
    fiche["carte"].append(card)

    with open("fiche.json", "w") as f:
        f.write(json.dumps(fiche, indent=4))

def reviser_fiche(categorie):
    with open("fiche.json", "r") as f:
        fiche = json.load(f)
    questions = []
    reponses = []
    for i in fiche["carte"]:
        if i["categorie"] == categorie:
            questions.append(i["question"])
            reponses.append(i["answer"])

    for question, reponse in zip(questions, reponses):
        print(question)
        answer = input("la reponse: ")
        print(reponse)

