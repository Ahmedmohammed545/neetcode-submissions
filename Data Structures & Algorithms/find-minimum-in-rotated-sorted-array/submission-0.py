class Solution:
    def findMin(self, nums: List[int]) -> int:
        min = nums[0]
        for el in nums:
            if el < min:
                min = el 
        
        return min
        