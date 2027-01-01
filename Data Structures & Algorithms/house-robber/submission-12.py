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
        # dp without arr
        prev2, prev1 = 0, 0
        for num in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + num)
        return prev1

        # # dp with arr
        # arr = [0] * len(nums)

        # if len(nums) == 1:
        #     return nums[0]
        # if len(nums) == 2:
        #     return max(nums[0], nums[1])

        # arr[0], arr[1] = nums[0], max(nums[0], nums[1])

        # for i in range(2, len(nums)):
        #     arr[i] = max(arr[i - 2] + nums[i], arr[i - 1])
        
        # return arr[-1]

        # brute force
        # ans = 0

        # def rob_houses(i, cur_sum):
        #     nonlocal ans

        #     # base
        #     if i >= len(nums):
        #         ans = max(ans, cur_sum)
        #         return

        #     # recursive
        #     cur_sum += nums[i]

        #     rob_houses(i + 2, cur_sum)
        #     rob_houses(i + 3, cur_sum)

        #     return

        # rob_houses(0, 0)
        # rob_houses(1, 0)
        
        # return ans


        