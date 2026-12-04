from linked_list_io import Node, run_list, sort_chain


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def __iter__(self):
        node = self.head
        while node is not None:
            yield node.value
            node = node.next

    def node_at(self, index):
        node = self.head
        for _ in range(index):
            node = node.next
        return node

    def append(self, value):
        self.insert(self.size, value)

    def insert(self, index, value):
        if not 0 <= index <= self.size:
            raise IndexError(index)
        if index == 0:
            node = Node(value, self.head)
            self.head = node
        else:
            previous = self.tail if index == self.size else self.node_at(index - 1)
            node = Node(value, previous.next)
            previous.next = node
        if index == self.size:
            self.tail = node
        self.size += 1

    def remove(self, index):
        if not 0 <= index < self.size:
            raise IndexError(index)
        previous = self.node_at(index - 1) if index else None
        if previous is None:
            node = self.head
            self.head = node.next
        else:
            node = previous.next
            previous.next = node.next
        if node is self.tail:
            self.tail = previous
        self.size -= 1
        return node.value

    def sort(self, key=lambda value: value, reverse=False):
        self.head, self.tail = sort_chain(self.head, key, reverse)


if __name__ == "__main__":
    run_list(SinglyLinkedList())
