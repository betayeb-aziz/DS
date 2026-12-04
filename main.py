"""Application de gestion des tâches - Version 2.

Fonctionnalités :
  Partie 1 : Ajouter, Afficher, Rechercher, Quitter
  Partie 2 : Modifier, Supprimer, Marquer comme terminée, Sauvegarde JSON
"""

import json
import os

FICHIER = "taches.json"


# ---------------------------------------------------------------- Sauvegarde
def charger_taches():
    """Recharge les tâches depuis le fichier JSON (liste vide si absent)."""
    if not os.path.exists(FICHIER):
        return []
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("Fichier de sauvegarde illisible : démarrage avec une liste vide.")
        return []


def sauvegarder_taches(taches):
    """Enregistre les tâches dans le fichier JSON."""
    try:
        with open(FICHIER, "w", encoding="utf-8") as f:
            json.dump(taches, f, ensure_ascii=False, indent=2)
    except OSError:
        print("Impossible de sauvegarder les tâches.")


# ------------------------------------------------------------------- Outils
def etat(tache):
    return "Terminée" if tache["terminee"] else "À faire"


def lire_numero(taches, message):
    """Demande un numéro de tâche. Retourne l'indice ou None si invalide."""
    saisie = input(message).strip()
    if not saisie.isdigit():
        print("Veuillez saisir un numéro valide.")
        return None
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print(f"La tâche n°{numero} n'existe pas.")
        return None
    return numero - 1


# --------------------------------------------------------- Partie 1 (base)
def ajouter_tache(taches):
    titre = input("Titre de la nouvelle tâche : ").strip()
    if not titre:
        print("Le titre ne peut pas être vide.")
        return
    taches.append({"titre": titre, "terminee": False})
    print("Tâche ajoutée.")


def afficher_taches(taches):
    if not taches:
        print("Aucune tâche pour le moment.")
        return
    print("\n--- Liste des tâches ---")
    for i, tache in enumerate(taches, start=1):
        print(f"{i}. [{etat(tache)}] {tache['titre']}")


def rechercher_tache(taches):
    mot = input("Mot à rechercher : ").strip().lower()
    if not mot:
        print("Veuillez saisir un mot.")
        return
    trouvees = [(i, t) for i, t in enumerate(taches, start=1)
                if mot in t["titre"].lower()]
    if not trouvees:
        print("Aucune tâche trouvée.")
        return
    for i, tache in trouvees:
        print(f"{i}. [{etat(tache)}] {tache['titre']}")


# --------------------------------------------------- Partie 2 (nouveautés)
def modifier_tache(taches):
    """Choisir une tâche par son numéro et remplacer son titre."""
    if not taches:
        print("Aucune tâche à modifier.")
        return
    afficher_taches(taches)
    indice = lire_numero(taches, "Numéro de la tâche à modifier : ")
    if indice is None:
        return
    nouveau = input("Nouveau titre : ").strip()
    if not nouveau:
        print("Le titre ne peut pas être vide : modification annulée.")
        return
    taches[indice]["titre"] = nouveau
    print("Tâche modifiée.")


def supprimer_tache(taches):
    """Choisir une tâche par son numéro, confirmer, puis la retirer."""
    if not taches:
        print("Aucune tâche à supprimer.")
        return
    afficher_taches(taches)
    indice = lire_numero(taches, "Numéro de la tâche à supprimer : ")
    if indice is None:
        return
    reponse = input(f"Supprimer « {taches[indice]['titre']} » ? (o/n) : ")
    if reponse.strip().lower() in ("o", "oui"):
        taches.pop(indice)
        print("Tâche supprimée.")
    else:
        print("Suppression annulée.")


def terminer_tache(taches):
    """Marquer une tâche comme terminée."""
    if not taches:
        print("Aucune tâche à terminer.")
        return
    afficher_taches(taches)
    indice = lire_numero(taches, "Numéro de la tâche terminée : ")
    if indice is None:
        return
    if taches[indice]["terminee"]:
        print("Cette tâche est déjà terminée.")
        return
    taches[indice]["terminee"] = True
    print("Tâche marquée comme terminée.")


# --------------------------------------------------------------------- Menu
def afficher_menu():
    print("\n===== GESTION DES TÂCHES (V2) =====")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer une tâche comme terminée")
    print("7. Quitter")


def main():
    taches = charger_taches()
    actions = {
        "1": ajouter_tache,
        "2": afficher_taches,
        "3": rechercher_tache,
        "4": modifier_tache,
        "5": supprimer_tache,
        "6": terminer_tache,
    }
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "7":
            sauvegarder_taches(taches)
            print("Tâches sauvegardées. Au revoir !")
            break
        action = actions.get(choix)
        if action is None:
            print("Choix invalide, veuillez saisir un nombre de 1 à 7.")
            continue
        action(taches)
        sauvegarder_taches(taches)


if __name__ == "__main__":
    main()
print("all its good")
