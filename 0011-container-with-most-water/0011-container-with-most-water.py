class Solution:
    def maxArea(self, height: list[int]) -> int:
        res = 0 
        left = 0 
        right = len(height)-1 
        while left < right:
            h = min(height[left],height[right])
            width = right - left 
            area = h * width 
            res = max(res,area)
            if height[left]<height[right]:
                left += 1 
            else:
                right -= 1 
        return res

