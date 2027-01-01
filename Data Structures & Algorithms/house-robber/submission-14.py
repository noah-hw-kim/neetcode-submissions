"""
Input: nums = [1,1,3,3]
Output: 4

i = 1
- we can't rob 0th or 2nd house. No neighbor house

i = 0, 2 or 3
i = 1, 3
i = 2 -> this one is smaller or equal to i = 0 option, so we can exclude
i = 3 -> this one is smaller or equal to i = 1 option, so we can exclude

Constraints:
1 <= nums.length <= 100
0 <= nums[i] <= 100

===========
Approach

Brute Force - try every possible answers
Example 2:
Input: nums = [2,9,8,3,6]
Output: 16

case 1
i = 0
- next target => 2 or 3
- greedy won't be the case

i = 0 2
- sum = 10
- nxt => 4

i = 0 2 4
- sum = 16
- stop. record current sum if more than current max

i = 0 3
- sum = 5
- stop.

case 2
i = 1
- cur = 9
- nxt => 3 or 4

i = 1 3
- cur = 12
- stop.

i = 1 4
- cur = 5
- stop.

*implementation
1) recursive
2) base:
    if current index is out of index, update current max and return
3) recursion:
    update current sum
    recursive function on i + 2 and i + 3 position

* problem
- slow. Time: O(2 * (2^n) / 2)? How to calculate the complexity, O(n)


Better Approach
[10,9,8,7,6,5,4,3,2,1]

10 -> 8 -> 6 -> 4 -> 2
10 -> 8 -> 6 -> 3 -> 1
10 -> 8 -> 5 -> 3 => no need to go further. Because 10 -> 8 -> 6 -> 3 this combination is more greater moving forward
10 -> 7 -> 5 => no need to go further
10 -> 

How do we get the answer then?
[10,9,8,7,6,5,4,3,2,1]


dp[i] = max value can get up to i
[10,10,18,18,24,...]


nums=[2,1,1,2]
[2,1,3,]


===========
Complexities



"""

class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]

        dp = [0] * n
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])

        for i in range(2, n):
            dp[i] = max(dp[i - 2] + nums[i], dp[i - 1])
        return dp[-1]

        # brute force
        # def dfs(i):
        #     if i >= len(nums):
        #         return 0

        #     rob = nums[i] + dfs(i + 2)
        #     skip = dfs(i + 1)

        #     return max(rob, skip)

        # return max(dfs(0), dfs(1))


        