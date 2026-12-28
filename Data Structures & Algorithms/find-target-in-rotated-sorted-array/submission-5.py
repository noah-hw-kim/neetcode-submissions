"""
Example 1:
Input: nums = [3,4,5,6,1,2], target = 1
Output: 4

- original arr = [1,2,3,4,5,6]. Rotated 4 times
- easy to search with linear search O(n)
- O(log(n)) => we need binary search
- once find the target value, return index

Constraints:
1 <= nums.length <= 1000
-1000 <= nums[i] <= 1000
-1000 <= target <= 1000
All values of nums are unique.
nums is an ascending array that is possibly rotated.

===========
Approach
1. Brute Force => linear search. O(n) and O(1)

2. Better => binary search. O(log(n)) and O(1)
Example 1:
Input: nums = [3,4,5,6,1,2], target = 1
Output: 4

mid_num = 5
mid_num != target 1 => we need to do more search. But which range to search (left or right)?

1) check mid num with target. if found target, return the mid index
2-1) if mid num > right num => left to mid is ordered
    a) if target is left range, nums[l] <= target < nums[m] => search right range (left num is minium of the left range 3,4,5)
    b) else => search left range
2-2) else => mid to right is ordered
    a) if target is right range, nums[m] < target <= nums[r] => search right range (right num is max of the right range)
    b) else => search left range
3) if loop finishes, return -1. Can't find the target


===========
Complexity
Optimized = O(log(n)) and O(1)


nums=[4,5,6,7,0,1,2]
target=0

l = 4
r = 6
mid num = 1

[0,1,2]
left and right both are ordered so there's a problem



"""


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            m = l + (r - l) // 2

            if nums[m] == target:
                return m
            
            # left range ordered
            if nums[m] > nums[r]:
                if nums[l] <= target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
            # right range ordered
            else:
                if nums[m] < target <= nums[r]:
                    l = m + 1
                else:
                    r = m - 1
        
        return -1
        