"""
assume two points as i and j
- width: the distance of i and j
- height: minimum in between heights[i] and heights[j]

Constraints:
2 <= height.length <= 10^4
0 <= height[i] <= 10^3

Approach:

brute force
Input: height = [1,7,2,5,4,7,3,6]
Output: 36

i j
0 1
= (1-0) * min(1,7) = 1 * 1 = 1

0 2
= (2-0) * min(1,2) = 2 * 1 = 2

0 3
= (3 - 0) * min(1,5) = 3 * 1 = 3
....

1 2
= (2 -1) * min(7,2) = 1 * 2 = 2
...

=> O(n^2), O(1)

=================================
more optimize - O(nlogn) or O(n)
Input: height = [1,7,2,5,4,7,3,6]
Output: 36

[1,7,2,5,4,7,3,6]
l = 0
r = 7
area = (7-0) * min(1,6) = 7 * 1 = 7

l = 1
r = 7
area = 36

l = 1
r = 6
area = 5 * min(7,3) = 15

l = 1
r = 5
...

"""

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0

        l = 0
        r = len(heights) - 1

        while l < r:
            area = (r - l) * min(heights[l], heights[r])
            res = max(res, area)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return res

        