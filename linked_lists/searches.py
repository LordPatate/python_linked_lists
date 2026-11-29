from model import Element, EmptyList, LinkedList, NonEmptyList
from basic import cons, is_empty, with_sentinel, from_seq, to_array

from enum import Enum
from collections.abc import Callable
from typing import Protocol


class SupportsEq(Protocol):
    def __eq__(self, other) -> bool: ...


class Orderable(SupportsEq):
    def __lt__(self, other) -> bool: ...
    def __le__(self, other) -> bool: ...


type OrderedKeyFunc = Callable[[Element], Orderable]
type UnorderedKeyFunc = Callable[[Element], SupportsEq]
type KeyFunc = OrderedKeyFunc | UnorderedKeyFunc


class SearchResult(int, Enum):
    CONTINUE = 0
    POSITIVE = 1
    NEGATIVE = -1


type OrderableSearchCriterion = Callable[[Orderable], SearchResult]
type SupportsEqSearchCriterion = Callable[[SupportsEq], SearchResult]
type KeySearchCriterion = Callable[[Element], SearchResult]
type SearchCriterion = (
    OrderableSearchCriterion |
    SupportsEqSearchCriterion |
    KeySearchCriterion
)


def identity(x: Element) -> Element:
    return x


def key_eq(k: SupportsEq, key: UnorderedKeyFunc) -> KeySearchCriterion:
    def _key_eq(e: Element) -> int:
        return SearchResult.POSITIVE if key(e) == k else SearchResult.CONTINUE
    
    return _key_eq


def key_eq_sorted(k: Orderable, key: OrderedKeyFunc) -> KeySearchCriterion:
    def _key_eq_s(e: Element) -> int:
        if key(e) < k:
            return SearchResult.CONTINUE
        return SearchResult.POSITIVE if key(e) == k else SearchResult.NEGATIVE
    
    return _key_eq_s


def eq(x: SupportsEq) -> SupportsEqSearchCriterion:
    return key_eq(x, identity)


def eq_sorted(x: Orderable) -> OrderableSearchCriterion:
    return key_eq_sorted(x, identity)


def search(l: LinkedList, criteria: SearchCriterion) -> LinkedList:
    '''Return the list containing to the first element for which criteria
    is positive.
    Return EmptyList if a negative criteria was found or if all are zero.
    '''
    while not is_empty(l) and criteria(l.first) == 0:
        l = l.tail
    if not is_empty(l) and criteria(l.first) == 1:
        return l
    else:
        return EmptyList


def reasonable_self_organizing_search(
    l: NonEmptyList, criteria: SearchCriterion
) -> LinkedList:
    '''Like search(l.tail, criteria), but reorders the list by moving the
    element that was found by half the distance to the front of the list.
    l should start with a 'sentinel' or 'dummy': the first element will be
    ignored. It allows in-place modification event for the first element.
    '''
    half = l
    search = l
    while not is_empty(search.tail) and criteria(search.tail.first) == 0:
        search = search.tail
        if not is_empty(search.tail) and criteria(search.tail.first) == 0:
            search = search.tail
            half = half.tail
    if not is_empty(search.tail) and criteria(search.tail.first) == 1:
        result = search.tail
        search.tail = result.tail
        result.tail = half.tail
        half.tail = result
        return result
    else:
        return EmptyList


def test_search(key: OrderedKeyFunc, expected):
    l = from_seq('abcdef')
    search_res = search(l, key)
    assert not is_empty(search_res)
    assert search_res.first == expected
    assert ''.join(to_array(l)) == 'abcdef'


def tests():
    test_search(eq('c'), 'c')
    test_search(key_eq('c', identity), 'c')
    test_search(eq_sorted('c'), 'c')
    test_search(key_eq_sorted('c', identity), 'c')
    l = with_sentinel(from_seq('abcdef'))
    search_res = reasonable_self_organizing_search(l, eq_sorted('e'))
    assert not is_empty(search_res)
    assert search_res.first == 'e'
    assert ''.join(to_array(l.tail)) == 'abecdf'
    search_res = reasonable_self_organizing_search(l, eq_sorted('e'))
    assert not is_empty(search_res)
    assert search_res.first == 'e'
    assert ''.join(to_array(l.tail)) == 'aebcdf'
    search_res = reasonable_self_organizing_search(l, eq_sorted('e'))
    assert not is_empty(search_res)
    assert search_res.first == 'e'
    assert ''.join(to_array(l.tail)) == 'eabcdf'
    search_res = reasonable_self_organizing_search(l, eq_sorted('e'))
    assert not is_empty(search_res)
    assert search_res.first == 'e'
    assert ''.join(to_array(l.tail)) == 'eabcdf'
    print('All good')

if __name__ == "__main__":
    tests()
