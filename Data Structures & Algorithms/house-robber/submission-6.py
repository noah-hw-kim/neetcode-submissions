"""
Example 1:
Input: nums = [1,1,3,3]
Output: 4

1st rob: 1st and 3rd = 1 + 3 = 4
2nd rob: 1st and 4th = 1 + 3 = 4
3rd rob: 2nd and 4th = 1 + 3 = 4

Example 2:
Input: nums = [2,9,8,3,6]
Output: 16

1st rob: 1st + 3rd + 5th = 2 + 8 + 6 = 16
2nd rob: 1st + 4th = 2 + 3 = 5
3rd rob: 2nd + 4th = 12
4th rod: 2nd + 5th = 15

no starting from 3rd house because it's always non decreasing to include 1st house

Constraints:
1 <= nums.length <= 100
0 <= nums[i] <= 100

==============
Approach

Brute Force - O(2^n)? I don't know the time complexity
Example 2:
Input: nums = [2,9,8,3,6]
Output: 16

Start from two starting points. 1st or 2nd

starting at 1st house
nums[0] + nums[2] + nums[4] or nums[5] + ...
nums[0] + nums[3] + nums[5] or nums[6] + ...

starting at 2nd house
nums[1] + nums[3] or nums[4] + ...

- once we hit oob, update the total sum with max sum

class Solution:
    def rob(self, nums: List[int]) -> int:
        res = 0

        def calculate_rob(i, total):
            nonlocal res
            # base
            if i >= len(nums):
                res = max(res, total)
                return None

            # recursive
            total += nums[i]

            calculate_rob(i + 2, total)
            calculate_rob(i + 3, total)

            return None

        calculate_rob(0, 0)
        calculate_rob(1, 0)

        return res


Better Approach
- Are we calcuating that's already calculated or not necessary

Example 2:
Input: nums = [2,9,8,3,6]
Output: 16

[2,9,10,12,16]

- creating an arr. set arr[0] = nums[0] and arr[1] = nums[1] as starting point. then fill out arr[2] = max(arr[2 - 2], arr[2 - 3]). Keep track of maximum possible value. => need oob check
- Do we need an arr?

[2,1,3,0]

"""

class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        if len(nums) == 2:
            return max(nums[0], nums[1])

        arr = [0] * len(nums)
        arr[0], arr[1] = nums[0], max(nums[0], nums[1])

        for i in range(2, len(arr)):
            arr[i] = max(arr[i - 2] + nums[i], arr[i-1])

        return arr[-1]

        