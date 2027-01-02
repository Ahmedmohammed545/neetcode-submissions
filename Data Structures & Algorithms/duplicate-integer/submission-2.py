class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = { }
        for el in nums: 
            if el in count:
                return True
            count[el] = 1
            
            
        
        return False

        