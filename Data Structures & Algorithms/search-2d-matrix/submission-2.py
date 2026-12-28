class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])
        l = 0
        r = ROWS*COLS - 1
        while(l <= r):
            m = l + ( r - l)//2
            row, col = m // COLS, m % COLS
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] < target:
                l = l + 1
            else:
                 r = r -1
        return False
        