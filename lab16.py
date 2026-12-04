from linked_list_io import run_list, sort_chain


class Node:
    def __init__(self, value, previous=None, next_node=None):
        self.value = value
        self.previous = previous
        self.next = next_node


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def __iter__(self):
        node = self.head
        while node is not None:
            yield node.value
            node = node.next

    def __reversed__(self):
        node = self.tail
        while node is not None:
            yield node.value
            node = node.previous

    def node_at(self, index):
        if index < self.size // 2:
            node = self.head
            for _ in range(index):
                node = node.next
        else:
            node = self.tail
            for _ in range(self.size - 1 - index):
                node = node.previous
        return node

    def append(self, value):
        self.insert(self.size, value)

    def insert(self, index, value):
        if not 0 <= index <= self.size:
            raise IndexError(index)
        following = self.node_at(index) if index < self.size else None
        previous = self.tail if following is None else following.previous
        node = Node(value, previous, following)
        if previous is None:
            self.head = node
        else:
            previous.next = node
        if following is None:
            self.tail = node
        else:
            following.previous = node
        self.size += 1

    def remove(self, index):
        if not 0 <= index < self.size:
            raise IndexError(index)
        node = self.node_at(index)
        if node.previous is None:
            self.head = node.next
        else:
            node.previous.next = node.next
        if node.next is None:
            self.tail = node.previous
        else:
            node.next.previous = node.previous
        self.size -= 1
        return node.value

    def sort(self, key=lambda value: value, reverse=False):
        self.head, self.tail = sort_chain(self.head, key, reverse)
        previous = None
        node = self.head
        while node is not None:
            node.previous = previous
            previous = node
            node = node.next


if __name__ == "__main__":
    run_list(DoublyLinkedList())
