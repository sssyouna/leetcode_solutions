class Solution:
    def resultArray(self, nums: List[int]) -> List[int]:
        arr1,arr2=[0],[0]
        arr1[0],arr2[0]=nums[0],nums[1]
        for j in nums[2:]:
            if arr1[-1]>arr2[-1]:
                arr1.append(j)
            else :
                arr2.append(j)
        return arr1+ arr2
