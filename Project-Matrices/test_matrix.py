import pytest
from matrixdense import Matrix

class TestMatrix: 

    @pytest.fixture
    def emptyMatrix(self):
        return Matrix()


    @pytest.fixture
    def matrix3x3(self):
        sqMatrix = Matrix(3, 3)
        sqMatrix.data = list(range(2, 10)) + [1]
        return sqMatrix


    @pytest.fixture
    def matrix4x4(self):
        sqMatrix = Matrix(4, 4)
        sqMatrix.data = list(range(1, 17))
        return sqMatrix


    @pytest.fixture
    def matrix5x5(self):
        sqMatrix = Matrix(5, 5)
        sqMatrix.data = [
        1, 2, 0, 1, 3,
        0, 3, 1, 2, 1,
        2, 1, 4, 0, 2,
        1, 0, 2, 3, 1,
        3, 1, 0, 2, 2,
        ]
        return sqMatrix


    @pytest.fixture
    def matrix2x3(self):
        tMatrix = Matrix(2, 3)
        tMatrix.data = [1, 2, 3, 4, 5, 6]
        return tMatrix


    @pytest.fixture
    def matrix3x4(self):
        tMatrix = Matrix(3, 4)
        tMatrix.data = list(range(2, 10)) + [1] + list(range(9, 6, -1))
        return tMatrix


    @pytest.fixture
    def matrix4x2(self):
        tMatrix = Matrix(4, 2)
        tMatrix.data = [2] * 8
        return tMatrix


    def test_init(self, emptyMatrix):
        pytest.raises(TypeError, lambda: Matrix(0.5, 4))
        pytest.raises(TypeError, lambda: Matrix(3, 1.75))
        pytest.raises(ValueError, lambda: Matrix(-1, 2))
        pytest.raises(ValueError, lambda: Matrix(2, 0))

        assert emptyMatrix.rows == 1 and emptyMatrix.cols == 1
        assert emptyMatrix.data == [0]


    def test_str(self, matrix2x3):
        assert str(matrix2x3) == "[1, 2, 3, 4, 5, 6]"


    def test_getitem_setitem(self, matrix2x3):
        pytest.raises(IndexError, lambda: matrix2x3[0])
        pytest.raises(IndexError, lambda: matrix2x3[0, 1, 1])
        pytest.raises(IndexError, lambda: matrix2x3[2, 3])
        pytest.raises(IndexError, lambda: matrix2x3[1, 4])
        pytest.raises(IndexError, lambda: matrix2x3[1, -5])
        pytest.raises(TypeError, lambda: matrix2x3[0, 1.5])
        with pytest.raises(IndexError): matrix2x3[1, 4] = 14
        with pytest.raises(IndexError): matrix2x3[1, -5] = 14
        with pytest.raises(IndexError): matrix2x3[0, 1, 1] = 14
        with pytest.raises(IndexError): matrix2x3[0] = 14
        with pytest.raises(TypeError): matrix2x3[0, 1.5] = 14
        with pytest.raises(TypeError): matrix2x3[1, 2] = 'abc'

        assert matrix2x3[0, 0] == 1
        assert matrix2x3[1, 2] == 6

        matrix2x3[1, 0] = 44
        assert matrix2x3[1, 0] == 44
        assert matrix2x3.data == [1, 2, 3, 44, 5, 6]


    def test_eq(self, matrix4x2, matrix3x3): 
        pytest.raises(TypeError, lambda: matrix3x3 == 3)
        assert matrix4x2 == matrix4x2
        assert not matrix4x2 == matrix3x3

        copy4x2 = Matrix(4, 2)
        copy4x2.data = matrix4x2.data.copy()
        assert matrix4x2 == copy4x2

        dim4x2 = Matrix(4, 2)
        assert not matrix4x2 == dim4x2

        reshaped4x2 = matrix4x2.reshape(2, 4)
        assert matrix4x2 == reshaped4x2


    def test_ne(self, matrix4x2, matrix3x3): 
        pytest.raises(TypeError, lambda: matrix3x3 != 3)
        assert not matrix4x2 != matrix4x2
        assert  matrix4x2 != matrix3x3

        copy4x2 = Matrix(4, 2)
        copy4x2.data = matrix4x2.data.copy()
        assert not matrix4x2 != copy4x2

        dim4x2 = Matrix(4, 2)
        assert matrix4x2 != dim4x2

        reshaped4x2 = matrix4x2.reshape(2, 4)
        assert not matrix4x2 != reshaped4x2
        

    def test_add(self, matrix4x2, matrix3x3): 
        pytest.raises(TypeError, lambda: matrix3x3 + 3)
        pytest.raises(ValueError, lambda: matrix4x2 + matrix3x3)

        addMatrix = Matrix(4, 2)
        addMatrix.data = [4] * 8
        assert matrix4x2 + matrix4x2 == addMatrix

        add3x3 = Matrix(3, 3)
        add3x3.data = list(range(4, 20, 2)) + [2]
        assert matrix3x3 + matrix3x3 == add3x3


    def test_sub(self, matrix4x2, matrix3x3): 
        pytest.raises(TypeError, lambda: matrix3x3 - 3)
        pytest.raises(ValueError, lambda: matrix4x2 - matrix3x3)

        assert matrix4x2 - matrix4x2 == Matrix(4, 2)
        assert matrix3x3 - matrix3x3 == Matrix(3, 3)
        assert (matrix3x3 + matrix3x3) - matrix3x3 == matrix3x3


    def test_mul(self, matrix4x4, matrix3x4, matrix4x2): 
        pytest.raises(TypeError, lambda: 'a' * matrix4x2)
        pytest.raises(TypeError, lambda: matrix4x2 * 'a')
        pytest.raises(ValueError, lambda: matrix4x2 * matrix3x4)

        matrix10 = Matrix(4, 2)
        matrix10.data = [10] * 8
        assert 5 * matrix4x2 == matrix10
        assert matrix4x2 * 5 == matrix10

        matrix54 = Matrix(4, 2)
        matrix54.data = [5.4] * 8
        assert 2.7 * matrix4x2 == matrix54
        assert matrix4x2 * 2.7 == matrix54

        matrix3x2 = Matrix(3, 2)
        matrix3x2.data = [28, 28, 60, 60, 50, 50]
        assert matrix3x4 * matrix4x2 == matrix3x2

        mul4x4 = Matrix(4, 4)
        mul4x4.data = [90, 100, 110, 120, 202, 228, 254, 280, 314, 356, 398, 440, 426, 484, 542, 600]
        assert matrix4x4 * matrix4x4 == mul4x4


    def test_trans(self, matrix2x3):
        tpMatrix = Matrix(3, 2)
        tpMatrix.data = [1, 4, 2, 5, 3, 6]
        assert tpMatrix.trans() == matrix2x3


    def test_reshape(self, matrix3x4):
        pytest.raises(TypeError, lambda: matrix3x4.reshape(0.5, 24))
        pytest.raises(ValueError, lambda: matrix3x4.reshape(2, 5))
        pytest.raises(ValueError, lambda: matrix3x4.reshape(0, 12))
        pytest.raises(ValueError, lambda: matrix3x4.reshape(-3, -4))

        matrix3x4.reshape(2, 6)
        assert matrix3x4.rows == 2 and matrix3x4.cols == 6
        matrix3x4.reshape(3, 4)
        assert matrix3x4.rows == 3 and matrix3x4.cols == 4
        matrix3x4.reshape(4, 3)
        assert matrix3x4.rows == 4 and matrix3x4.cols == 3
        


    def test_tr(self, matrix3x4, matrix3x3, matrix4x4): 
        pytest.raises(ValueError, lambda: matrix3x4.tr())

        assert matrix3x3.tr() == 9
        assert matrix4x4.tr() == 34

        assert matrix3x3.trans().tr() == matrix3x3.tr()
        assert (2 * matrix3x3).tr() == 2 * matrix3x3.tr() 
        assert (matrix3x4 * matrix3x4.trans()).tr() == (matrix3x4.trans() * matrix3x4).tr()


    def test_det(self, matrix3x4, matrix3x3, matrix4x4, matrix5x5): 
        pytest.raises(ValueError, lambda: matrix3x4.det())

        matrix1x1 = Matrix(1, 1)
        matrix1x1.data = [-6]
        assert matrix1x1.det() == -6

        matrix2x2 = Matrix(2, 2)
        matrix2x2.data = [6, 5, 5, 3]
        assert matrix2x2.det() == -7
    
        assert matrix3x3.det() == 27
        assert matrix4x4.det() == 0
        assert matrix5x5.det() == -226

        assert matrix3x3.trans().det() == matrix3x3.det()
        assert (2 * matrix3x3).det() == (2 ** 3) * matrix3x3.det()
        assert (matrix3x3 * matrix3x3).det() == matrix3x3.det() ** 2


    def test_iadd(self, matrix4x2, matrix3x3): 
        with pytest.raises(TypeError): matrix3x3 += 3
        with pytest.raises(ValueError): matrix4x2 += matrix3x3

        addMatrix = Matrix(4, 2)
        addMatrix.data = [4] * 8
        matrix4x2 += matrix4x2
        assert matrix4x2 == addMatrix

        add3x3 = Matrix(3, 3)
        add3x3.data = list(range(4, 20, 2)) + [2]
        matrix3x3 += matrix3x3
        assert matrix3x3 == add3x3


    def test_isub(self, matrix4x2, matrix3x3): 
        with pytest.raises(TypeError): matrix3x3 -= 3
        with pytest.raises(ValueError): matrix4x2 -= matrix3x3

        matrix4x2 -= matrix4x2
        assert matrix4x2 == Matrix(4, 2)
        matrix3x3 -= matrix3x3
        assert matrix3x3 == Matrix(3, 3)