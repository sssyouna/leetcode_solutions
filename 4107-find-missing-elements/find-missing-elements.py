class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        missing=[]
        num=sorted(nums)
        for i in range(num[0],num[len(num)-1]+1):
            if i not in num:
                missing.append(i)

        
        return missing