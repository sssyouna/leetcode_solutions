class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        sorted_arr=sorted(nums,reverse=True)
        biggest_positive=(sorted_arr[0]-1)*(sorted_arr[1]-1)
        
        return biggest_positive