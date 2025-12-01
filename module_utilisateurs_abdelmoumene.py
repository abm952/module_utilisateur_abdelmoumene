# ============================================================
#                 MODULE : Gestion Utilisateurs
# ============================================================

users = []

def ajouter_user():
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = input("Âge : ")
    mdp = input("Mot de passe : ")

    user = {
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "mdp": mdp
    }

    users.append(user)
    print("Utilisateur ajouté avec succès.\n")

def afficher_users():
    if not users:
        print("Aucun utilisateur enregistré.\n")
        return

    print("\n------ LISTE DES UTILISATEURS ------")
    for i, user in enumerate(users):
        print(f"{i+1} - {user['prenom']} {user['nom']} (Âge : {user['age']})")
    print("------------------------------------\n")

def modifier_user():
    afficher_users()
    if not users:
        return

    choix = input("Numéro de l'utilisateur à modifier : ")

    if not choix.isdigit() or int(choix) < 1 or int(choix) > len(users):
        print("Choix invalide.\n")
        return

    index = int(choix) - 1
    user = users[index]

    print("\nLaissez vide pour ne pas modifier.")
    nom = input(f"Nom ({user['nom']}) : ")
    prenom = input(f"Prénom ({user['prenom']}) : ")
    age = input(f"Âge ({user['age']}) : ")
    mdp = input(f"Mot de passe (****) : ")

    if nom: user['nom'] = nom
    if prenom: user['prenom'] = prenom
    if age: user['age'] = age
    if mdp: user['mdp'] = mdp

    print("Utilisateur modifié.\n")

def supprimer_user():
    afficher_users()
    if not users:
        return

    choix = input("Numéro de l'utilisateur à supprimer : ")

    if not choix.isdigit() or int(choix) < 1 or int(choix) > len(users):
        print("Choix invalide.\n")
        return

    users.pop(int(choix) - 1)
    print("Utilisateur supprimé.\n")

def connexion():
    nom = input("Nom : ")
    mdp = input("Mot de passe : ")

    for user in users:
        if user["nom"] == nom and user["mdp"] == mdp:
            print(f"✔ Connexion réussie ! Bienvenue {user['prenom']}.\n")
            return

    print("Nom ou mot de passe incorrect.\n")


def menu_users():
    while True:
        print("-------- Gestion Utilisateurs --------")
        print("1 - Ajouter un utilisateur")
        print("2 - Liste des utilisateurs")
        print("3 - Modifier un utilisateur")
        print("4 - Supprimer un utilisateur")
        print("5 - Connexion")
        print("6 - Retour menu principal")

        choix = input("Votre choix : ")

        if choix == "1":
            ajouter_user()
        elif choix == "2":
            afficher_users()
        elif choix == "3":
            modifier_user()
        elif choix == "4":
            supprimer_user()
        elif choix == "5":
            connexion()
        elif choix == "6":
            break
        else:
            print("Choix invalide.\n")

# ============================================================
#                    MODULE : Gestion Notes
# ============================================================

notes = []

def ajouter_note():
    note = input("Nouvelle note : ")

    # Vérification que c'est un nombre
    try:
        note = float(note)
    except:
        print("Merci d'entrer un nombre.\n")
        return

    notes.append(note)
    print("✔ Note ajoutée.\n")

def afficher_notes():
    if not notes:
        print("Aucune note.\n")
        return

    print("\n------ LISTE DES NOTES ------")
    for i, note in enumerate(notes):
        print(f"{i+1} - {note}")
    print("-----------------------------\n")

def modifier_note():
    afficher_notes()
    if not notes:
        return

    choix = input("Numéro de la note à modifier : ")

    if not choix.isdigit() or int(choix) < 1 or int(choix) > len(notes):
        print("Choix invalide.\n")
        return

    new = input("Nouvelle valeur : ")

    try:
        new = float(new)
    except:
        print("Merci d’entrer un nombre.\n")
        return

    notes[int(choix)-1] = new
    print("✔ Note modifiée.\n")

def supprimer_note():
    afficher_notes()
    if not notes:
        return

    choix = input("Numéro de la note à supprimer : ")

    if not choix.isdigit() or int(choix) < 1 or int(choix) > len(notes):
        print("Choix invalide.\n")
        return

    notes.pop(int(choix)-1)
    print("✔ Note supprimée.\n")

def calculer_moyenne():
    if not notes:
        print("Aucune note.\n")
        return

    moy = sum(notes) / len(notes)
    print(f"✔ Moyenne : {moy:.2f}\n")

def note_min_max():
    if not notes:
        print("Aucune note.\n")
        return

    print(f"✔ Note minimale : {min(notes)}")
    print(f"✔ Note maximale : {max(notes)}\n")

def menu_notes():
    while True:
        print("-------- Gestion Notes --------")
        print("1 - Ajouter une note")
        print("2 - Afficher les notes")
        print("3 - Modifier une note")
        print("4 - Supprimer une note")
        print("5 - Calculer la moyenne")
        print("6 - Note min / Note max")
        print("7 - Retour menu principal")

        choix = input("Votre choix : ")

        if choix == "1":
            ajouter_note()
        elif choix == "2":
            afficher_notes()
        elif choix == "3":
            modifier_note()
        elif choix == "4":
            supprimer_note()
        elif choix == "5":
            calculer_moyenne()
        elif choix == "6":
            note_min_max()
        elif choix == "7":
            break
        else:
            print("Choix invalide.\n")

# ============================================================
#                     MENU PRINCIPAL
# ============================================================

def main():
    while True:
        print("============ MENU PRINCIPAL ============")
        print("1 - Gestion utilisateurs")
        print(_"2 - Gestion notes")
        print("3 - Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            menu_users()
        elif choix == "2":
            menu_notes()
        elif choix == "3":
            print("À bientôt !")
            break
        else:
            print("Choix invalide.\n")


# ============================================================
#                    LANCEMENT PROGRAMME
# ============================================================

main()