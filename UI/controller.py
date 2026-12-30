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
                d = int(self._view.txt_durata.value)  # SOLO la riga che può fallire
            except (ValueError, TypeError):
                self._view.show_alert("Inserire una durata intera in minuti")  # SOLO la gestione dell'errore
                return

            # qui d è sicuramente un numero: faccio il lavoro vero
            if not self._model.crea_grafo(d):
                self._view.show_alert("Errore di connessione al database")
                return

            self._album = None
            self._view.lista_visualizzazione_1.controls = [ft.Text(
                f"Grafo creato: {self._model.get_num_nodi()} nodi, {self._model.get_num_archi()} archi")]
            self._view.dd_album.options = [ft.dropdown.Option(key=str(a.id), text=a.title)
                                           for a in self._model.get_nodi_ordinati()]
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