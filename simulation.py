from production_line import ProductionLine

class PharmaLine(ProductionLine):
    def load(self, db_path: str) -> None:
        #load() lehnt eine ungültige Linie mit einer Ausnahme ab, die von ValueError erbt und in der Meldung die betroffene Station nennt. 
        #Ungültig ist:
        #eine station_id kommt mehrfach vor oder ein type ist unbekannt
        #Positionen sind doppelt vergeben oder nicht lückenlos von 1 bis n
        #weniger als zwei Stationen sind verbaut
        #Position 1 ist keine Presse oder die letzte Position kein Palettierer
        #Presse oder Palettierer stehen mitten in der Linie
        #eine verbaute Station hinter der Presse hat keine Pufferkapazität von mindestens 1

        pass

    def step(self) -> None:
        
        #Der Takt wird um 1 erhöht.
        #Alle Aufträge mit arrival_tick <= tick werden offen.
        #Die Stationen werden von der letzten zur ersten abgearbeitet. 
        #Jede Station führt nacheinander drei Schritte aus: arbeiten, abgeben, aufnehmen.
        #Aus der Reihenfolge in Punkt 3 folgt: 
        #Ein Gebinde rückt je Takt höchstens eine Station weiter, und ein frei gewordener Pufferplatz kann im selben Takt von der Vorgängerstation genutzt werden.
        pass

    def snapshot(self) -> dict:
        #snapshot dict
        #check https://mrp123.github.io/MCI-MECH-B-3-PRO2-ADS-ILV/lectures/15_Abschlussprojekt/0_abschlussprojekt.html for structure

        return {}

    def kpis(self) -> dict:
        #Schlüssel 	Typ 	Berechnung
        #tick 	int 	aktueller Takt
        #finished_orders 	int 	Anzahl der Aufträge mit finish_tick
        #tardiness_total 	int 	Summe über alle fertigen Aufträge von max(0, finish_tick - due_tick)
        #mean_lead_time 	float 	Mittelwert von finish_tick - start_tick über alle fertigen Gebinde; 0.0, wenn noch keines fertig ist
        #utilization 	dict 	je verbauter Station: Takte, in denen bearbeitet wurde, geteilt durch tick; 0.0 bei Takt 0
        #cleaning_ticks 	int 	Summe der Takte, in denen irgendeine Station gereinigt hat

        #Als bearbeiteter Takt zählt jeder Takt, in dem die Restzeit einer Bearbeitung heruntergezählt wurde. 
        # Takte im Zustand CLEANING, BLOCKED und WAITING zählen nicht.
        return {}

    def save_results(self, result_path: str) -> None:
        # Gespeichert wird nur das Ergebnis, nicht der Laufzeitzustand. 
        # save_results(result_path) schreibt eine eigene TinyDB-Datei und ersetzt dabei frühere Inhalte dieser Datei.
        pass