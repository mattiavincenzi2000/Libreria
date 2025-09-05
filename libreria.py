import prestito as pr
import datetime as dt
import libro as lb
import os
import persona as pn
class Libreria:

    items = []
    prestiti=[]
    persone= []

    def __init__(self):
        self.items= []
        self.prestiti= []
        self.persone= []
        self.carica_libri()
        self.carica_persona()
        self.carica_libri_prestito()

    def ricerca_libro(self, titolo, autore):
        for item in self.items:
            if item.titolo== titolo and item.autore== autore:
                return item
        return None

    def prendi_in_prestito(self, titolo, autore, persona, giorni):
        libro= self.ricerca_libro(titolo, autore)
        if libro is None:
            print("Il libro non è disponibile")
            return
        if libro.disponibilita <= 0:
            print("Il libro non ha disponibilità")
            return
        libro.disponibilita -= 1
        prestito= pr.Prestito(persona, libro, dt.datetime.now(), giorni)
        self.prestiti.append(prestito)
        self.libri_prestito()

    def restituzione(self, titolo, autore, numero_di_tessera):
        libro= self.ricerca_libro(titolo, autore)
        if libro is None:
            print("Il libro non è disponibile")
            return
        persona= self.ricerca_persona_per_numero_di_tessera(numero_di_tessera)
        if persona is None:
            print("La persona non è registrata")
            return
        prestito = self.ricerca_prestito(libro, persona)
        if prestito is None:
            print("Il libro non è in prestito")
            return
        print("Il libro è stato restituito")
        self.prestiti.remove(prestito)
        prestito.libro.disponibilita += 1

    def ricerca_prestito(self, libro, persona):
        for prestito in self.prestiti:
            if prestito.libro.titolo == libro.titolo and prestito.libro.autore == libro.autore:
                if prestito.persona.numero_di_tessera == persona.numero_di_tessera:
                    return prestito
        return None

    def libri_disponibili(self):
        for item in self.items:
            if item.disponibilita > 0:
                print(item)

    def libri_in_prestito(self):
        for prestito in self.prestiti:
            print(prestito)

    def aggiungi_libro(self, libro):
        self.items.append(libro)
        self.salva_libro()

    def rimuovi_libro(self, libro):
        if libro in self.items:
            self.items.remove(libro)
        if not libro in self.items:
            print("Il libro non è nella lista")

    def cambia_disponibilita(self,titolo, autore, disponibilita):
        libro= self.ricerca_libro(titolo, autore)
        if libro is None:
            print("Il libro non è disponibile")
            return
        if libro.disponibilità > 0:
            libro.disponibilita += disponibilita

    def aggiungi_lista_persona(self, persona):
        self.persone.append(persona)
        self.salva_persona()

    def ricerca_persona_per_numero_di_tessera(self, numero_di_tessera):
        for persona in self.persone:
            if persona.numero_di_tessera == numero_di_tessera:
                return persona
        return None

    def ricerca_libro_per_id(self, id_libro):
        for libro in self.items:
            if libro.id_libro == id_libro:
                return libro
        return None

    def salva_libro(self):
        try:
            file= open("../filelibro", "w", encoding="utf8")
            for libro in self.items:
                file.write(f"{libro.id_libro},{libro.titolo},{libro.autore},{libro.anno_di_pubblicazione},{libro.disponibilita} \n")
            file.close()
        except FileNotFoundError:
            print("Il file non esiste")
        except Exception as e:
            print("Errore: " + e.__str__())

    def carica_libri(self):
        self.items=[]
        if not os.path.exists("../filelibro"):
            return
        file= open("../filelibro", "r", encoding="utf8")
        for riga in file:
            try:
                elemento= riga.split(",")
                id_libro= elemento[0].strip()
                titolo= elemento[1].strip().capitalize()
                autore= elemento[2].strip().capitalize()
                anno_di_pubblicazione= int(elemento[3].strip())
                disponibilita= int(elemento[4].strip())
                libro= lb.Libro(id_libro, titolo, autore, anno_di_pubblicazione, disponibilita)
                self.items.append(libro)
            except Exception as e:
                print("Errore: "+ e.__str__())
        file.close()

    def salva_persona(self):
        try:
            file= open("../filepersone", "w", encoding="utf8")
            for persona in self.persone:
                file.write(f"{persona.nome},{persona.cognome},{persona.numero_di_tessera} \n")
            file.close()
        except FileNotFoundError:
            print("Il file non esiste")
        except Exception as e:
            print("Errore: " + e.__str__())


    def carica_persona(self):
        self.persone= []
        if not os.path.exists("../filepersone"):
            return
        file= open("../filepersone", "r", encoding="utf8")
        for riga in file:
            try:
                elemento= riga.split(",")
                nome= elemento[0].strip().capitalize()
                cognome= elemento[1].strip().capitalize()
                numero_di_tessera= int(elemento[2].strip().capitalize())
                persona= pn.Persona(nome, cognome,numero_di_tessera)
                self.persone.append(persona)
            except Exception as e:
                print("Errore: " + e.__str__())
        file.close()

    def libri_prestito(self):
        try:
            file= open("../libriinprestito", "w", encoding="utf8")
            for prestito in self.prestiti:
                file.write(f"{prestito.libro.id_libro}, ")
                file.write(f"{prestito.persona.numero_di_tessera}, ")
                file.write(f"{prestito.data_prestito.strftime("%d-%m-%Y")}, ")
                file.write(f"{prestito.giorni_di_prestito}")
            file.close()
        except FileNotFoundError:
            print("Il file non esiste")
        except Exception as e:
            print("Errore: " + e.__str__())

    def carica_libri_prestito(self):
        self.prestiti= []
        if not os.path.exists("../libriinprestito"):
            return
        file=open("../libriinprestito", "r", encoding="utf8")
        for riga in file:
            try:
                elemento= riga.split(",")
                id_libro= elemento[0].strip()
                numero_di_tessera= int(elemento[1].strip())
                data_prestito= elemento[2].strip()
                giorni_di_prestito= int(elemento[3].strip())
                libro= self.ricerca_libro_per_id(id_libro)
                if libro == None:
                    continue
                persona= self.ricerca_persona_per_numero_di_tessera(numero_di_tessera)
                if persona == None:
                    continue
                prestito= pr.Prestito(libro, persona, data_prestito, giorni_di_prestito)
                self.prestiti.append(prestito)
            except Exception as e:
                print("Errore: " + e.__str__())
        file.close()

    def __str__(self):
        stringa= ""
        for elemento in self.items:
            stringa += f"Libro: {elemento.__str__()}" + "\n"
        return stringa
