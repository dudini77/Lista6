import random
import time
import matplotlib.pyplot as plt

class BinaryHeap:
    def __init__(self):
        self.heap = []

    # Poruszanie się po drzewie 
    def _parent(self, i):
        return (i - 1) // 2

    def _left_child(self, i):
        return 2 * i + 1

    def _right_child(self, i):
        return 2 * i + 2

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    # Kopiec
    
    def insert(self, key):
        """Dodaje element i naprawia kopiec w górę."""
        self.heap.append(key)
        self._bubble_up(len(self.heap) - 1)

    def _bubble_up(self, index):
        # Dopóki nie jesteśmy korzeniem i jesteśmy mniejsi od rodzica
        while index > 0 and self.heap[index] < self.heap[self._parent(index)]:
            parent_idx = self._parent(index)
            self._swap(index, parent_idx)
            index = parent_idx

    def remove(self):
        """Usuwa i zwraca element minimalny (korzeń)."""
        if not self.heap:
            return None
        
        min_val = self.heap[0] # Zapamiętaj (korzeń)
        
        # weź ostatni element i wrzuć go na miejsce korzenia
        last_val = self.heap.pop()
        
        if self.heap: # Jeśli kopiec nie jest pusty po usunięciu
            self.heap[0] = last_val
            self.heapify(0) # Napraw kopiec w dół
            
        return min_val

    def heapify(self, index):
        """
        Naprawia własność kopca w dół 
        od podanego indeksu. Sprawdza dzieci i zamienia z mniejszym.
        """
        smallest = index
        left = self._left_child(index)
        right = self._right_child(index)
        n = len(self.heap)

        # Sprawdź, czy lewe dziecko istnieje i jest mniejsze od obecnego
        if left < n and self.heap[left] < self.heap[smallest]:
            smallest = left

        # Sprawdź, czy prawe dziecko istnieje i jest mniejsze od najmniejszego dotąd
        if right < n and self.heap[right] < self.heap[smallest]:
            smallest = right

        # Jeśli rodzic nie jest najmniejszy, zamień go z odpowiednim dzieckiem
        if smallest != index:
            self._swap(index, smallest)
            self.heapify(smallest) # Rekurencyjnie naprawiaj dalej w dół

    def display(self):
        print(f"Struktura tablicy: {self.heap}")
        #wizualizacja
        level = 0
        count = 0
        limit = 1
        print("Drzewo:")
        for x in self.heap:
            print(x, end=" ")
            count += 1
            if count == limit:
                print("") 
                level += 1
                limit *= 2
                count = 0
        print("\n" + "-"*20)
#Sortowanie

def heap_sort(lista):
    """
    Złożoność: O(n log n)
    """
    bh = BinaryHeap()
    
    # Budowanie kopca (n * log n)
    for element in lista:
        bh.insert(element)
    
    posortowana = []
    
    # Wyciąganie minimum (n * log n)
    while bh.heap:
        val = bh.remove()
        posortowana.append(val)
        
    return posortowana

print("--- TEST DZIAŁANIA KOPCA ---")
kopiec = BinaryHeap()
dane = [10, 4, 15, 2, 20, 1]
print(f"Wstawiam: {dane}")
for x in dane:
    kopiec.insert(x)

kopiec.display()

print("Sortowanie przez zdejmowanie z kopca:")
wynik = heap_sort(dane)
print(f"Wynik sortowania: {wynik}")

def measure_time():
    sizes = [100, 500, 1000, 2000, 5000, 10000, 15000, 20000]
    times = []

    print("\n--- ROZPOCZYNAM ANALIZĘ CZASOWĄ ---")
    print(f"{'Rozmiar N':<15} | {'Czas (s)':<15}")
    print("-" * 35)

    for n in sizes:
        # losowe dane
        random_list = [random.randint(0, 100000) for _ in range(n)]
        
        # czas
        start_time = time.time()
        heap_sort(random_list)
        end_time = time.time()
        
        duration = end_time - start_time
        times.append(duration)
        
        print(f"{n:<15} | {duration:.6f}")

    # 3. wykres
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, times, marker='o', linestyle='-', color='b', label='Heap Sort O(n log n)')
    plt.title('Analiza wydajności Heap Sort')
    plt.xlabel('Liczba elementów (n)')
    plt.ylabel('Czas wykonania (sekundy)')
    plt.grid(True)
    plt.legend()
    plt.show()

# Uruchomienie 
if __name__ == "__main__":
    measure_time()