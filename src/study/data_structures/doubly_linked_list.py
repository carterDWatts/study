from __future__ import annotations


class Node:
    def __init__(self, value, prev: Node | None = None, next: Node | None = None):
        self.value = value
        self.prev = prev
        self.next = next

    def __repr__(self):
        return str(self.value)


class DoublyLinkedList:
    def __init__(self):
        self.sentinel = Node("Sentinel-Node")
        self.sentinel.next = self.sentinel
        self.sentinel.prev = self.sentinel
        self.len = 0

    def __str__(self):
        values = []
        cur_node = self.sentinel
        for i in range(self.len):
            cur_node = cur_node.next
            values.append(cur_node)
        return str(values)

    def __repr__(self):
        values = []
        cur_node = self.sentinel
        for i in range(self.len + 1):
            values.append(cur_node)
            cur_node = cur_node.next
        return str(values)

    def __iter__(self):
        cur_node = self.sentinel
        for i in range(self.len):
            cur_node = cur_node.next
            yield cur_node.value

    def __reversed__(self):
        cur_node = self.sentinel
        for i in range(self.len):
            cur_node = cur_node.prev
            yield cur_node.value

    def __len__(self):
        return self.len

    def get_head(self):
        return self.sentinel.next.value

    def get_tail(self):
        return self.sentinel.prev.value

    def get_at(self, index):

        if index >= self.len or index < 0:
            raise IndexError()

        cur_node = self.sentinel
        for i in range(index + 1):
            cur_node = cur_node.next

        return cur_node.value

    def insert_head(self, value):
        self.insert_at(0, value)

    def insert_tail(self, value):
        new_node = Node(value, self.sentinel.prev, self.sentinel)
        self.sentinel.prev.next = new_node
        self.sentinel.prev = new_node
        self.len += 1

    def insert_at(self, index, value):

        if index > self.len or index < 0:
            raise IndexError()

        self.len += 1

        cur_node = self.sentinel
        for i in range(index):
            cur_node = cur_node.next

        new_node = Node(value, cur_node, cur_node.next)
        cur_node.next.prev = new_node
        cur_node.next = new_node

    def delete_head(self):

        if self.len == 0:
            raise IndexError()

        self.sentinel.next.next.prev = self.sentinel
        self.sentinel.next = self.sentinel.next.next
        self.len -= 1

    def delete_tail(self):

        if self.len == 0:
            raise IndexError()

        self.sentinel.prev.prev.next = self.sentinel
        self.sentinel.prev = self.sentinel.prev.prev
        self.len -= 1

    def delete_at(self, index):

        if self.len <= index or index < 0:
            raise IndexError()

        self.len -= 1

        cur_node = self.sentinel
        for i in range(index + 1):
            cur_node = cur_node.next

        cur_node.prev.next = cur_node.next
        cur_node.next.prev = cur_node.prev

    def delete_value(self, value):
        cur_node = self.sentinel
        for i in range(self.len):
            cur_node = cur_node.next
            if cur_node.value == value:
                cur_node.prev.next = cur_node.next
                cur_node.next.prev = cur_node.prev
                self.len -= 1
                return

    def contains(self, value):

        cur_node = self.sentinel
        for i in range(self.len):
            cur_node = cur_node.next
            if cur_node.value == value:
                return i
        return -1
