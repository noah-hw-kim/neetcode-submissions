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



"""

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])

        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == target:
                    return True

        return False
        