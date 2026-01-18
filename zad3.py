class LimitedBinaryHeap:
    def __init__(self, capacity):
        self.heap = []
        self.capacity = capacity # Maksymalna liczba elementów

    # METODY POMOCNICZE 
    def _parent(self, i): return (i - 1) // 2
    def _left_child(self, i): return 2 * i + 1
    def _right_child(self, i): return 2 * i + 2
    def _swap(self, i, j): self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def insert(self, key):
        """
        Działanie
        1. Jeśli jest miejsce, to dodaj normalnie.
        2. Jeśli pełno, to sprawdź czy nowy element jest większy niż najsłabszy w kopcu.
        """
        # Sytuacja 1: Kopiec nie jest pełny
        if len(self.heap) < self.capacity:
            self.heap.append(key)
            self._bubble_up(len(self.heap) - 1)
        
        # Sytuacja 2: Kopiec jest pełny (mamy już n elementów)
        else:
            # Sprawdzamy korzeń 
            minimum = self.heap[0]
            
            if key > minimum:
                # Nowy element jest większy niż najmniejszy.
                self.heap[0] = key
                self.heapify(0) # Naprawiamy kopiec w dół, żeby znaleźć nowe minimum
            else:
                # Nowy element jest za mały, żeby wejść do Top N, więc pass.
                pass

    def _bubble_up(self, index):
        while index > 0 and self.heap[index] < self.heap[self._parent(index)]:
            parent_idx = self._parent(index)
            self._swap(index, parent_idx)
            index = parent_idx

    def heapify(self, index):
        smallest = index
        left = self._left_child(index)
        right = self._right_child(index)
        n = len(self.heap)

        if left < n and self.heap[left] < self.heap[smallest]:
            smallest = left
        if right < n and self.heap[right] < self.heap[smallest]:
            smallest = right

        if smallest != index:
            self._swap(index, smallest)
            self.heapify(smallest)

    def display(self):
        print(f"Top {self.capacity} elementów (aktualnie w kopcu): {self.heap}")
        print(f"Posortowane: {sorted(self.heap, reverse=True)}")

n = 3
top_heap = LimitedBinaryHeap(n)

strumien_danych = [10, 5, 20, 100, 3, 50, 7, 200]

print(f"Pojemność kopca: {n}")
print(f"Napływające dane: {strumien_danych}\n")

for x in strumien_danych:
    print(f"--> Próbuję dodać: {x}")
    top_heap.insert(x)
    print(f"    Stan kopca (MinHeap): {top_heap.heap}")

print("-" * 30)
top_heap.display()