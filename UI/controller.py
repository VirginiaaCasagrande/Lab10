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

        try:
            threshold = float(self._view.importo_medio_minimo.value)
        except ValueError:
            self._view.show_alert(f'Inserire un importo numerico')
            return

        if threshold < 0:
            self._view.show_alert(f'L\'importo non può essere negativo')
            return

        self._model.costruisci_grafo(threshold)

        self._view.lista_visualizzazione.controls.clear()

        numero_nodi = self._model.get_num_nodes()
        numero_archi = self._model.get_num_edges()
        collegamenti = self._model.get_all_edges()

        self._view.lista_visualizzazione.controls.append(ft.Text(f'Numero di Filiali: {numero_nodi}'))
        self._view.lista_visualizzazione.controls.append(ft.Text(f'Numero di Collegamenti: {numero_archi}'))
        for i, c in enumerate(collegamenti, start = 1):
            self._view.lista_visualizzazione.controls.append(ft.Text(f'{i}) [{c.filiale_origine} --> {c.filiale_destinazione}] -- Importo medio per bonifico: € {c.importo:.2f}'))

        self._view.update()


