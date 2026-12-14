# -- CLASSE ROTTA --
# inizializzazione dataclass
# definizione metodi di stampa e rappresentazione
# definizione metodo hash per id (non serve in questo caso specifico)

from dataclasses import dataclass
from datetime import time

@dataclass
class Rotta:
    id : int
    id_magazzino1 : int
    id_magazzino2 : int
    distanza : float
    tipo_strada : str
    durata : time
    anno : int

    def __str__(self):
        return f"({self.id}) {self.id_magazzino1} --> {self.id_magazzino2} | {self.distanza} km | {self.tipo_strada}"

    def __repr__(self):
        return f"({self.id}) {self.id_magazzino1} --> {self.id_magazzino2} | {self.distanza} km | {self.tipo_strada}"

    def __hash__(self):
        return hash(self.id)