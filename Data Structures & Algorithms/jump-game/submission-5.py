"""
Example 1:
Input: nums = [1,2,0,1,0]
Output: true

index
0 -> 1
1 -> 2 or 3
2 -> deadend
3 -> 4
4 => done. true

Example 2:
Input: nums = [1,2,1,0,1]
Output: false

0 -> 1
1 -> 2 or 3
2 -> 3
3 -> deadend. false

Constraints:
1 <= nums.length <= 1000
0 <= nums[i] <= 1000

=========
Approach

Brute Force - problem is the time complexity. I don't know how long it would take?

Example 1:
Input: nums = [1,2,0,1,0]
Output: true

from 0

func(cur_idx)
# base
if cur_idx is the end or pass the end. Return True
if current step is 0. Return False

# recursive
iterate from 1 to current step
    if func(cur_idx + i): return True

return False

Another approach: How to optimize?
Example 1:
Input: nums = [1,2,0,1,0]
Output: true

1) can we go from the back
[1,2,0,1,0]

idx = 4. It doesn't look really promissing

2) can we use caching or memoization?
[1,2,0,1,0]

from 0
0 -> 1
1 -> 2 or 3

Another approach: Can we skip unnecessary idx exploration?
[2,2,2,2,2,2,2,2,2,...,0,0,1]

from 0
0 -> 1 or 2
1 -> 2 or 3
2 -> 3 or 4...

we don't need to calculate again if we're done with exploring all indicies from the current idx. For example, idx = 2. We explore it from idx 0 to idx 2. we don't want to explore again from idx 1 to idx 2. so if we can mark what we already explored, we can reduce the repetition

=========
Complexity

"""


class Solution:
    def canJump(self, nums: List[int]) -> bool:
        visited_idx = set()

        def calculateJump(cur_idx):
            # base
            if cur_idx >= len(nums) - 1:
                return True
            if nums[cur_idx] == 0 or cur_idx in visited_idx:
                return False

            visited_idx.add(cur_idx)
            max_steps = nums[cur_idx]

            # recursive
            for i in range(1, max_steps + 1):
                if calculateJump(cur_idx + i):
                    return True
            
            return False
        
        return calculateJump(0)

        