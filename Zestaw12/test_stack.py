import pytest
from stack import Stack

class TestStack:

    @pytest.fixture
    def testStack(self):
        tStack = Stack()
        tStack.push(1)
        tStack.push(2)
        tStack.push(3)
        tStack.push(4)
        return tStack

    @pytest.fixture
    def emptyStack(self):
        return Stack()


    @pytest.fixture
    def fullStack(self):
        tStack = Stack(6)
        tStack.push(1)
        tStack.push(2)
        tStack.push(3)
        tStack.push(4)
        tStack.push(5)
        tStack.push(6)
        return tStack

    def test_init(self, testStack):
        pytest.raises(ValueError,lambda: Stack(-5))
        assert testStack.n == 4
        assert testStack.items[:testStack.n] == [1,2,3,4]
        assert testStack.size == 10

    def test_is_empty(self, emptyStack, testStack):
        assert emptyStack.is_empty() == True
        assert testStack.is_empty() == False

    def test_is_full(self, fullStack , testStack):
        assert fullStack.is_full() == True
        assert testStack.is_full() == False

    def test_push(self, fullStack, testStack):
        pytest.raises(OverflowError, lambda: fullStack.push(7))
        testStack.push(5)
        assert testStack.n == 5
        assert testStack.items[4] == 5

    def test_pop(self, emptyStack, testStack):
        pytest.raises(IndexError, lambda: emptyStack.pop())
        assert testStack.pop() == 4
        assert testStack.n == 3
        assert testStack.items[3] == None