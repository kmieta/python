import pytest
from randomqueue import RandomQueue

class TestRandomQueue:

    @pytest.fixture
    def testQueue(self):
        tQueue = RandomQueue()
        tQueue.insert(3)
        tQueue.insert(7)
        tQueue.insert(13)
        tQueue.insert(9)
        tQueue.insert(28)
        return tQueue

    @pytest.fixture
    def emptyQueue(self):
        return RandomQueue()

    @pytest.fixture
    def fullQueue(self):
        fQueue = RandomQueue(4)
        fQueue.insert(31)
        fQueue.insert(6)
        fQueue.insert(13)
        fQueue.insert(9)
        return fQueue

    def test_init(self, testQueue):
        pytest.raises(ValueError, lambda: RandomQueue(-5))
        assert testQueue.n == 11
        assert testQueue.items == [3, 7, 13, 9, 28] + 6 * [None]

    def test_insert(self, fullQueue, testQueue):
        pytest.raises(OverflowError, lambda: fullQueue.insert(1))
        testQueue.insert(15)
        assert testQueue.items[testQueue.tail - 1] == 15

    def test_remove(self, emptyQueue, testQueue):
        pytest.raises(IndexError, lambda: emptyQueue.remove())

        items = [3, 7, 13, 9, 28]
        removed = testQueue.remove()
        assert removed in items
        assert removed not in testQueue.items
        assert not testQueue.is_empty()

        all_removed = [removed]
        while not testQueue.is_empty():
            all_removed.append(testQueue.remove())

        assert testQueue.is_empty()
        assert sorted(all_removed) == sorted(items)

    def test_is_empty(self, emptyQueue, testQueue):
        assert emptyQueue.is_empty() == True
        assert testQueue.is_empty() == False

    def test_is_full(self, fullQueue, testQueue):
        assert fullQueue.is_full() == True
        assert testQueue.is_full() == False

    def test_clear(self, testQueue):
        testQueue.clear()
        assert testQueue.head == 0
        assert testQueue.tail == 0
        assert testQueue.items == [None] * testQueue.n