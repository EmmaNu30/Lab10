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
        valore_testo = self._view.importo_medio_minimo.value
        if valore_testo is None or valore_testo.strip() == "":
            self._view.show_alert("Inserire un valore numerico per l'importo medio minimo.")
            return

        valore_pulito = valore_testo.strip().replace(",", ".")
        try:
            soglia = float(valore_pulito)
        except ValueError:
            self._view.show_alert("Valore non valido: inserire un numero.")
            return

        self._model.costruisci_grafo(soglia)

        num_nodi = self._model.get_num_nodes()
        num_archi = self._model.get_num_edges()
        archi = self._model.get_all_edges()

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di filiali (nodi): {num_nodi}"))
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di collegamenti (archi): {num_archi}"))

        if len(archi) == 0:
            self._view.lista_visualizzazione.controls.append(ft.Text(f"Nessun collegamento con importo medio >= {soglia:.2f} €."))
        else:
            for f1, f2, peso in archi:
                self._view.lista_visualizzazione.controls.append(ft.Text(f"• {f1} <-> {f2} | Importo medio: {peso:.2f} €"))

        self._view.update()
