from __future__ import annotations


class SinglyLinkedList:
    class Node:
        def __init__(self, value, next: SinglyLinkedList.Node | None = None):
            self.value = value
            self.next = next

        def __repr__(self):
            return f"Node({self.value})"

    def __init__(self):
        self.head = None
        self.len = 0

    def insert_front(self, value):
        self.insert_at(0, value)

    def insert_back(self, value):
        self.insert_at(self.len, value)

    def insert_at(self, index, value):

        if index > self.len or index < 0:
            raise IndexError("Index", index, "out of bounds for list len", self.len)

        self.len += 1

        if index == 0:
            new_node = SinglyLinkedList.Node(value, self.head)
            self.head = new_node
            return

        cur_node = self.head
        parent_node = None
        i = 0
        while i < index:
            parent_node = cur_node
            cur_node = cur_node.next
            i += 1
        new_node = SinglyLinkedList.Node(value, cur_node)
        parent_node.next = new_node

    def delete_front(self):
        self.delete_at(0)

    def delete_back(self):
        self.delete_at(self.len - 1)

    def delete_at(self, index):

        if index >= self.len or index < 0:
            raise IndexError("Index", index, "out of bounds for list len", self.len)

        self.len -= 1

        if index == 0:
            self.head = self.head.next
            return

        cur_node = self.head
        i = 1
        while i < index:
            cur_node = cur_node.next
            i += 1
        cur_node.next = None if cur_node.next is None else cur_node.next.next

    def delete_value(self, value):
        self.delete_at(self.contains(value))

    def get_at(self, index):

        if index >= self.len or index < 0:
            raise IndexError()

        cur_node = self.head
        i = 0
        while i < index:
            cur_node = cur_node.next
            i += 1
        return cur_node.value

    def contains(self, value):

        cur_node = self.head
        i = 0
        while i < self.len:
            if cur_node.value == value:
                return i
            cur_node = cur_node.next
            i += 1

        return -1

    def is_empty(self):
        return not self.len > 0

    def __len__(self):
        return self.len

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.value
            current = current.next

    def __repr__(self):
        vals = "".join(str(v) for v in self)
        return f"SinglyLinkedList({vals}, len={self.len})"
