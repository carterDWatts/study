class hash_map:
    def __init__(self):
        self.capacity = 10
        self.buckets = [[] for _ in range(self.capacity)]
        self.load = 0
        self.load_factor = 0.7
        self.expansion_factor = 2

    def hash_func(self, key):
        return abs(hash(key)) % self.capacity

    def put(self, key, value):
        self.load += 1
        if self.load >= self.capacity * self.load_factor:
            self.resize()

        index = self.hash_func(key)
        bucket = self.buckets[index]
        for entry in bucket:
            if entry[0] == key:
                entry[1] = value
                return
        bucket.append([key, value])

    def get(self, key):
        index = self.hash_func(key)
        bucket = self.buckets[index]
        for k, v in bucket:
            if k == key:
                return v
        raise KeyError("Key does not exist")

    def remove(self, key):
        index = self.hash_func(key)
        bucket = self.buckets[index]
        for entry in bucket:
            if entry[0] == key:
                return bucket.remove(entry)

        raise KeyError("Key does not exist")

    def resize(self):
        self.capacity *= self.expansion_factor
        old_buckets = self.buckets
        self.buckets = [[] for _ in range(self.capacity)]
        for entry in old_buckets:
            for key, value in entry:
                self.put(key, value)
