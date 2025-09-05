from datetime import timedelta
class Prestito:
    persona= None
    libro= None
    data_prestito= None
    giorni_di_prestito= 0

    def __init__(self, persona, libro, data_prestito, giorni_di_prestito):
        self.persona= persona
        self.libro= libro
        self.data_prestito= data_prestito
        self.giorni_di_prestito= giorni_di_prestito

    def data_finale(self):
        return self.data_prestito + timedelta(days= self.giorni_di_prestito)

    def __str__(self):
        stringa= (f"Persona: {self.persona}, Libro: {self.libro}, Data prestito: {self.data_prestito}, "
                  f"Giorni di prestito: {self.giorni_di_prestito}")
        return stringa