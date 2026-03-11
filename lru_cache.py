#!/usr/bin/env python3
"""lru_cache — LRU cache with O(1) get/put using OrderedDict. Zero deps."""
import sys
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity=128):
        self.capacity = capacity
        self.cache = OrderedDict()
        self.hits = 0
        self.misses = 0

    def get(self, key):
        if key in self.cache:
            self.cache.move_to_end(key)
            self.hits += 1
            return self.cache[key]
        self.misses += 1
        return None

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

    def delete(self, key):
        return self.cache.pop(key, None) is not None

    def clear(self):
        self.cache.clear()
        self.hits = self.misses = 0

    @property
    def hit_rate(self):
        total = self.hits + self.misses
        return self.hits / total if total else 0.0

    def __len__(self):
        return len(self.cache)

    def __contains__(self, key):
        return key in self.cache

def main():
    cache = LRUCache(3)
    ops = [("put", "a", 1), ("put", "b", 2), ("put", "c", 3),
           ("get", "a", None), ("put", "d", 4), ("get", "b", None),
           ("get", "c", None), ("get", "d", None)]
    print("LRU Cache (capacity=3):")
    for op in ops:
        if op[0] == "put":
            cache.put(op[1], op[2])
            print(f"  put({op[1]}, {op[2]}) -> keys: {list(cache.cache.keys())}")
        else:
            val = cache.get(op[1])
            print(f"  get({op[1]}) -> {val}")
    print(f"\nStats: {cache.hits} hits, {cache.misses} misses, "
          f"hit rate: {cache.hit_rate:.1%}")

if __name__ == "__main__":
    main()
