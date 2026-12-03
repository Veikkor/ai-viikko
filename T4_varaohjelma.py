TIEDOSTO = "tehtavat.txt"


def lue_tehtavat():
    try:
        with open(TIEDOSTO, encoding="utf-8") as f:
            return [rivi.strip() for rivi in f if rivi.strip()]
    except FileNotFoundError:
        return []


def tallenna_tehtavat(tehtavat):
    with open(TIEDOSTO, "w", encoding="utf-8") as f:
        for t in tehtavat:
            f.write(t + "\n")


def tulosta(tehtavat):
    if not tehtavat:
        print("Ei tehtäviä.")
    for numero, t in enumerate(tehtavat, start=1):
        print(numero, t)


def main():
    tehtavat = lue_tehtavat()
    while True:
        print()
        print("1) Näytä  2) Lisää  3) Poista tehtävä numeron mukaan  4) Merkitse tehdyksi  0) Lopeta")
        valinta = input("Valinta: ")
        if valinta == "1":
            tulosta(tehtavat)
        elif valinta == "2":
            uusi = input("Uusi tehtävä: ").strip()
            if uusi:
                tehtavat.append(uusi)
                tallenna_tehtavat(tehtavat)
        elif valinta == "3":
            tulosta(tehtavat)
            try:
                numero = int(input("Poistettavan tehtävän numero: "))
                if 1 <= numero <= len(tehtavat):
                    tehtavat.pop(numero - 1)
                    tallenna_tehtavat(tehtavat)
                else:
                    print("Virheellinen tehtävänumero.")
            except ValueError:
                print("Anna tehtävänumero numerona.")
        elif valinta == "4":
            tulosta(tehtavat)
            try:
                numero = int(input("Tehdyksi merkittävän tehtävän numero: "))
                if 1 <= numero <= len(tehtavat):
                    if not tehtavat[numero - 1].startswith("[x] "):
                        tehtavat[numero - 1] = "[x] " + tehtavat[numero - 1]
                        tallenna_tehtavat(tehtavat)
                else:
                    print("Virheellinen tehtävänumero.")
            except ValueError:
                print("Anna tehtävänumero numerona.")
        elif valinta == "0":
            break
        else:
            print("Tuntematon valinta.")


main()
