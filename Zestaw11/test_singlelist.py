import pytest
from node import Node
from singlelist import SingleList

class TestSingleList:

    @pytest.fixture
    def list1234(self):
        list1234 = SingleList()
        list1234.insert_tail(Node(11))
        list1234.insert_tail(Node(22))
        list1234.insert_tail(Node(33))
        list1234.insert_tail(Node(44))
        return list1234
    
    @pytest.fixture
    def list123(self):
        notEmptyList = SingleList()
        notEmptyList.insert_tail(Node(1))
        notEmptyList.insert_tail(Node(2))
        notEmptyList.insert_tail(Node(3))
        return notEmptyList

    @pytest.fixture
    def list5678(self):
        list5678 = SingleList()
        list5678.insert_tail(Node(55))
        list5678.insert_tail(Node(66))
        list5678.insert_tail(Node(77))
        list5678.insert_tail(Node(88))
        return list5678

    def test_iter(self, list1234):
        assert list(list1234) == [11, 22, 33, 44]
        assert list(list1234) == [11, 22, 33, 44]


    def test_is_empty(self, list123):
        emptyList = SingleList()
        assert emptyList.is_empty() == True
        assert list123.is_empty() == False

    def test_count(self, list123):
        emptyList = SingleList()
        assert emptyList.count() == 0
        assert list123.count() == 3

    def test_insert_head(self, list123):
        list123.insert_head(Node(4))
        assert list123.head == Node(4) 

    def test_insert_tail(self , list123):
 
        list123.insert_tail(Node(4))
        list123.insert_tail(Node(13))
        assert (list123.tail == Node(4)) == False 
        assert list123.tail == Node(13)

    def test_remove_head(self, list123):
        emptyList = SingleList()
        pytest.raises(ValueError, lambda: emptyList.remove_head())
        removedHead = list123.remove_head()
        assert removedHead == Node(1)
        assert list123.head == Node(2)

    def test_remove_tail(self, list123):
        emptyList = SingleList()
        pytest.raises(ValueError, lambda: emptyList.remove_tail())
        removedTail = list123.remove_tail()
        assert removedTail == Node(3)
        assert list123.tail == Node(2)

    def test_join(self, list1234, list5678):
        falseList = 3
        pytest.raises(ValueError, lambda: list1234.join(falseList))

        emptyList = SingleList()
        assert list1234.join(emptyList) == list1234
        emptyList.join(list1234)
        assert emptyList.head == Node(11)
        assert emptyList.tail == Node(44)
        assert list1234.is_empty() == True

        list1234.join(emptyList)
        assert emptyList.is_empty() == True
        list1234.join(list5678)
        assert list1234.head == Node(11)
        assert list1234.tail == Node(88)
        assert list5678.is_empty() == True

    def test_clear(self, list1234):
        list1234.clear()
        assert list1234.is_empty() == True
        assert list1234.count() == 0
        