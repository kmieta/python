import random
class RandomQueue:

    def __init__(self, size=10):   # wersja z ograniczeniem na rozmiar
        if size <= 0:
            raise ValueError("Rozmiar kolejki musi być większy od zera")
        self.n = size + 1         # faktyczny rozmiar tablicy
        self.items = self.n * [None] 
        self.head = 0           # pierwszy do pobrania 
        self.tail = 0           # pierwsze wolne

    def insert(self, item):    # wstawia element w czasie O(1)
        if self.is_full():
            raise OverflowError("Kolejka jest pełna")
        self.items[self.tail] = item
        self.tail = (self.tail + 1) % self.n

    def remove(self):    # zwraca losowy element w czasie O(1)
        if self.is_empty():
            raise IndexError("Kolejka jest pusta")

        len = (self.tail - self.head + self.n) % self.n
        randomInt = random.randint(0, len - 1)
        randomIdx = (self.head + randomInt) % self.n

        item = self.items[randomIdx]
        self.items[randomIdx] = self.items[self.head]
        self.items[self.head] = None
        self.head = (self.head + 1) % self.n

        return item

    def is_empty(self): 
        return self.head == self.tail

    def is_full(self): 
        return (self.tail + 1) % self.n == self.head
    
    def clear(self): # czyszczenie listy
        self.head = 0
        self.tail = 0
        self.items = [None] * self.n