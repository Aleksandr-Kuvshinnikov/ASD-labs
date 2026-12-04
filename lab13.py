from hash_io import hash_word, run_hash_table


class OpenAddressTable:
    def __init__(self):
        self.slots = [None] * 16
        self.size = 0

    def find_slot(self, word):
        index = hash_word(word) % len(self.slots)
        while self.slots[index] is not None and self.slots[index][0] != word:
            index = (index + 1) % len(self.slots)
        return index

    def add(self, word):
        index = self.find_slot(word)
        entry = self.slots[index]
        if entry is not None:
            self.slots[index] = (word, entry[1] + 1)
            return
        if (self.size + 1) * 3 > len(self.slots) * 2:
            previous_slots = self.slots
            self.slots = [None] * (len(previous_slots) * 2)
            for entry in previous_slots:
                if entry is not None:
                    self.slots[self.find_slot(entry[0])] = entry
            index = self.find_slot(word)
        self.slots[index] = (word, 1)
        self.size += 1

    def entries(self):
        for index, entry in enumerate(self.slots):
            if entry is not None:
                yield index, *entry


if __name__ == "__main__":
    run_hash_table(OpenAddressTable(), "lab13_result.tsv")
