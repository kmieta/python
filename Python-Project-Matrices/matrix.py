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
        if self.cols != other.cols or self.rows != other.rows:
            raise ValueError("Macierze musza miec ta sama liczbe kolumn i rzedow")
        
        addedMatrices = Matrix(self.rows, self.cols)
        addedMatrices.data = [self.data[i] + other.data[i] for i in range(len(self.data))]
        return addedMatrices
        
    def __sub__(self, other): 
        if not isinstance(other, Matrix):
            raise TypeError("Obiekt musi byc macierza")
        if self.cols != other.cols or self.rows != other.rows:
            raise ValueError("Macierze musza miec ta sama liczbe kolumn i rzedow")
        
        substractedMatrices = Matrix(self.rows, self.cols)
        substractedMatrices.data = [self.data[i] - other.data[i] for i in range(len(self.data))]
        return substractedMatrices
        
    def __mul__(self, other): 
        if not isinstance(other, Matrix):
            raise TypeError("Obiekt musi byc macierza")

        if self.cols != other.rows or self.rows != other.cols:
            raise ValueError("Niewlasciwa ilosc kolumn i rzedow macierzy")

        multiplicatedMatrix = Matrix(self.rows, self.cols)
        for i in range(self.cols):
            for j in range(other.rows):
                mul = 0
                for k in range(self.cols):
                    mul += self[i,k] * other[k,j]
                multiplicatedMatrix[i,j] = mul
        return multiplicatedMatrix

    def scalar(self, num):
        scalarMatrix = Matrix(self.rows,self.cols)
        scalarMatrix.data = [num * self.data[i] for i in range(len(self.data))]
        return scalarMatrix

    def trans(self): 
        transMatrix = Matrix(self.cols, self.rows)
        for i in range(self.cols):
            for j in range(self.rows):
                transMatrix[i,j] == self[j,i]
        return transMatrix

    def reshape(self, rows, cols):
        if rows <= 0 or cols <= 0 or self.cols * self.rows != rows * cols:
            raise ValueError("Niewłasciwy wymiar macierzy")

        reshapedMatrix = Matrix(rows, cols)
        reshapedMatrix.data = [self.data[i] for i in range(len(self.data))]
        return reshapedMatrix

    def trace(self): 
        if self.cols != self.rows:
            raise ValueError("Macierz musi byc kwadratowa")
        
        traceVal = 0
        for i in range(self.cols):
            traceVal += self[i,i]
        return traceVal

    def det(self): 
        if self.cols != self.rows:
            raise ValueError("Macierz musi byc kwadratowa")

        if self.cols == 1:
            return self[0, 0]
        elif self.cols == 2:
            return self[0, 0] * self[1, 1] - self[1, 0] * self[0, 1]
        else:
            detVal = 0
            for j in range(self.cols):
                detVal += (-1)**j * self[0,j] * self.minor(0,j).det()
            return detVal

    def minor(self, skippedRow, skippedCol):
        minorMatrix = Matrix(self.rows - 1, self.cols - 1)
        mRow = 0
        for i in range(self.rows):
            if i == skippedRow:
                continue
            mCol = 0
            for j in range(self.cols):
                if j == skippedCol:
                    continue
                minorMatrix[mRow, mCol] = self[i, j]
                mCol += 1
            mRow += 1
        return minorMatrix
