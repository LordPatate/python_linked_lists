from model import Element, EmptyList, LinkedList, NonEmptyList
from basic import cons, is_empty, from_seq, to_array, with_sentinel
from searches import KeyFunc, identity


def is_sorted(l: LinkedList, key=identity):
    if is_empty(l):
        return True
    while not is_empty(l.tail) and key(l.first) <= key(l.tail.first):
        l = l.tail
    return is_empty(l.tail)


def sorted_insert(l: LinkedList, node: NonEmptyList, key: KeyFunc = identity) -> LinkedList:
    '''Insert the node in l where it belongs according to the key function.
    The list is modified in-place and is returned in case the head changed.
    '''
    k = key(node.first)
    if is_empty(l) or key(l.first) >= k:
        node.tail = l
        return node
    parent = l
    while not is_empty(parent.tail) and key(parent.tail.first) < k:
        parent = parent.tail
    node.tail = parent.tail
    parent.tail = node
    return l


def insert_sort(l: LinkedList, key: KeyFunc = identity) -> LinkedList:
    '''Sorts l in-place according to the key function.
    The list is modified in-place and is returned in case the head changed.
    '''
    new = EmptyList
    while not is_empty(l):
        head = l
        l = l.tail
        new = sorted_insert(new, head, key)
    return new


def split(l: LinkedList) -> (LinkedList, LinkedList):
    if is_empty(l):
        return EmptyList, EmptyList
    if is_empty(l.tail):
        return EmptyList, l
    left, right = l, l.tail
    l = l.tail.tail
    left.tail, right.tail = EmptyList, EmptyList
    while not is_empty(l) and not is_empty(l.tail):
        next_l = l.tail.tail
        new_left, new_right = l, l.tail
        new_left.tail, new_right.tail = left, right
        left, right = new_left, new_right
        l = next_l
    if not is_empty(l):
        l.tail = right
        right = l
    return left, right


def merge(left: LinkedList, right: LinkedList, key: KeyFunc = identity) -> LinkedList:
    if is_empty(left):
        return right
    if is_empty(right):
        return left

    def choose(left, right):
        if key(left.first) < key(right.first):    
            result = left
            left = left.tail
        else:
            result = right
            right = right.tail
        return result, left, right

    result, left, right = choose(left, right)
    end = result
    while not is_empty(left) and not is_empty(right):
        end.tail, left, right = choose(left, right)
        end = end.tail
    while not is_empty(left):
        end.tail = left
        left = left.tail
        end = end.tail
    while not is_empty(right):
        end.tail = right
        right = right.tail
        end = end.tail
    end.tail = EmptyList
    return result


def merge_sort(l: NonEmptyList, key: KeyFunc = identity) -> LinkedList:
    '''Sorts l in-place according to the key function.
    The list is modified in-place and is returned in case the head changed.
    '''
    if is_empty(l) or is_empty(l.tail):
        return l
    else:
        left, right = split(l)
        return merge(merge_sort(left, key), merge_sort(right, key), key)


# ---- Tests ----
from math import floor
from random import randint
from time import time
from sys import argv


def test_insert():
    l = from_seq('bcd')
    l = sorted_insert(l, cons('a', EmptyList))
    assert ''.join(to_array(l)) == 'abcd'
    l = sorted_insert(l, cons('e', EmptyList))
    assert ''.join(to_array(l)) == 'abcde'
    l = sorted_insert(l, cons('b', EmptyList))
    assert ''.join(to_array(l)) == 'abbcde'
    l = EmptyList
    l = sorted_insert(l, cons('a', EmptyList))
    assert ''.join(to_array(l)) == 'a'


def test_split_merge():
    l = from_seq('abcde')
    left, right = split(l)
    assert abs(len(to_array(left)) - len(to_array(right))) <= 1
    new_l = merge(left, right)
    assert len(to_array(new_l)) == len('abcde')


def timed_exec(sort, l):
    before = time()
    l = sort(l)
    after = time()
    delta_time = after - before
    ms_precision = floor(delta_time * 1000) / 1000
    print(sort.__name__, f"took {ms_precision}s")
    return l


def test_sort(sort, size):
    l = EmptyList
    tries = 0
    while tries < 5 and is_sorted(l):
        large_random_list = [randint(-99, 99) for _ in range(size)]
        l = from_seq(large_random_list)
        tries += 1
    if tries == 5:
        raise RuntimeError("Failed to generate unsorted list")
    l = timed_exec(sort, l)
    ok = is_sorted(l) and len(to_array(l)) == size
    if not ok:
        print(sort.__name__, "FAILED")
        print(to_array(l)[:10])
    return ok


def tests():
    test_insert()
    test_split_merge()
    if len(argv) >= 2:
        size = int(argv[1])
    else:
        size = 10000
    sorts = [insert_sort, merge_sort]
    successes = 0
    for sort in sorts:
        successes += test_sort(sort, size)
    print(
        "---------------------\n"
        f"Successes: {successes}, failures: {len(sorts) - successes}"
    )


if __name__ == "__main__":
    tests()
