class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #
        # 1,  2,  4,  8
        # 10, 11, 12, 13
        #
        ROWS, COLS = len(matrix), len(matrix[0])

        left, right = 0, ROWS * COLS - 1

        while left <= right:
            m = left + (right - left) // 2
            row, col = m // COLS, m % COLS

            if target > matrix[row][col]:
                left = m + 1
            elif target < matrix[row][col]:
                right = m - 1
            else:
                return True
        return False      
