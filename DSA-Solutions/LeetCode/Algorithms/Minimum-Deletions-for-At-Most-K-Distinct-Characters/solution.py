from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:

        freq = list(Counter(s).values())

        if len(freq) <= k:
            return 0

        freq.sort()

        return sum(freq[:len(freq) - k])