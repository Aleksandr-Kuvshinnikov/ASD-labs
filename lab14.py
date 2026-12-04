from hash_io import hash_word, run_hash_table


class ChainedHashTable:
    def __init__(self):
        self.buckets = [[] for _ in range(16)]
        self.size = 0

    def add(self, word):
        index = hash_word(word) % len(self.buckets)
        bucket = self.buckets[index]
        for position, (stored_word, count) in enumerate(bucket):
            if stored_word == word:
                bucket[position] = (word, count + 1)
                return
        bucket.append((word, 1))
        self.size += 1
        if self.size > 2 * len(self.buckets):
            previous_buckets = self.buckets
            self.buckets = [[] for _ in range(len(previous_buckets) * 2)]
            for previous_bucket in previous_buckets:
                for entry in previous_bucket:
                    index = hash_word(entry[0]) % len(self.buckets)
                    self.buckets[index].append(entry)

    def entries(self):
        for index, bucket in enumerate(self.buckets):
            for word, count in bucket:
                yield index, word, count


if __name__ == "__main__":
    run_hash_table(ChainedHashTable(), "lab14_result.tsv")
