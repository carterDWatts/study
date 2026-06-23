import unittest
from study.data_structures import hash_map


class hash_map_test(unittest.TestCase):
    def test_put_and_get(self):
        hash_map_a = hash_map.hash_map()
        hash_map_a.put(1, 1)
        hash_map_a.put(2, 2)
        hash_map_a.put(3, 3)
        self.assertEqual(hash_map_a.get(1), 1)
        self.assertEqual(hash_map_a.get(2), 2)
        self.assertEqual(hash_map_a.get(3), 3)

    def test_bad_get(self):
        hash_map_a = hash_map.hash_map()
        with self.assertRaises(KeyError):
            hash_map_a.get(1)

    def test_put_get_remove_string(self):
        hash_map_a = hash_map.hash_map()
        hash_map_a.put("key", "value")
        self.assertEqual(hash_map_a.get("key"), "value")
        hash_map_a.remove("key")
        with self.assertRaises(KeyError):
            hash_map_a.get("key")

    def test_put_same_key(self):
        hash_map_a = hash_map.hash_map()
        hash_map_a.put(1, 1)
        self.assertEqual(hash_map_a.get(1), 1)
        hash_map_a.put(1, 2)
        self.assertEqual(hash_map_a.get(1), 2)

    def test_remove(self):
        hash_map_a = hash_map.hash_map()
        hash_map_a.put(1, 1)
        self.assertEqual(hash_map_a.get(1), 1)
        hash_map_a.remove(1)
        with self.assertRaises(KeyError):
            hash_map_a.get(1)

    def test_bad_remove(self):
        hash_map_a = hash_map.hash_map()
        with self.assertRaises(KeyError):
            hash_map_a.remove(1)

    def test_many_entries(self):
        count = 1000
        hash_map_a = hash_map.hash_map()
        for i in range(count):
            hash_map_a.put(i, i)

        for i in range(count):
            self.assertEqual(hash_map_a.get(i), i)

        for i in range(count):
            hash_map_a.remove(i)

        for i in range(count):
            with self.assertRaises(KeyError):
                i = hash_map_a.get(i)
                print("get returned: ", i)

    def test_collision(self):
        hash_map_a = hash_map.hash_map()

        # Ask the map itself which bucket a key lands in, then search for a
        # second, different key that lands in the same one. Works no matter
        # what the table size or hash function happens to be.
        first_key = 0
        target_bucket = hash_map_a.hash_func(first_key)
        second_key = first_key + 1
        while hash_map_a.hash_func(second_key) != target_bucket:
            second_key += 1

        self.assertNotEqual(first_key, second_key)

        # Two distinct keys, same bucket: both must store and read back.
        hash_map_a.put(first_key, "first")
        hash_map_a.put(second_key, "second")
        self.assertEqual(hash_map_a.get(first_key), "first")
        self.assertEqual(hash_map_a.get(second_key), "second")

        # Removing one colliding key must leave its bucket-mate intact.
        hash_map_a.remove(first_key)
        self.assertEqual(hash_map_a.get(second_key), "second")
        with self.assertRaises(KeyError):
            hash_map_a.get(first_key)

    def test_reinsert_after_remove(self):
        hash_map_a = hash_map.hash_map()
        hash_map_a.put(1, "first")
        self.assertEqual(hash_map_a.get(1), "first")

        # After removing the key it must be gone.
        hash_map_a.remove(1)
        with self.assertRaises(KeyError):
            hash_map_a.get(1)

        # Putting it back must work and return the new value, proving the
        # removal did not permanently poison the slot.
        hash_map_a.put(1, "second")
        self.assertEqual(hash_map_a.get(1), "second")
