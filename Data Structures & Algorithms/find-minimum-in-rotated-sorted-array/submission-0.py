"""
- the arr was originally asc order
- the arr is rotated between 1 and n times
- if n times rotation, it won't affect the order
- arr[i] is unique

Example 1:
Input: nums = [3,4,5,6,1,2]
Output: 1

- original = [1,2,3,4,5,6]. rotated 4 times

Example 3:
Input: nums = [4,5,6,7]
Output: 4

- rotated 4 times. same as original

constraints:
    1 <= nums.length <= 1000
    -1000 <= nums[i] <= 1000

================
Approach
Brute Force: iterate each elem. Find the min. time = O(n), space: O(1) => not meeting our expectation of time = O(log(n))

Better: similar to a binary search. But how do we use binary search when the order is rotated?


Example 1:
Input: nums = [3,4,5,6,1,2]
Output: 1

finding 1
3 -> 4 (+)
4 -> 5 (+)
5 -> 6 (+)
6 -> 1 (-) => find a fluctuation or a different pattern
1 -> 2 (+)

finding 2
[6,1,2,3,4,5]
[5,6,1,2,3,4]
[4,5,6,1,2,3]
[3,4,5,6,1,2]
[2,3,4,5,6,1]
[1,2,3,4,5,6] -> if nums[left] < nums[right] -> return nums[0] -> return right away

finding 3
[2,1]
[3,1,2]
[2,3,1]
[1] -> only one number, return the first num

finding 4
[3,4,5,6,1,2]
1) Let's get the middle num. mid = (left + right) // 2. nums[mid] = 5. How do we know if this is a minimum number?
2) check mid -1 and mid values. mid and mid + 1 values
3-1) if nums[mid] > nums[left] -> search on the right side
3-2) else -> search on the left side



"""

class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        if nums[0] < nums[len(nums) - 1]:
            return nums[0]

        l, r = 0, len(nums) - 1

        while l <= r:
            m = l + (r - l) // 2

            if nums[m-1] > nums[m]:
                return nums[m]
            if nums[m] > nums[m+1]:
                return nums[m+1]

            if nums[l] < nums[m]:
                l = m + 1
            else:
                r = m - 1
        
        