class Solution:
    def trap(self, height: List[int]) -> int:
        if not height: return 0
        left = 0
        right = len(height) - 1
        total = 0
        maxL, maxR = height[left], height[right]
        while(left <= right):
            if maxL <= maxR:
                minH = min(maxL, maxR)
                water = minH - height[left]
                if water > 0:
                    total += water
                maxL = max(maxL, height[left])
                left += 1
            else:
                minH = min(maxL, maxR)
                water = minH - height[right]
                if water > 0:
                    total += water
                maxR = max(maxR, height[right])
                right -= 1
        return total



        