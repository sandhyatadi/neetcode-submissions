class Solution:
    def trap(self, height: List[int]) -> int:
        if not height: return 0
        left = 0
        right = len(height) - 1
        total = 0
        maxL, maxR = height[left], height[right]
        while(left <= right):
            if maxL <= maxR:
                total += max(0, maxL-height[left])
                maxL = max(maxL, height[left])
                left += 1
            else:
                total += max(0, maxR-height[right])
                maxR = max(maxR, height[right])
                right -= 1
        return total
        