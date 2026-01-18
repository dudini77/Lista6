class Wezel:
    """Pojedynczy element drzewa """
    def __init__(self, klucz):
        self.klucz = klucz
        self.lewe = None   # Lewe dziecko (mniejsze)
        self.prawe = None  # Prawe dziecko (większe lub równe)

class BinarySearchTree:
    """Zarządca drzewa """
    def __init__(self):
        self.korzen = None

    # 1. INSERT (Wstawianie - Duplikaty na Prawo)
    def insert(self, klucz):
        self.korzen = self._wstaw(self.korzen, klucz)

    def _wstaw(self, wezel, klucz):
        if wezel is None:
            return Wezel(klucz)
        
        # Mniejsze w lewo
        if klucz < wezel.klucz:
            wezel.lewe = self._wstaw(wezel.lewe, klucz)
        # Większe/ równe w prawo 
        else:
            wezel.prawe = self._wstaw(wezel.prawe, klucz)
        
        return wezel

  #wyszukiwanie
    def search(self, klucz):
        return self._szukaj(self.korzen, klucz)

    def _szukaj(self, wezel, klucz):
        if wezel is None:
            return False
        if wezel.klucz == klucz:
            return True
        
        if klucz < wezel.klucz:
            return self._szukaj(wezel.lewe, klucz)
        else:
            return self._szukaj(wezel.prawe, klucz)

    # usuwanie
    def delete(self, klucz):
        self.korzen = self._usun(self.korzen, klucz)

    def _usun(self, wezel, klucz):
        if wezel is None:
            return None

        # Szukanie węzła
        if klucz < wezel.klucz:
            wezel.lewe = self._usun(wezel.lewe, klucz)
        elif klucz > wezel.klucz:
            wezel.prawe = self._usun(wezel.prawe, klucz)
        else:
            # Znaleziono węzeł do usunięcia
            
            # Przypadek 1: Brak dzieci lub jedno dziecko
            if wezel.lewe is None:
                return wezel.prawe
            if wezel.prawe is None:
                return wezel.lewe
            
            # Przypadek 2: Dwoje dzieci
            # Szukamy następnika (najmniejszy w prawym poddrzewie)
            temp = wezel.prawe
            while temp.lewe is not None:
                temp = temp.lewe
            
            # Kopiujemy wartość następnika
            wezel.klucz = temp.klucz
            # Usuwamy starego następnika
            wezel.prawe = self._usun(wezel.prawe, temp.klucz)

        return wezel

    def display(self):
        if self.korzen is None:
            print("(Drzewo jest puste)")
            return
            
        lines, *_ = self._display_aux(self.korzen)
        for line in lines:
            print(line)

    def _display_aux(self, wezel):
        """Silnik do rysowania drzewa."""
        if wezel is None:
            return [], 0, 0, 0

        label = str(wezel.klucz)
        
        lewe_linie, lewe_szer, lewe_wys, lewe_srodek = self._display_aux(wezel.lewe)
        prawe_linie, prawe_szer, prawe_wys, prawe_srodek = self._display_aux(wezel.prawe)

        srodek = max(lewe_srodek + lewe_szer - lewe_srodek, prawe_srodek, len(label))
        pos_label = lewe_szer + 1 if lewe_szer > 0 else 0

        if lewe_szer == 0 and prawe_szer == 0:
            return [label], len(label), 1, len(label) // 2

        margines = 1 if lewe_szer == 0 or prawe_szer == 0 else 3
        nowa_szer = lewe_szer + margines + prawe_szer
        
        wciecie_label = lewe_szer + (margines // 2) - (len(label) // 2)
        if wciecie_label < 0: wciecie_label = 0
        
        linia_liczby = " " * wciecie_label + label
        linia_liczby += " " * (nowa_szer - len(linia_liczby))

        linia_laczniki = ""
        if lewe_szer > 0:
            offset = lewe_srodek
            linia_laczniki += " " * (offset + 1) + "/" + " " * (lewe_szer - offset - 2 + (margines//2))
        else:
            linia_laczniki += " " * wciecie_label
        
        if prawe_szer > 0:
            linia_laczniki += "\\" + " " * prawe_srodek
        linia_laczniki += " " * (nowa_szer - len(linia_laczniki))

        wynikowe_linie = [linia_liczby, linia_laczniki]
        
        max_wys = max(lewe_wys, prawe_wys)
        for i in range(max_wys):
            l_linia = lewe_linie[i] if i < lewe_wys else " " * lewe_szer
            p_linia = prawe_linie[i] if i < prawe_wys else " " * prawe_szer
            wynikowe_linie.append(l_linia + " " * margines + p_linia)

        return wynikowe_linie, len(wynikowe_linie[0]), len(wynikowe_linie), len(label)//2



bst = BinarySearchTree()

dane = [30, 40, 24, 58, 48, 26, 11, 13]

print("--- BUDOWANIE DRZEWA ---")
for x in dane:
    bst.insert(x)

bst.display()

print("\n--- TEST DUPLIKATÓW (Dodaję drugie 30) ---")
bst.insert(30) 
bst.display()

print("\n--- TEST WYSZUKIWANIA ---")
print(f"Szukam 13: {bst.search(13)}")
print(f"Szukam 99: {bst.search(99)}")

print("\n--- TEST USUWANIA ---")
bst.delete(24)

bst.display()