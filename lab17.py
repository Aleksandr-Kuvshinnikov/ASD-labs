from linked_list_io import Node, run_list, sort_chain


class CircularLinkedList:
    def __init__(self):
        self.tail = None
        self.size = 0

    def __iter__(self):
        if self.tail is not None:
            node = self.tail.next
            for _ in range(self.size):
                yield node.value
                node = node.next

    def append(self, value):
        self.insert(self.size, value)

    def node_before(self, index):
        previous = self.tail
        for _ in range(index):
            previous = previous.next
        return previous

    def insert(self, index, value):
        if not 0 <= index <= self.size:
            raise IndexError(index)
        if self.tail is None:
            node = Node(value)
            node.next = node
        else:
            previous = self.tail if index == self.size else self.node_before(index)
            node = Node(value, previous.next)
            previous.next = node
        if index == self.size:
            self.tail = node
        self.size += 1

    def remove(self, index):
        if not 0 <= index < self.size:
            raise IndexError(index)
        previous = self.node_before(index)
        node = previous.next
        previous.next = node.next
        if self.size == 1:
            self.tail = None
        elif node is self.tail:
            self.tail = previous
        self.size -= 1
        return node.value

    def sort(self, key=lambda value: value, reverse=False):
        if self.tail is not None:
            head = self.tail.next
            self.tail.next = None
            head, self.tail = sort_chain(head, key, reverse)
            self.tail.next = head


if __name__ == "__main__":
    run_list(CircularLinkedList())
