import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO
        self._model.G.clear()
        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.update()
        importo = self._view.importo_medio_minimo.value
        if not(importo.isdigit() or importo.isdecimal()): raise RuntimeError("Importo inserito non valido")
        self._model.costruisci_grafo(float(importo))
        self._view.lista_visualizzazione.controls = [
            ft.Text(f"Numero di Filiali: {self._model.get_num_nodes()}"),
            ft.Text(f"Numero di Collegamenti: {self._model.get_num_edges()}")
            ]
        for connection in self._model.get_all_edges():
            self._view.lista_visualizzazione.controls.append(ft.Text(connection))
        self._view.lista_visualizzazione.update()
        print(self._model.get_all_edges())