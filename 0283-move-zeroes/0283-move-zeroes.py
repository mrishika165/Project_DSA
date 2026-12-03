class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # i = 0 
        # for j in range(len(nums)):
        #     if nums[j] !=0:
        #         nums[i] = nums[j]
        #         i += 1 

        # for k in range(i,len(nums)):
        #     nums[k] = 0 

        left = 0 
        for right in range(len(nums)):
            if nums[right] != 0:
                nums[left],nums[right] = nums[right],nums[left]
                left+=1
            
                
