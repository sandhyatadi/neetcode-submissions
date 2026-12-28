class Solution:
    def search(self, array, target):
        left = 0 
        right = len(array)-1
        while(left<=right):
            mid = (left+right)//2
            if array[mid] == target:
                return True
            if array[mid] < target:
                left = mid + 1
            else:
                right = mid -1
        return False
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in matrix:
            if self.search(i, target):
                return True
        return False

        