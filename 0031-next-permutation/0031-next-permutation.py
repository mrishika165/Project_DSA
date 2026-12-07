class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        bp = -1 
        for i in range(n-2,-1,-1):
            if nums[i] <nums[i+1]:
                bp=i
                break 
        if bp!=-1:
            for j in range(n-1,bp,-1):
                if nums[j]>nums[bp]:
                    nums[bp],nums[j] = nums[j],nums[bp]
                    break 
        # left = bp+1 
        # right = n-1 
        # while left<right:
        #     nums[left],nums[right] = nums[right],nums[left]
        #     left+=1 
        #     right-=1 
        nums[bp+1:] = reversed(nums[bp+1:])