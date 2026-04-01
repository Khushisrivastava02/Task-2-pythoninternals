# Q11: Insert, Delete, GetRandom in O(1)
import random

class RandomDS:
    def __init__(self):
        self.data = []
        self.pos = {}

    def insert(self, val):
        if val in self.pos:
            return False
        self.pos[val] = len(self.data)
        self.data.append(val)
        return True

    def delete(self, val):
        if val not in self.pos:
            return False
        idx = self.pos[val]
        last = self.data[-1]
        self.data[idx] = last
        self.pos[last] = idx
        self.data.pop()
        del self.pos[val]
        return True

    def get_random(self):
        return random.choice(self.data)