from typing import List, Optional


class LinkedListNode:
    def __init__(
        self, val: int, next_node: Optional["LinkedListNode"] = None
    ) -> None:
        self.val = val
        self.next = next_node


class LinkedList:
    def __init__(self) -> None:
        self._head: Optional[LinkedListNode] = None
        self._tail: Optional[LinkedListNode] = None

    def get(self, index: int) -> int:
        if index < 0:
            return -1

        current = self._head
        for _ in range(index):
            if current is None:
                return -1
            current = current.next
        return current.val if current else -1

    def insertHead(self, val: int) -> None:
        self._head = LinkedListNode(val, self._head)
        if self._tail is None:
            self._tail = self._head

    def insertTail(self, val: int) -> None:
        node = LinkedListNode(val)
        if self._tail is None:
            self._head = self._tail = node
        else:
            self._tail.next = node
            self._tail = node

    def remove(self, index: int) -> bool:
        if index < 0 or self._head is None:
            return False
        if index == 0:
            self._head = self._head.next
            if self._head is None:
                self._tail = None
            return True

        previous = self._head
        for _ in range(index - 1):
            if previous.next is None:
                return False
            previous = previous.next

        removed = previous.next
        if removed is None:
            return False
        previous.next = removed.next
        if removed is self._tail:
            self._tail = previous
        return True

    def getValues(self) -> List[int]:
        values = []
        current = self._head
        while current is not None:
            values.append(current.val)
            current = current.next
        return values