"""
keys:
- Each row in matrix is sorted in non-decreasing order.
- The first integer of every row is greater than the last integer of the previous row.
- O(log(m * n)) -> mostly binary search

constraints:
    m == matrix.length
    n == matrix[i].length
    1 <= m, n <= 100
    -10000 <= matrix[i][j], target <= 10000

Approach:
Brute Force
- iterate each cell (by row and by col). If found the target, return True. If the iteration ends, then return False
- time = O(m*n) -> fail the condition

Better solution
- somehow use binary search on 2D matrix
- how about we convert 2D to 1D array. time = O(m*n) because we create a new array and copy
- is there a way to act 2D to 1D array. Like navigate 1D array index to 2D index? translate it to 2D array index -> 5 // 4 -> row number. 5 % 4 -> col. Then use two pointers for binary search

Input: matrix = [
[1,2,4,8],
[10,11,12,13],
[14,20,30,40]
], target = 10
Output: true

[1,2,4,8,10,11,12,13,14,20,30,40]

mid = translate it to 2D array index -> 5 // 4 -> row number. 5 % 4 -> col

mid = 5 -> row 5 // 4 = 1, col 5 % 4 = 1
mid = 6 -> row 5 // 4 = 1, col 6 % 4 = 2
mid = 3 -> row 5 // 3 = 0, col 3 % 4 = 3





"""

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])
        l, r = 0, ROWS * COLS - 1

        while l <= r:
            m = l + (r - l) // 2
            row_idx, col_idx = m // COLS, m % COLS

            if matrix[row_idx][col_idx] > target:
                r = m - 1
            elif matrix[row_idx][col_idx] < target:
                l = m + 1
            else:
                return True
                
        return False
        