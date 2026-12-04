from services import statistiques


def main() -> None:
    resultat = statistiques()
    print(f"Effectif : {resultat['effectif']}")
    print(f"Moyenne : {resultat['moyenne']}")
    print("Classement :")
    for ligne in resultat["classement"]:
        print(f"- {ligne['nom']} : {ligne['note']}/20")


if __name__ == "__main__":
    main()
