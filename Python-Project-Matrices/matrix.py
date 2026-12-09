class Matrix(object):

    def __init__(self, rows=1, cols=1):
        if rows <= 0 or cols <= 0:
            raise ValueError("Wymiary nie mogą byc nieujemnie")
        self.rows = rows
        self.cols = cols
        self.data = [0] * rows * cols

    def __str__(self):
        return str(self.data)
    
    def __getitem__(self, pair):   # odczyt m[i, j]
        i, j = pair
        return self.data[i * self.cols + j]
    
    def __setitem__(self, pair, value):   # m[i, j] = value
        i, j = pair
        self.data[i * self.cols + j] = value

    def __eq__(self, other): 
        if not isinstance(other, Matrix):
            raise TypeError("Obiekt musi byc macierza")
        if self.rows == other.rows and self.cols == other.cols and self.data == other.data:
            return True
        else: 
            return False

    def __ne__(self, other): 
        if not isinstance(other, Matrix):
            raise TypeError("Obiekt musi byc macierza")
        return not self == other

    def __add__(self, other): 
        if not isinstance(other, Matrix):
            raise TypeError("Obiekt musi byc macierza")

    def __sub__(self, other): 
        if not isinstance(other, Matrix):
            raise TypeError("Obiekt musi byc macierza")

    def __mul__(self, other): 
        if not isinstance(other, Matrix):
            raise TypeError("Obiekt musi byc macierza")

    def trans(self): pass

    def reshape(self, rows, cols):
        if rows <= 0 or cols <= 0 or self.cols * self.rows != rows * cols:
            raise ValueError("Niewłasciwy wymiar macierzy")

    def trace(self): 
        if self.cols != self.rows:
            raise ValueError("Macierz musi byc kwadratowa")

    def det(self): 
        if self.cols != self.rows:
            raise ValueError("Macierz musi byc kwadratowa")