#näyttää ostoslistalta
#voi lisätä tuotteen
#voi poistaa tuotteen
#voi merkata määrän
i = 0
ostokset = [ { "Nimi": "Leipä", "Määrä": 2},
             { "Nimi": "Voi", "Määrä": 1} ]
while i == 0:
    print("Ostoslista")
    print("1. Näytä ostoslista")
    print("2. Lisää tuote")
    print("3. Poista tuote")
    valinta = input("Valitse toiminto: ")
    if valinta == "1":
        for ostos in ostokset:
            print(ostos["Nimi"] + " " + str(ostos["Määrä"]))
            i += 1
    elif valinta == "2":
        nimi = input("Lisää tuote: ")
        määrä = int(input("Lisää määrä: "))
        tuote = {"Nimi": nimi, "Määrä": määrä}
        ostokset.append(tuote)
        print("Tuote lisätty")
    elif valinta == "3":
        indeksi = None
        nimi = input("Anna poistettavan tuotteen nimi: ")
        for tuote in enumerate(ostokset):
            if tuote[1]["Nimi"] == nimi:
                indeksi = tuote[0]
        if indeksi != None:
            ostokset.pop(indeksi)
        else:
            print("Tuotetta ei löytynyt")
    else:
        print("Ei sopiva toiminto")