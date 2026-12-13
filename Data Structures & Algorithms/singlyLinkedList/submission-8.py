class LinkedListNode:
    def __init__(self):
        self._val = None
        self._next = None

    def getValue(self) -> int:
        return self._val

    def setValue(self, val: int) -> None:
        self._val = val

    def setNext(self, nextNode: LinkedListNode) -> None:
        self._next = nextNode

    def getNext(self) -> LinkedListNode:
        return self._next

class LinkedList:
    
    def __init__(self):
        self._head = None
    
    def get(self, index: int) -> int:
        remain = index
        current = self._head
        while remain > 0:
            if not current:
                return -1
            current = current.getNext()
            remain = remain - 1
        if not current:
            return -1
        return current.getValue()

    def insertHead(self, val: int) -> None:
        newHead = LinkedListNode()
        newHead.setValue(val)
        newHead.setNext(self._head)
        self._head = newHead
        
    def insertTail(self, val: int) -> None:
        if not self._head:
            return self.insertHead(val)
        current = self._head
        while current.getNext():
            current = current.getNext()
        newNode = LinkedListNode()
        newNode.setValue(val)
        current.setNext(newNode)
        
    def remove(self, index: int) -> bool:
        if index == 0 and self._head:
            self._head = self._head.getNext()
            return True
        remain = index
        current = self._head
        previous = None
        while remain > 0:
            if not current:
                return False
            previous = current
            current = current.getNext()
            remain = remain - 1
        if not current:
            return False
        if previous:
            previous.setNext(current.getNext())
        return True

    def getValues(self) -> List[int]:
        current = self._head
        values = []
        while (current):
            values.append(current.getValue())
            current = current.getNext()
        return values