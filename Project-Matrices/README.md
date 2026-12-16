# Opis i zawartość projektu
Katalog Project-Matrices zawiera pliki implementujące klasę Matrix tworzącą macierze gęste na bazie list Pythona.

Katalog zawiera następujące programy:

- **matrixdense.py**: Plik zawierający implementację klasy Matrix.
- **test_matrix.py**: Plik testujący wymienioną powyżej  implementację klasy.

# class Matrix(object):
## Opis klasy
Klasa Matrix implementuje macierze gęste.
## Atrybuty klasy
- **rows**: Liczba wierszów macierzy będąca dodatnią liczbą całkowitą. 
- **cols**: Liczba kolumn macierzy będąca dodatnią liczbą całkowitą. 
- **data**: Inicjalizacja macierzy zerami w postaci listy jednowymiarowej.
## Metody klasy
- **\_\_str__**: Metoda wypisująca macierz w formie listy jednowymiarowej.
- **\_\_getitem__**: Metoda służąca do odczytu elementów macierzy w formacie m[i, j]. Metoda jako indeksy macierzy przyjmuje dwuelementowe krotki składające się z liczb całkowitych oraz znajdujące się wewnątrz zakresu wierszów/kolumn macierzy.
- **\_\_setitem__**: Metoda służąca do przypisania wartości danemu indeksowi macierzy. Indeksy przyjmowane są tak samo jak w **\_\_getitem__**. Wartość przypisywana jest liczbą.
- **\_\_eq__**: Porównanie macierzy z inną macierzą. Obiekt porównywany musi być klasy Matrix. Sprawdzana jest równość ilości wierszy i kolumn obu macierzy jak i ich zawartość.
- **\_\_ne__**: Przeciwieństwo metody **\_\_eq__**, sprawdzanie nierówności macierzy. Ograniczenia te same co w **\_\_eq__**.
- **\_\_add__**: Suma macierzy $A + B = [a_{ij} + b_{ij}]$ **dla wszystkich elementów macierzy**. Obie macierze są klasy Matrix oraz muszą mieć tą samą liczbę kolumn i wierszy. 
- **\_\_iadd__**: Operator przypisania z dodawaniem A += B = $[a_{ij} + b_{ij}]$ **dla wszystkich elementów macierzy**. Obie macierze są klasy Matrix oraz muszą mieć tą samą liczbę kolumn i wierszy. Metoda dodaje wartości macierzy B do macierzy A.
- **\_\_sub__**: Różnica macierzy $A - B = [a_{ij} - b_{ij}]$ **dla wszystkich elementów macierzy**. Obie macierze są klasy Matrix oraz muszą mieć tą samą liczbę kolumn i wierszy. 
- **\_\_isub__**: Operator przypisania z odejmowaniem A -= B = $[a_{ij} - b_{ij}]$ **dla wszystkich elementów macierzy**. Obie macierze są klasy Matrix oraz muszą mieć tą samą liczbę kolumn i wierszy. Metoda odejmuje wartości macierzy B od macierzy A.
- **\_\_mul__**: Mnożenie macierzy przez skalar będący liczbą oraz przez inny obiekt klasy Matrix. Dla mnożenia przez skalar zachodzi $c \cdot A = [c \cdot a_{ij}]$ **dla wszystkich elementów macierzy**. Dla mnożenia macierzy przez macierz zachodzi: $c_{ij} = a_{i0} \cdot b_{0j} + a_{i1} \cdot b_{1j} + \ldots + a_{i,n-1} \cdot b_{n-1,j}$ **dla dowolnych i, j**.
- **\_\_rmul__**: Przypadek jeśli mnożenie macierzy przez skalar jest prawostronne: $A \cdot c$.
- **trans**: Transpozycja macierzy. Operacja $A^T = [a_{ji}]$ **dla wszystkich i, j**.
- **reshape**: Zmiana wymiarów macierzy. Ilość elementów w zmienionej wymiarowo macierzy musi być zgodna z oryginalną. Metoda przyjmuje dodatnie wiersze/kolumny macierzy zależnie od zmienionych wymiarów. 
- **tr**: Ślad macierzy. Operacja możliwa tylko dla macierzy kwadratowych. Operacja $\text{tr}\thinspace(A) = \sum_{i=0}^{n-1}a_{ii} = a_{00} + a_{11} + \ldots + a_{n-1,n-1}$ (gdzie **$n = self.rows$**).
- **det**: Wyznacznik macierzy. Operacja możliwa tylko dla macierzy kwadratowych. Operacja podzielona jest na trzy przypadki: 
    - **Macierz $1 \times 1$**: $\det(A) = a_{00}$ 
    - **Macierz $2 \times 2$**: $\det(A) = a_{00} \cdot a_{11} - a_{10} \cdot a_{01}$
    - **Macierz stopnia $n > 2$** (z rozwinięcia Laplace'a): $\det(A) = \sum_{j=0}^{n-1}(-1)^{i+j}a_{ij}M_{ij}$ (gdzie **$n = self.cols$**, $i = 0$).
- **minor**: Metoda pomocnicza. Liczy minor z macierzy w **det**. Metoda za każdym razem skreśla pierwszy wiersz macierzy
# class TestMatrix:
## Opis klasy
Klasa TestMatrix testuje zaimplementowaną klasę wraz z jej metodami.
## Opis macierzy testowych
| Metoda | Opis | Przykład |
| :---: | :---: | :---: |
| **emptyMatrix** | Zwraca macierz $1 \times 1$ | $\text{emptyMatrix} = [0]$ |
| **matrix3x3** | Zwraca macierz $3 \times 3$ | $``\text{matrix3x3} = \begin{bmatrix} 2 & 3 & 4 \\ 5 & 6 & 7 \\ 8 & 9 & 1 \end{bmatrix}``$ |
| **matrix4x4** | Zwraca macierz $4 \times 4$ | $``\text{matrix4x4} = \begin{bmatrix} 1 & 2 & 3 & 4 \\ 5 & 6 & 7 & 8 \\ 9 & 10 & 11 & 12 \\ 13 & 14 & 15 & 16 \end{bmatrix}``$ |
| **matrix5x5** | Zwraca macierz $5 \times 5$ | $``\text{matrix5x5} = \begin{bmatrix} 1 & 2 & 0 & 1 & 3 \\ 0 & 3 & 1 & 2 & 1 \\ 2 & 1 & 4 & 0 & 2 \\ 1 & 0 & 2 & 3 & 1 \\ 3 & 1 & 0 & 2 & 2 \end{bmatrix}``$ |
| **matrix2x3** | Zwraca macierz $2 \times 3$ | $``\text{matrix2x3} = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}``$ |
| **matrix3x4** | Zwraca macierz $3 \times 4$ | $``\text{matrix3x4} = \begin{bmatrix} 2 & 3 & 4 & 5 \\ 6 & 7 & 8 & 9 \\ 1 & 9 & 8 & 7 \end{bmatrix}``$ |
| **matrix4x2** | Zwraca macierz $4 \times 2$ | $``\text{matrix4x2} = \begin{bmatrix} 2 & 2 \\ 2 & 2 \\ 2 & 2 \\ 2 & 2 \end{bmatrix}``$ |
## Opis metod testowych
- **test_init**: Testuje głównie ograniczenia związane z inicjaliacją macierzy: wiesze/kolumny macierzy będące dodatnimi liczbami całkowitymi.
- **test_str**: Testuje poprawne wypisywanie macierzy w formie listy jednowymiarowej.
- **test_getitem_setitem**: Testuje poprawność ograniczeń związanych z liczbą oraz typem indeksów/przypisywanej wartości (krotka dwuelementowa składająca się z liczb całkowitych z zakresu wierszy/kolumn). Testuje poprawne przypisywanie wartości do indeksu oraz zwracanie poprawnej wartości dla danego indeksu.
- **test_eq**: Testuje poprawność obiektu ze względu na typ. Testuje równoważność macierzy ze względu na liczbę wierszów/kolumn oraz ze względu na elementy znajdujące się w macierzy.
- **test_ne**: Testy odwrotne do **test_eq**.
- **test_add**: Testuje poprawność ograniczeń związanych z sumowaniem macierzy (równość wierszy/kolumn dodawanych macierzy) jak i poprawność operacji sumy przy spełnionych warunkach.
- **test_iadd**: Testuje poprawność ograniczeń związanych z operatorem przypisania z dodawaniem (równość wierszy/kolumn odejmowanych macierzy) jak i poprawność operacji przy spełnionych warunkach.
- **test_sub**: Testuje poprawność ograniczeń związanych z odejmowaniem macierzy (równość wierszy/kolumn odejmowanych macierzy) jak i poprawność operacji przy spełnionych warunkach.
- **test_isub**: Testuje poprawność ograniczeń związanych z operatorem przypisania z odejmowaniem (równość wierszy/kolumn odejmowanych macierzy) jak i poprawność operacji różnicy przy spełnionych warunkach.
- **test_mul**: Testuje poprawność ograniczeń związanych z mnożeniem macierzy przez skalar i inną macierz (skalar jest liczbą, macierz jest klasy Matrix oraz ma tą samą liczbę rzędów co macierz mnożąca kolumn) jak i poprawność operacji mnożenia przy spełnionych warunkach.
- **test_trans**: Testuje poprawnośc operacji transpozycji.
- **test_reshape**: Testuje poprawność ograniczeń związanych z operacją zmiany wymiarów macierzy (wymiary zachowujące ilość elementów w macierzy będące dodatnimi liczbami całkowitymi) jak i poprawność operacji przy spełnionych warunkach.
- **test_tr**: Testuje poprawność ograniczeń związanych z operacją obliczania śladu macierzy (macierz jest kwadratowa) jak i poprawność operacji przy spełnionych warunkach. Sprawdza własności śladu macierzy: 

    - $\text{tr}\thinspace(A^T) = \text{tr}\thinspace(A)$
    - $\text{tr}\thinspace(r \cdot A) = r \cdot \text{tr}\thinspace(A)$
    - $\text{tr}\thinspace(A \cdot B) = \text{tr}\thinspace(B \cdot A)$

- **test_det**: Testuje poprawność ograniczeń związanych z operacją obliczania wyznacznika macierzy (macierz jest kwadratowa) jak i poprawność operacji przy spełnionych warunkach. Sprawdza własności wyznacznika macierzy:

    - $\det(A^T) = \det(A)$
    - $\det(k \cdot A) = k^n \cdot \det(A)$, gdzie $n = stopień \enspace macierzy$
    - $\det(A \cdot B) = \det(A) \cdot \det(B)$