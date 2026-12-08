class Solution:
    def missingInteger(self, nums: List[int]) -> int:
        index=0
        x=nums[0]
        for i in range(1,len(nums)):
            
            if nums[i]==nums[i-1]+1:
                x+=nums[i]
            else : break 
        values = set(nums)
        while x in values:
            x += 1

        return x

        