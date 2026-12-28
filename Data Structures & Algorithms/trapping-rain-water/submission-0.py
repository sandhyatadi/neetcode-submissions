class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) == 0:
            return 0
        sum = 0
        left, right  = 0, len(height)-1
        maxL, maxR = height[left], height[right]
        while(left < right):
            if maxL < maxR:
                left = left + 1
                maxL = max(maxL, height[left])
                sum += maxL - height[left]
            else:
                right = right - 1
                maxR = max(maxR, height[right])
                sum += maxR - height[right]
        return sum
        