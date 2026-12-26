class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(numsl)
        l,r = 0,len(nums) -1 
        result = []

        while l<r:
            comp = nums[l] + nums[r]
            for i in range (l+1, r):
                if nums[i] == -1 * comp:
                    result.append([nums[l], nums[r], nums[i]])
                    break
                if comp >0:
                    r -=1
                else:
                    l+= 1
        
        return reuslt 


        