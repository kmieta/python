import pytest
from matrix import Matrix

class TestMatrix: 

    @pytest.fixture
    def emptyMatrix(self):
        return Matrix()

    @pytest.fixture
    def squareMatrix(self):
        sqMatrix = Matrix(3,3)
        sqMatrix.data = list(range(2, 10)) + [1]
        return sqMatrix

    @pytest.fixture
    def testMatrix(self):
        tMatrix = Matrix(3,4)
        tMatrix.data = list(range(2, 10)) + [1] + list(range(9, 6, -1))
        return tMatrix

    def test_init(self): pass

    def test_eq(self): pass

    def test_ne(self): pass

    def test_add(self): pass

    def test_sub(self): pass

    def test_mul(self): pass

    def test_scalar(self): pass

    def test_trans(self): pass

    def test_reshape(self): pass

    def test_trace(self): pass

    def test_det(self): pass