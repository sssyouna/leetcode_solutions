class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        missing=[]
        num=sorted(nums)
        

        return [x for x in range(num[0],num[len(num)-1]+1) if x not in num]