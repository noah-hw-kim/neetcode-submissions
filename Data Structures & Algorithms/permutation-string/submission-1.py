
from collections import defaultdict

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_counter = defaultdict(int)
        s2_counter = defaultdict(int)

        for ch in s1:
            s1_counter[ch] += 1

        l = 0

        for r in range(len(s2)):
            s2_counter[s2[r]] += 1

            # Maintain fixed window size
            if r - l + 1 > len(s1):
                s2_counter[s2[l]] -= 1

                if s2_counter[s2[l]] == 0:
                    del s2_counter[s2[l]]

                l += 1

            # Check for permutation
            if s1_counter == s2_counter:
                return True

        return False
