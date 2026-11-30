class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # res = []
        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         for k in range(j+1,len(nums)):
        #             if nums[i]+nums[j]+nums[k]==0:
        #                 triplet = sorted([nums[i],nums[j],nums[k]])
        #                 if triplet not in res:
        #                     res.append(triplet)

        # return res
        res = []
        nums.sort()
        for fixed in range(len(nums)-2):
            if fixed >0 and nums[fixed]==nums[fixed-1]:
                continue
            left = fixed+1
            right = len(nums)-1
            while left < right:
                currentTotal = nums[fixed]+nums[left]+nums[right]
                if currentTotal ==0:
                    #triplet found 
                    a = [nums[fixed],nums[left],nums[right]]
                    
                    res.append(a)
                    left +=1 
                    right -= 1
                    while left<right and nums[left]==nums[left-1]:
                        left += 1 
                    while left<right and nums[right]==nums[right+1]:
                        right -= 1 
                elif currentTotal < 0:
                    left+=1 
                else:
                    right -= 1
        return res


