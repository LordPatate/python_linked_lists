from model import Element, EmptyList, LinkedList, NonEmptyList

from collections.abc import Sequence


def cons(e: Element, l: LinkedList) -> LinkedList:
    return NonEmptyList(e, l)


def is_empty(l: LinkedList) -> bool:
    return l == EmptyList


def with_sentinel(l: LinkedList) -> LinkedList:
    return cons(None, l)


def to_array(l: LinkedList) -> list:
    array = []
    while not is_empty(l):
        array.append(l.first)
        l = l.tail
    return array


def from_seq(seq: Sequence) -> LinkedList:
    n = len(seq)
    i = n
    l = EmptyList
    while i > 0:
        l = cons(seq[i - 1], l)
        i -= 1
    return l


def tests():
    assert not is_empty(cons(None, EmptyList))
    l = EmptyList
    assert is_empty(l)
    for i in range(5):
        new_l = cons(i, l)
        assert not is_empty(new_l)
        assert new_l.first == i
        assert new_l.tail == l
        l = new_l
    assert to_array(l) == [4, 3, 2, 1, 0]
    assert to_array(from_seq(list(range(5)))) == list(range(5))
    s = with_sentinel(l)
    assert s.tail == l
    print("All good")


if __name__ == "__main__":
    tests()
