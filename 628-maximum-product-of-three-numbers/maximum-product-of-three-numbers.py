class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        sorted_arr=sorted(nums,reverse=True)
        biggest_positive=sorted_arr[0]*sorted_arr[1]*sorted_arr[2]
        smallest_negative_product=sorted_arr[0]*sorted_arr[len(nums)-1]*sorted_arr[len(nums)-2]
        return max(smallest_negative_product,biggest_positive)