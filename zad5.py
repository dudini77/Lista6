class Wezel:
    def __init__(self, klucz):
        self.klucz = klucz
        self.lewe = None
        self.prawe = None

class BinarySearchTree:
    def __init__(self):
        self.korzen = None

    def insert(self, klucz):
        self.korzen = self._wstaw(self.korzen, klucz)

    def _wstaw(self, wezel, klucz):
        if wezel is None:
            return Wezel(klucz)
        if klucz < wezel.klucz:
            wezel.lewe = self._wstaw(wezel.lewe, klucz)
        else:
            wezel.prawe = self._wstaw(wezel.prawe, klucz)
        return wezel

    def display(self):
        lines, *_ = self._display_aux(self.korzen)
        for line in lines:
            print(line)

    def _display_aux(self, wezel):
        """
        Zwraca listę linii, szerokość, wysokość i środek obecnego rysunku.
        """
        # 1. Puste drzewo
        if wezel is None:
            return [], 0, 0, 0

        # 2. Pobierz tekst obecnego węzła
        label = str(wezel.klucz)

        # 3. Rekurencja dla dzieci
        lewe_linie, lewe_szer, lewe_wys, lewe_srodek = self._display_aux(wezel.lewe)
        prawe_linie, prawe_szer, prawe_wys, prawe_srodek = self._display_aux(wezel.prawe)

        # 4. Obliczenia środka obecnego węzła
        srodek = max(lewe_srodek + lewe_szer - lewe_srodek, prawe_srodek, len(label))
        
        # 5. Budowanie pierwszej linii (sama liczba)
        pos_label = lewe_szer + 1 if lewe_szer > 0 else 0
        if prawe_szer > 0: 
            # korekta jeśli prawe drzewo jest szersze
            pass 

        # łączenie
        # Jeśli nie ma dzieci, to zwróć etykietę
        if lewe_szer == 0 and prawe_szer == 0:
            return [label], len(label), 1, len(label) // 2

        # 6. odstępy
        # Ustalenie marginesów między lewym a prawym dzieckiem
        margines = 1 if lewe_szer == 0 or prawe_szer == 0 else 3 # odstęp między gałęziami

        # Całkowita szerokość nowego bloku
        nowa_szer = lewe_szer + margines + prawe_szer
        
        # Pozycja korzenia w nowym bloku (nad odstępem)
        if lewe_szer > 0:
            korzen_srodek = lewe_szer + 1
        else:
            korzen_srodek = 0 if prawe_szer == 0 else -1 # fallback
        
        # Poprawka na długość etykiety (żeby była wycentrowana)
        wciecie_label = lewe_szer + (margines // 2) - (len(label) // 2)
        if wciecie_label < 0: wciecie_label = 0
        
        # Budowanie linii z liczbą
        linia_liczby = " " * wciecie_label + label
        padding_prawa = " " * (nowa_szer - len(linia_liczby))
        linia_liczby += padding_prawa

        # Budowanie linii łączników ("/" i "\")
        linia_laczniki = ""
        # Lewy łącznik
        if lewe_szer > 0:
            offset = lewe_srodek
            linia_laczniki += " " * (offset + 1) + "/" + " " * (lewe_szer - offset - 2 + (margines//2))
        else:
            linia_laczniki += " " * wciecie_label
        
        # Prawy łącznik
        if prawe_szer > 0:
            linia_laczniki += "\\" + " " * prawe_srodek
        
        # Wypełnienie do końca linii
        linia_laczniki += " " * (nowa_szer - len(linia_laczniki))

        # Łączenie linii dzieci
        wynikowe_linie = [linia_liczby, linia_laczniki]
        
        # Dopasowanie wysokości
        max_wys = max(lewe_wys, prawe_wys)
        for i in range(max_wys):
            l_linia = lewe_linie[i] if i < lewe_wys else " " * lewe_szer
            p_linia = prawe_linie[i] if i < prawe_wys else " " * prawe_szer
            wynikowe_linie.append(l_linia + " " * margines + p_linia)

        return wynikowe_linie, len(wynikowe_linie[0]), len(wynikowe_linie), len(label)//2


bst = BinarySearchTree()
klucze = [30, 40, 24, 58, 48, 26, 11, 13]

print("WIZUALIZACJA BUDOWANIA DRZEWA")
print("=============================")

for i, k in enumerate(klucze):
    print(f"Wstawiam {k}")
    bst.insert(k)
    bst.display()
    print("-" * 40)