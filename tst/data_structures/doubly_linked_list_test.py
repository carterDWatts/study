import random
import unittest

from study.data_structures.doubly_linked_list import DoublyLinkedList


class DoublyLinkedListTest(unittest.TestCase):
    def test_insert_and_get(self):
        list = DoublyLinkedList()
        list.insert_at(0, 0)
        list.insert_at(1, 1)
        list.insert_at(2, 2)
        self.assertEqual(list.get_at(0), 0)
        self.assertEqual(list.get_at(1), 1)
        self.assertEqual(list.get_at(2), 2)

    def test_insert_and_get_list(self):
        list = DoublyLinkedList()
        for i in range(10):
            list.insert_at(i, i)
        for i in range(10):
            self.assertEqual(list.get_at(i), i)

    def test_get_at_empty(self):
        list = DoublyLinkedList()
        with self.assertRaises(IndexError):
            list.get_at(0)

    def test_insert_and_get_head(self):
        list = DoublyLinkedList()
        list.insert_head(0)
        self.assertEqual(list.get_head(), 0)

        list.insert_head(1)
        self.assertEqual(repr(list), "[Sentinel-Node, 1, 0]")

    def test_insert_and_get_tail(self):
        list = DoublyLinkedList()
        list.insert_tail(1)
        self.assertEqual(list.get_tail(), 1)

        list.insert_tail(0)
        self.assertEqual(repr(list), "[Sentinel-Node, 1, 0]")

    def test_insert_and_get_out_of_order(self):
        list = DoublyLinkedList()

        list.insert_at(0, 0)
        list.insert_at(1, 2)
        list.insert_at(1, 1)

        self.assertEqual(list.get_at(0), 0)
        self.assertEqual(list.get_at(1), 1)
        self.assertEqual(list.get_at(2), 2)

    def test_delete(self):
        list = DoublyLinkedList()
        for i in range(10):
            list.insert_at(i, i)

        list.delete_at(5)
        self.assertEqual(list.contains(5), -1)

        list.delete_at(0)
        list.delete_at(len(list) - 1)

        self.assertEqual(repr(list), "[Sentinel-Node, 1, 2, 3, 4, 6, 7, 8]")

    def test_delete_at_empty(self):
        list = DoublyLinkedList()
        with self.assertRaises(IndexError):
            list.delete_at(0)

    def test_delete_head(self):
        list = DoublyLinkedList()

        list.insert_head(0)

        list.delete_head()
        self.assertEqual(list.contains(0), -1)
        self.assertEqual(repr(list), "[Sentinel-Node]")

        list.insert_head(1)
        list.insert_head(0)
        list.delete_head()

        self.assertEqual(list.contains(0), -1)
        self.assertEqual(list.contains(1), 0)

        self.assertEqual(repr(list), "[Sentinel-Node, 1]")

    def test_delete_head_empty(self):
        list = DoublyLinkedList()
        with self.assertRaises(IndexError):
            list.delete_head()

    def test_delete_tail(self):
        list = DoublyLinkedList()
        list.insert_tail(0)

        list.delete_tail()
        self.assertEqual(list.contains(0), -1)
        self.assertEqual(repr(list), "[Sentinel-Node]")

        list.insert_tail(0)
        list.insert_tail(1)
        list.delete_tail()

        self.assertEqual(list.contains(0), 0)
        self.assertEqual(list.contains(1), -1)

        self.assertEqual(repr(list), "[Sentinel-Node, 0]")

    def test_delete_tail_empty(self):
        list = DoublyLinkedList()
        with self.assertRaises(IndexError):
            list.delete_tail()

    def test_delete_value(self):
        list = DoublyLinkedList()
        for i in range(5):
            list.insert_tail(i)

        list.delete_value(2)
        self.assertEqual(list.contains(2), -1)
        self.assertEqual([x for x in list], [0, 1, 3, 4])
        self.assertEqual(len(list), 4)

        list.delete_value(0)
        list.delete_value(4)
        self.assertEqual([x for x in list], [1, 3])

        list.delete_value(99)
        self.assertEqual([x for x in list], [1, 3])
        self.assertEqual(len(list), 2)

    def test_delete_value_first_occurrence(self):
        list = DoublyLinkedList()
        list.insert_tail(7)
        list.insert_tail(7)
        list.insert_tail(8)

        list.delete_value(7)
        self.assertEqual([x for x in list], [7, 8])
        self.assertEqual(len(list), 2)

    def test_contains(self):
        list = DoublyLinkedList()

        list.insert_at(0, 0)
        list.insert_at(1, 1)
        list.insert_at(2, 2)

        self.assertEqual(list.contains(0), 0)
        self.assertEqual(list.contains(1), 1)
        self.assertEqual(list.contains(2), 2)

        list.delete_at(1)

        self.assertEqual(list.contains(1), -1)
        self.assertEqual(repr(list), "[Sentinel-Node, 0, 2]")

    def test_contains_empty(self):
        list = DoublyLinkedList()
        self.assertEqual(list.contains(0), -1)

    def test_str(self):
        list = DoublyLinkedList()
        for i in range(5):
            list.insert_at(i, i)
        self.assertEqual("[0, 1, 2, 3, 4]", str(list))

    def test_repr(self):
        list = DoublyLinkedList()
        for i in range(5):
            list.insert_at(i, i)
        self.assertEqual("[Sentinel-Node, 0, 1, 2, 3, 4]", repr(list))

    def test_iter(self):
        list = DoublyLinkedList()
        for i in range(5):
            list.insert_at(i, i)

        self.assertEqual([0, 1, 2, 3, 4], [x for x in list])

    def test_reverse_traversal(self):
        list = DoublyLinkedList()
        for i in range(5):
            list.insert_at(i, i)

        self.assertEqual([4, 3, 2, 1, 0], [x for x in reversed(list)])

    # ==================================================================
    # Added coverage by Claude
    # ==================================================================

    def test_get_at_out_of_bounds(self):
        # guards read bounds: indices outside 0..len-1 must raise, not wrap or return the sentinel
        list = DoublyLinkedList()
        list.insert_at(0, 0)

        with self.assertRaises(IndexError):
            list.get_at(1)
        with self.assertRaises(IndexError):
            list.get_at(-1)

    def test_insert_at_out_of_bounds(self):
        # guards insert bounds: an index past the append slot or negative must raise
        list = DoublyLinkedList()
        list.insert_at(0, 0)

        with self.assertRaises(IndexError):
            list.insert_at(5, 1)
        with self.assertRaises(IndexError):
            list.insert_at(-1, 1)

    def test_delete_at_out_of_bounds(self):
        # guards delete bounds: out-of-range or negative deletes must raise
        list = DoublyLinkedList()
        list.insert_at(0, 0)

        with self.assertRaises(IndexError):
            list.delete_at(1)
        with self.assertRaises(IndexError):
            list.delete_at(-1)

    def test_forward_reverse_consistency(self):
        # guards prev-chain integrity: the reverse walk must mirror the forward walk
        list = DoublyLinkedList()
        for i in range(6):
            list.insert_at(i, i)

        forward = [x for x in list]
        backward = [x for x in reversed(list)]
        self.assertEqual(backward, forward[::-1])

    def test_drain_and_reuse(self):
        # guards sentinel reset: deleting every element empties cleanly and the list stays reusable
        list = DoublyLinkedList()
        for i in range(4):
            list.insert_tail(i)

        for _ in range(4):
            list.delete_head()

        self.assertEqual(len(list), 0)
        self.assertEqual([x for x in list], [])

        list.insert_tail(9)
        self.assertEqual(list.get_head(), 9)
        self.assertEqual(list.get_tail(), 9)

    def test_scales_and_preserves_order(self):
        # guards correctness at scale: a large build keeps order, length, and both directions
        list = DoublyLinkedList()
        n = 1000
        for i in range(n):
            list.insert_tail(i)

        self.assertEqual(len(list), n)
        self.assertEqual([x for x in list], [i for i in range(n)])
        self.assertEqual([x for x in reversed(list)], [i for i in range(n - 1, -1, -1)])

    def test_falsy_values(self):
        # guards against truthiness assumptions: None, 0, False, "" are real, findable elements
        list = DoublyLinkedList()
        list.insert_tail(0)
        list.insert_tail(None)
        list.insert_tail(False)
        list.insert_tail("")

        self.assertEqual(len(list), 4)
        self.assertEqual([x for x in list], [0, None, False, ""])
        self.assertEqual(list.contains(None), 1)
        self.assertEqual(list.get_at(0), 0)

    def test_sentinel_marker_as_value(self):
        # guards sentinel identity: a value equal to the sentinel's marker must stay a normal element
        list = DoublyLinkedList()
        list.insert_tail("Sentinel-Node")
        list.insert_tail(1)

        self.assertEqual(len(list), 2)
        self.assertEqual(list.get_head(), "Sentinel-Node")
        self.assertEqual([x for x in list], ["Sentinel-Node", 1])
        self.assertEqual(list.contains("Sentinel-Node"), 0)

    def test_duplicates(self):
        # guards duplicate handling: contains returns the first index; deleting one leaves the rest
        list = DoublyLinkedList()
        list.insert_tail(7)
        list.insert_tail(7)
        list.insert_tail(8)
        list.insert_tail(7)

        self.assertEqual(list.contains(7), 0)
        self.assertEqual(len(list), 4)

        list.delete_at(0)
        self.assertEqual(list.contains(7), 0)
        self.assertEqual([x for x in list], [7, 8, 7])

    def test_underflow_after_drain(self):
        # guards underflow: deleting once past empty must raise, not corrupt length
        list = DoublyLinkedList()
        list.insert_tail(1)
        list.delete_head()

        with self.assertRaises(IndexError):
            list.delete_head()
        with self.assertRaises(IndexError):
            list.delete_tail()
        self.assertEqual(len(list), 0)

    def test_alternating_ends(self):
        # guards both-end growth: interleaved head/tail inserts must order correctly
        list = DoublyLinkedList()
        list.insert_tail(0)
        list.insert_head(-1)
        list.insert_tail(1)
        list.insert_head(-2)
        list.insert_tail(2)

        self.assertEqual([x for x in list], [-2, -1, 0, 1, 2])
        self.assertEqual(list.get_head(), -2)
        self.assertEqual(list.get_tail(), 2)

    def test_reverse_consistency_after_mutations(self):
        # guards prev maintenance under edits: reverse must mirror forward after mutations, not just a fresh build
        list = DoublyLinkedList()
        for i in range(8):
            list.insert_tail(i)

        list.delete_at(3)
        list.insert_at(2, 99)
        list.delete_head()
        list.delete_tail()
        list.insert_head(-5)

        forward = [x for x in list]
        self.assertEqual([x for x in reversed(list)], forward[::-1])

    def test_random_operations_match_reference(self):
        # guards full structural integrity: arbitrary interleaved ops must track a plain list exactly
        rng = random.Random(1234)
        dll = DoublyLinkedList()
        ref = []

        for _ in range(2000):
            n = len(ref)
            op = rng.choice(
                [
                    "insert_head",
                    "insert_tail",
                    "insert_at",
                    "delete_head",
                    "delete_tail",
                    "delete_at",
                    "delete_value",
                ]
            )

            if op == "insert_head":
                v = rng.randint(0, 99)
                dll.insert_head(v)
                ref.insert(0, v)
            elif op == "insert_tail":
                v = rng.randint(0, 99)
                dll.insert_tail(v)
                ref.append(v)
            elif op == "insert_at":
                i = rng.randint(0, n)
                v = rng.randint(0, 99)
                dll.insert_at(i, v)
                ref.insert(i, v)
            elif op == "delete_head" and n > 0:
                dll.delete_head()
                ref.pop(0)
            elif op == "delete_tail" and n > 0:
                dll.delete_tail()
                ref.pop()
            elif op == "delete_at" and n > 0:
                i = rng.randint(0, n - 1)
                dll.delete_at(i)
                ref.pop(i)
            elif op == "delete_value" and n > 0:
                v = rng.choice(ref)
                dll.delete_value(v)
                ref.remove(v)
            else:
                continue

            self.assertEqual([x for x in dll], ref)
            self.assertEqual([x for x in reversed(dll)], ref[::-1])
            self.assertEqual(len(dll), len(ref))
            if ref:
                self.assertEqual(dll.get_head(), ref[0])
                self.assertEqual(dll.get_tail(), ref[-1])
