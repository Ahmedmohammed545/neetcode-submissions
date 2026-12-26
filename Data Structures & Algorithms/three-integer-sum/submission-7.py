class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        l,r = 0,len(nums) -1 
        result = []

        for i in range (len(nums)):
            comp = nums[l] + nums[r]
            
            while l<r:
                
                if nums[i] == -1 * comp:
                    result.append([nums[l], nums[r], nums[i]])
                    r-=1
                    l+=1
                    continue
                if comp >0:
                    r -=1
                else:
                    l+= 1

        
            
        
        return result 


        