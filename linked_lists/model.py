from dataclasses import dataclass
from typing import TypeVar, Union

type EmptyList = None
type Element = TypeVar('Element')


@dataclass
class NonEmptyList[Element]:
    first: Element
    tail: 'LinkedList'


type LinkedList = Union[EmptyList, NonEmptyList[Element]]
