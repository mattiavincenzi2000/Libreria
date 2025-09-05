class Persona:
    nome = ""
    cognome= ""
    numero_di_tessera= 0

    def __init__(self, nome, cognome, numero_di_tessera):
        self.nome= nome
        self.cognome= cognome
        self.numero_di_tessera= numero_di_tessera

    def __str__(self):
        stringa= f"Nome: {self.nome}, Cognome: {self.cognome}, Numero di tessera: {self.numero_di_tessera}"
        return stringa