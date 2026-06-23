import unittest
from study.data_structures.singly_linked_list import SinglyLinkedList


class SinglyLinkedListTest(unittest.TestCase):
    def test_put_and_get(self):
        list = SinglyLinkedList()
        list.insert_front(5)
        idx = list.contains(5)
        self.assertEqual(list.get_at(idx), 5)

    def test_put_and_get_complex(self):
        list = SinglyLinkedList()
        list.insert_front(0)
        list.insert_at(1, 1)
        list.insert_back(2)

        self.assertEqual(list.get_at(0), 0)
        self.assertEqual(list.get_at(1), 1)
        self.assertEqual(list.get_at(2), 2)

    def test_delete_at(self):
        list = SinglyLinkedList()
        list.insert_front(0)
        list.insert_at(1, 1)
        list.insert_at(2, 2)

        list.delete_at(1)

        self.assertEqual(list.get_at(0), 0)
        self.assertEqual(list.get_at(1), 2)
        self.assertEqual(list.contains(1), -1)
        self.assertEqual(len(list), 2)

    def test_contains(self):
        list = SinglyLinkedList()
        list.insert_at(0, 0)
        list.insert_at(1, 1)

        self.assertEqual(list.contains(0), 0)
        self.assertEqual(list.contains(1), 1)

    def test_empty(self):
        list = SinglyLinkedList()
        list.insert_at(0, 0)
        self.assertEqual(list.is_empty(), False)

        list.delete_at(0)
        self.assertEqual(list.is_empty(), True)

    def test_len(self):
        list = SinglyLinkedList()
        self.assertEqual(len(list), 0)
        list.insert_at(0, 0)
        self.assertEqual(len(list), 1)
        list.delete_at(0)
        self.assertEqual(len(list), 0)

    # ==================================================================
    # Added coverage by Claude
    # ==================================================================

    def test_delete_front_removes_head(self):
        # guards head removal: front delete must drop the first element and reindex
        list = SinglyLinkedList()
        list.insert_back(0)
        list.insert_back(1)
        list.insert_back(2)

        list.delete_front()

        self.assertEqual(list.get_at(0), 1)
        self.assertEqual(list.get_at(1), 2)
        self.assertEqual(len(list), 2)
        self.assertEqual(list.contains(0), -1)

    def test_delete_back_removes_tail(self):
        # guards the singly-list tail special case: the last node must unlink cleanly
        list = SinglyLinkedList()
        list.insert_back(0)
        list.insert_back(1)
        list.insert_back(2)

        list.delete_back()

        self.assertEqual(list.get_at(0), 0)
        self.assertEqual(list.get_at(1), 1)
        self.assertEqual(len(list), 2)
        self.assertEqual(list.contains(2), -1)

    def test_delete_back_then_insert_back(self):
        # guards a dangling tail: after removing the last node the new tail must still append
        list = SinglyLinkedList()
        list.insert_back(0)
        list.insert_back(1)

        list.delete_back()
        list.insert_back(9)

        self.assertEqual(list.get_at(0), 0)
        self.assertEqual(list.get_at(1), 9)
        self.assertEqual(len(list), 2)

    def test_insert_front_reverses_order(self):
        # guards head rewiring: repeated front inserts must stack in reverse order
        list = SinglyLinkedList()
        list.insert_front(0)
        list.insert_front(1)
        list.insert_front(2)

        self.assertEqual(list.get_at(0), 2)
        self.assertEqual(list.get_at(1), 1)
        self.assertEqual(list.get_at(2), 0)
        self.assertEqual(len(list), 3)

    def test_insert_back_preserves_order(self):
        # guards tail append: repeated back inserts must preserve insertion order
        list = SinglyLinkedList()
        for v in range(5):
            list.insert_back(v)

        for i in range(5):
            self.assertEqual(list.get_at(i), i)
        self.assertEqual(len(list), 5)

    def test_delete_value_removes_element(self):
        # guards value-based delete: removes the matching element and shrinks the list
        list = SinglyLinkedList()
        list.insert_back(10)
        list.insert_back(20)
        list.insert_back(30)

        list.delete_value(20)

        self.assertEqual(list.contains(20), -1)
        self.assertEqual(list.get_at(0), 10)
        self.assertEqual(list.get_at(1), 30)
        self.assertEqual(len(list), 2)

    def test_iteration_yields_values_in_order(self):
        # guards traversal + termination: iteration visits every value once, in order
        list = SinglyLinkedList()
        for v in [1, 2, 3]:
            list.insert_back(v)

        self.assertEqual([v for v in list], [1, 2, 3])

    def test_iteration_empty(self):
        # guards empty traversal: iterating an empty list yields nothing
        list = SinglyLinkedList()
        self.assertEqual([v for v in list], [])

    def test_contains_absent_returns_negative(self):
        # guards search miss: an absent value reports -1, including on an empty list
        empty = SinglyLinkedList()
        self.assertEqual(empty.contains(7), -1)

        list = SinglyLinkedList()
        list.insert_back(1)
        list.insert_back(2)
        self.assertEqual(list.contains(99), -1)

    def test_get_at_out_of_bounds_raises(self):
        # guards read bounds: indices outside 0..len-1 must raise, not wrap or crash
        list = SinglyLinkedList()
        list.insert_back(0)

        with self.assertRaises(IndexError):
            list.get_at(1)
        with self.assertRaises(IndexError):
            list.get_at(-1)

    def test_insert_at_out_of_bounds_raises(self):
        # guards insert bounds: an index past the append slot or negative must raise
        list = SinglyLinkedList()
        list.insert_back(0)

        with self.assertRaises(IndexError):
            list.insert_at(5, 1)
        with self.assertRaises(IndexError):
            list.insert_at(-1, 1)

    def test_delete_at_out_of_bounds_raises(self):
        # guards delete bounds + empty guard: out-of-range or empty deletes must raise
        empty = SinglyLinkedList()
        with self.assertRaises(IndexError):
            empty.delete_at(0)

        list = SinglyLinkedList()
        list.insert_back(0)
        with self.assertRaises(IndexError):
            list.delete_at(1)
        with self.assertRaises(IndexError):
            list.delete_at(-1)

    def test_single_element_lifecycle(self):
        # guards head reset: emptying then reusing must behave like a fresh list
        list = SinglyLinkedList()
        list.insert_front(42)
        self.assertEqual(len(list), 1)

        list.delete_front()
        self.assertEqual(len(list), 0)
        self.assertEqual(list.is_empty(), True)

        list.insert_front(7)
        self.assertEqual(list.get_at(0), 7)
        self.assertEqual(len(list), 1)

    def test_duplicate_values(self):
        # guards duplicate handling: contains finds the first index; delete_value removes one
        list = SinglyLinkedList()
        list.insert_back(5)
        list.insert_back(5)
        list.insert_back(6)

        self.assertEqual(list.contains(5), 0)

        list.delete_value(5)
        self.assertEqual(len(list), 2)
        self.assertEqual(list.contains(5), 0)  # one copy remains

    def test_repr_is_string(self):
        # guards the repr contract: __repr__ must return a str reflecting length
        list = SinglyLinkedList()
        list.insert_back(1)
        list.insert_back(2)

        r = repr(list)
        self.assertIsInstance(r, str)
        self.assertIn("len=2", r)

    def test_insert_at_end_appends(self):
        # guards the append slot: insert_at(len, x) fills the final gap, like insert_back
        list = SinglyLinkedList()
        list.insert_back(0)
        list.insert_back(1)

        list.insert_at(2, 2)  # index == len

        self.assertEqual([v for v in list], [0, 1, 2])
        self.assertEqual(len(list), 3)

    def test_insert_at_middle_shifts(self):
        # guards middle-link rewiring: an interior insert shifts the tail without losing nodes
        list = SinglyLinkedList()
        list.insert_back(0)
        list.insert_back(1)
        list.insert_back(2)

        list.insert_at(1, 99)

        self.assertEqual([v for v in list], [0, 99, 1, 2])
        self.assertEqual(len(list), 4)

    def test_drain_from_front(self):
        # guards repeated head removal: emptying front-first leaves a clean, reusable list
        list = SinglyLinkedList()
        for v in range(4):
            list.insert_back(v)

        for _ in range(4):
            list.delete_front()

        self.assertEqual(len(list), 0)
        self.assertEqual(list.is_empty(), True)
        self.assertEqual([v for v in list], [])

        list.insert_back(7)
        self.assertEqual(list.get_at(0), 7)

    def test_drain_from_back(self):
        # guards repeated tail removal: emptying back-first (the harder direction) stays consistent
        list = SinglyLinkedList()
        for v in range(4):
            list.insert_back(v)

        for _ in range(4):
            list.delete_back()

        self.assertEqual(len(list), 0)
        self.assertEqual(list.is_empty(), True)
        self.assertEqual([v for v in list], [])

    def test_get_at_on_empty_raises(self):
        # guards empty read: reading any index of an empty list must raise
        list = SinglyLinkedList()
        with self.assertRaises(IndexError):
            list.get_at(0)

    def test_scales_and_preserves_order(self):
        # guards correctness at scale: a large build keeps order and length and terminates
        list = SinglyLinkedList()
        n = 1000
        for v in range(n):
            list.insert_back(v)

        self.assertEqual(len(list), n)
        self.assertEqual([v for v in list], [i for i in range(n)])
        self.assertEqual(list.get_at(n - 1), n - 1)

    def test_supports_non_int_values(self):
        # guards type-agnostic storage: values are not assumed to be ints
        list = SinglyLinkedList()
        list.insert_back("a")
        list.insert_back("b")

        self.assertEqual(list.get_at(0), "a")
        self.assertEqual(list.contains("b"), 1)
        self.assertEqual([v for v in list], ["a", "b"])
