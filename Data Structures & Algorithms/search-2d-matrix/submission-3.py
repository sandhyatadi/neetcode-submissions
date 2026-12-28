class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for mat in matrix:
            if mat[0] <= target and target <= mat[-1]:
                left = 0
                right = len(mat)-1
                while(left<=right):
                    mid = (right + left)//2
                    if mat[mid] == target:
                        return True
                    elif mat[mid]<target:
                        left = mid + 1
                    else:
                        right = mid - 1
        return False