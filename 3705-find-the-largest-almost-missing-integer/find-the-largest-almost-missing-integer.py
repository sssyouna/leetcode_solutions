class Solution:
    def largestInteger(self, nums: List[int], k: int) -> int:
        count={}

        if k==len(nums):
            return max(nums)
        

        for i in range(len(nums)-k+1):
            for j in nums[i:i+k]:
                count[j]=count.get(j,0)+1

        ones={x: j for x,j in count.items() if j==1}
        return max(ones) if ones else -1


        