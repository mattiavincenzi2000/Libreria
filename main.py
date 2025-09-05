import libro as lb
import persona as pn
import libreria as lib
def aggiungi_libro(libreria):
    try:
        id_libro= input("Id libro: ")
        titolo= input("Titolo: ")
        autore= input("Autore: ")
        anno_di_pubblicazione= int(input("Anno di pubblicazione: "))
        disponibilita = int(input("Numero di copie disponibili: "))
        libro= lb.Libro(id_libro, titolo, autore, anno_di_pubblicazione, disponibilita)
        libreria.aggiungi_libro(libro)
    except Exception as e:
        print("Error: "+ e.__str__())

def aggiungi_persona(libreria):
    try:
        nome = input("Nome: ")
        cognome = input("Cognome: ")
        numero_di_tessera = int(input("Numero di tessera: "))
        persona = pn.Persona(nome, cognome, numero_di_tessera)
        libreria.aggiungi_lista_persona(persona)
    except Exception as e:
        print("Errore: " + e.__str__())

def rimuovi_libro(libreria):
    try:
        id_libro= int(input("Id libro: "))
        titolo = input("Titolo: ")
        autore = input("Autore: ")
        anno_di_pubblicazione = int(input("Anno di pubblicazione: "))
        disponibilita = int(input("Numero di copie disponibili: "))
        libro = lb.Libro(id_libro, titolo, autore, anno_di_pubblicazione, disponibilita)
        libreria.rimuovi_libro(libro)
    except Exception as e:
        print("Errore: " + e.__str__())

def cerca_libro(libreria):
    try:
        titolo = input("Titolo: ")
        autore = input("Autore: ")
        libro = libreria.ricerca_libro(titolo, autore)
        if libro is True:
            print(f"Libro Trovato, titolo: {libro.titolo}, autore: {libro.autore}")
        else:
            print("Libro non trovato")
    except Exception as e:
        print("Errore: "+ e.__str__())

def richiedi_un_prestito(libreria):
    try:
        titolo = input("Titolo: ")
        autore = input("Autore: ")
        nome = input("Nome: ")
        cognome = input("Cognome: ")
        numero_di_tessera = int(input("Numero di tessera: "))
        giorni = int(input("Giorni di prestito: "))
        persona = pn.Persona(nome, cognome, numero_di_tessera)
        libreria.prendi_in_prestito(titolo, autore, persona, giorni)
    except Exception as e:
        print("Errore: " + e.__str__())

def restituzione_libro(libreria):
    try:
        titolo = input("Titolo: ")
        autore = input("Autore: ")
        tessera= int(input("Numero di tessera: "))
        libreria.restituzione(titolo, autore, tessera)
    except Exception as e:
        print("Errore: " + e.__str__())

def libri_disponibili(libreria):
    libreria.libri_disponibili()

def libri_in_prestito(libreria):
    libreria.libri_in_prestito()

libreria= lib.Libreria()
while True:
    print("1. Aggiungi libro")
    print("2. Aggiungi persona")
    print("3. Rimuovi libro")
    print("4. Cerca libro")
    print("5. Richiedi un prestito")
    print("6. restituisci un libro")
    print("7. Mostra libri disponibili")
    print("8. Mostra libri in prestito")
    print("9. Esci")
    azione= input("Dimmi un numero tra 1 e 9")

    if azione == "1":
        aggiungi_libro(libreria)
    elif azione == "2":
        aggiungi_persona(libreria)
    elif azione == "3":
        rimuovi_libro(libreria)
    elif azione == "4":
        cerca_libro(libreria)
    elif azione == "5":
        richiedi_un_prestito(libreria)
    elif azione == "6":
        restituzione_libro(libreria)
    elif azione == "7":
        libri_disponibili(libreria)
    elif azione == "8":
        libri_in_prestito(libreria)
    elif azione == "9":
        break
    else:
        print("L'azione non è disponibile")
