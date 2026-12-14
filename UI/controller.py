import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_grafo(self, e):
        """Callback per il pulsante 'Crea Grafo'."""
        if getattr(self._model, "G", None) is None:
            return

        try:
            anno = int(self._view.txt_anno.value)
        except ValueError:
            self._view.show_alert("Inserisci un numero valido per l'anno.")
            return
        if anno < 1950 or anno > 2024:
            self._view.show_alert("Anno fuori intervallo (1950-2024).")
            return

        self._model.build_weighted_graph(anno)
        self._view.lista_visualizzazione_1.controls.clear()
        self._view.lista_visualizzazione_1.controls.append(
            ft.Text(f"Grafo calcolato: {self._model.G.number_of_nodes()} nodi, {self._model.G.number_of_edges()} archi")
        )
        min_p, max_p = self._model.get_edges_weight_min_max()
        if min_p is None:
            self._view.lista_visualizzazione_1.controls.append(ft.Text("Nessuna rotta fino all'anno indicato."))
        else:
            self._view.lista_visualizzazione_1.controls.append(ft.Text(f"Peso min: {min_p:.2f}, Peso max: {max_p:.2f}"))
        self._view.page.update()

    def handle_conta_archi(self, e):
        """Callback per il pulsante 'Conta Archi'."""
        if getattr(self._model, "G", None) is None:
            return

        try:
            soglia = float(self._view.txt_soglia.value)
        except ValueError:
            self._view.show_alert("Inserisci un numero valido per la soglia.")
            return

        min_p, max_p = self._model.get_edges_weight_min_max()
        if min_p is None:
            self._view.show_alert("Crea prima il grafo.")
            return
        if soglia < min_p or soglia > max_p:
            self._view.show_alert(f"Soglia fuori range ({min_p:.2f}-{max_p:.2f})")
            return

        minori, maggiori = self._model.count_edges_by_threshold(soglia)
        self._view.lista_visualizzazione_2.controls.clear()
        self._view.lista_visualizzazione_2.controls.append(ft.Text(f"Archi < {soglia}: {minori}, Archi > {soglia}: {maggiori}"))
        self._view.page.update()

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO

    def handle_cammino_minimo(self, e):
        # pulisco la list view
        self._view.lista_visualizzazione_3.controls.clear()

        # richiamo funzione del model passando il valore inserito nel textfield
        cammino, peso = self._model.get_cammino_minimo(self._view.txt_soglia.value)

        # clausola necessaria se utilizzato metodo nx - altrimenti superflua
        if len(cammino) >=2:
            # contatore da 0 a lunghezza del cammino -1 (per key error)
            for i in range(len(cammino)-1):
                # aggiungere alla list view nodo in posizione i, nodo in posizione successiva e peso dell'arco
                self._view.lista_visualizzazione_3.controls.append(ft.Text(f"{cammino[i]} --> {cammino[i+1]} [peso: {peso[i]:.2f}]"))
        else:
            # se la lunghezza è minore di 2, vuol dire che rimane solo un cammino banale
            self._view.alert.show_alert("Nessun cammino trovato")

        # aggiornamento di pagina
        self._view.page.update()
