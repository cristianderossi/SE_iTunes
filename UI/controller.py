import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_crea_grafo(self, e):
        """ Handler per gestire creazione del grafo """""
        # TODO

        try:



            d= self.int(self._view.txt_durata.value, "durata", minimo=1)
            if d is None:
        except (ValueError, TypeError):
                return
            # se la soglia e' in minuti e nel DB ci sono millisecondi: converti nel DAO o qui

            ok = self._model.crea_grafo(d)
        if not ok:
                self._view.show_alert("Errore di connessione al database")
                return

        risultati = self._view.lista_visualizzazione_1
        risultati.controls.clear()

        risultati.controls.append(ft.Text(
                f"Grafo creato: {self._model.get_num_nodi()} nodi, {self._model.get_num_archi()} archi"))

            # min/max pesi (se richiesti)
            # mn, mx = self._model.peso_min_max()
            # risultati.controls.append(ft.Text(f"Peso minimo: {mn}, peso massimo: {mx}"))


            # abilita i controlli che "si attivano solo dopo la creazione del grafo"

            self._view.update()















    def get_selected_album(self, e):
        """ Handler per gestire la selezione dell'album dal dropdown """""
        # TODO

    def handle_analisi_comp(self, e):
        """ Handler per gestire l'analisi della componente connessa """""
        # TODO

    def handle_get_set_album(self, e):
        """ Handler per gestire il problema ricorsivo di ricerca del set di album """""
        # TODO