class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counted = []
        for el in nums:
            if el in counted:
                return True
            else:
                counted.append(el)

        return False 
        