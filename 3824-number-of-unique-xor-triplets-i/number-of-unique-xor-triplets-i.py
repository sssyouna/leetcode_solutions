class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        l=len(nums)
        if l<3:
            return l
        return 2**max(nums).bit_length()