class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in range(len(matrix)):
            if not(matrix[i][0] <= target and target <= matrix[i][len(matrix[0])-1]):
                continue
            l = 0
            r = len(matrix[0])-1
            while(l <= r ):
                mid = l+ (r - l) // 2
                if matrix[i][mid] == target:
                    return True
                elif matrix[i][mid] < target:
                    l = mid + 1
                else:
                    r = mid - 1
        return False