class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        sorted_arr=sorted(nums,reverse=True)
        biggest_positive=(sorted_arr[0]-1)*(sorted_arr[1]-1)
        smallest_negative=(sorted_arr[len(nums)-2]-1)*(sorted_arr[len(nums)-1]-1)
        return max(smallest_negative,biggest_positive)