"""
Example 1:
Input: piles = [1,4,3,2], h = 9
Output: 2

1 banana / hour
1 hour -> 4 hours -> 3 hours -> 2 hours => 10 hours. fail

2 banana / hour
1 hour -> 2 hours -> 2 hours -> 1 hour => 6 hours. success. Minimum

Example 2:
Input: piles = [25,10,23,4], h = 4
Output: 25

constraints:
1 <= piles.length <= 10,000
piles.length <= h <= 1,000,000,000
1 <= piles[i] <= 1,000,000,000

Approach:
Brute Force - start with 1 banana until max(piles) and calculate spending hours. If succeed, we found the minimum banana per hour. problem is time complexity. from 1 to max(piles). time = O(max(piles)), space = O(1)

Better Approach - O(n^2) or below as piles.length <= 10^3
- can we use something we found in a brute force. Rather than increment from 1 to max(piles), can we skip some numbers?
- if # of banana x is failed. x-1, x-2, ..., will be failed. We need to try a number greater than x
- min start = 1, max start = max(piles) -> this guarantee koko can finish each pile in an hour
- can we use a binary search

Example 1:
Input: piles = [1,4,3,2], h = 9
Output: 2

min = 1
max = 4

mid = (1 + 4) // 2 = 2
calculate total hours with 2 -> 6 hours. Check as an answer and try with lower bound


Example 2:
Input: piles = [25,10,23,4], h = 4
Output: 25

min = 1
max = 25

mid = (1 + 25) // 2 = 13
total = 2 + 1 + 2 + 1 = 6

failed. try with higher bound (disregard all numbers below or equal to 13)

repeate until min <= max



"""
import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        ans = float('inf')

        while l <= r:
            m = l + (r - l) // 2
            total = 0

            for pile in piles:
                total += math.ceil(pile / m)

            if total <= h:
                ans = min(ans, m)
                r = m - 1
            else:
                l = m + 1
        
        return ans

        