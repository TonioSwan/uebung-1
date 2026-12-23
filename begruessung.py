# Ein kleines Programm, das nach dem Namen fragt und den Nutzer begrüßt.


def begruessung(name):
    # Baut den Begrüßungstext zusammen und gibt ihn zurück.
    return f"Hallo, {name}! Schön, dass du da bist."


def frage_namen():
    # Fragt so lange, bis ein Name eingegeben wurde.
    while True:
        # strip() entfernt Leerzeichen vor und nach dem Namen.
        name = input("Wie heißt du? ").strip()
        if name:
            return name


def main():
    # Erst den Namen fragen, dann die Begrüßung ausgeben.
    name = frage_namen()
    print(begruessung(name))


# Startet das Programm nur, wenn die Datei direkt ausgeführt wird.
if __name__ == "__main__":
    main()
