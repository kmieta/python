# Opis i zawartość projektu
Katalog Project-Matrices zawiera pliki implementujące klasę Matrix tworzącą macierze gęste na bazie list Pythona.

Katalog zawiera następujące programy:

- **matrixdese.py**: Plik zawierający implementację klasy Matrix
- **test_matrix.py**: Plik testujący wymienioną powyżej  implementację klasy

# class Matrix(object):
## Opis klasy
Klasa Matrix implementuje macierze gęste.
## Atrybuty klasy
- **rows** = liczba rzędów macierzy będąca dodatnią liczbą całkowitą 
- **cols** = liczba kolumn macierzy będąca dodatnią liczbą całkowitą 
- **data** = inicjalizacja macierzy zerami w postaci listy jednowymiarowej
## Metody klasy
- **\_\_str__**: Metoda wypisująca macierz w formie listy jednowymiarowej
- **\_\_repr__**: Metoda wypisująca macierz w formacie służącym do obsługi błędów
- **\_\_getitem__**: Metoda służąca do odczytu elementów macierzy w formacie m[i, j]. Metoda jako indeksy macierzy przyjmuje dwuelementowe krotki składające się z liczb całkowitych oraz znajdujące się wewnątrz zakresu rzędów/kolumn macierzy
- **\_\_setitem__**: Metoda służąca do przypisania wartości danemu indeksowi macierzy. Indeksy przyjmowane są tak samo jak w **\_\_getitem__**. Wartość przypisywana jest liczbą
