import datetime as dt
from datetime import timedelta
import os

class Libro:
    titolo= ""
    autore= ""
    anno_di_pubblicazione= 0
    disponibilita= 0
    id_libro= 0


    def __init__(self, id_libro, titolo, autore, anno_di_pubblicazione, disponibilita):
        self.id_libro = id_libro
        self.titolo= titolo
        self.autore= autore
        self.anno_di_pubblicazione= anno_di_pubblicazione
        self.disponibilita= disponibilita

    def __str__(self):
        stringa= (f"Titolo: {self.titolo}, Autore: {self.autore}, Anno di pubblicazione: {self.anno_di_pubblicazione}, "
                  f"Disponibilità: {self.disponibilita}, Id libro: {self.id_libro}")
        return  stringa