class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        dict = {}
        for i in range(len(nums)):
            dict[i] = [j for j in range(len(nums))].remove(i)
        
        print(dict)