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
        if not self._view.importo_medio_minimo.value:
            self._view.show_alert(f"Inserire un importo")
            self._view.update()
            return

        soglia = float(self._view.importo_medio_minimo.value)
        self._model.costruisci_grafo(soglia)

        numero_nodi = self._model.get_num_nodes()
        numero_archi = self._model.get_num_edges()
        archi = self._model.get_all_edges()

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di Filiali: {numero_nodi}"))
        self._view.lista_visualizzazione.controls.append((ft.Text(f"Numero di Collegamenti: {numero_archi}")))

        contatore = 0
        for u, v, peso in archi:
            if peso >= soglia:
                contatore += 1
                self._view.lista_visualizzazione.controls.append(ft.Text(f"{contatore}) Filiale di {u.citta} ({u.provincia}) --> Filiale di {v.citta} ({v.provincia}) -- Importo medio per bonifico: € {peso:.2f}"))