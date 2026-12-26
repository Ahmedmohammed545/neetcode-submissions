class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        l,r = 0,len(nums) -1 
        result = []

        for i in range (1, len(nums)):
            cur = nums[i]
            if cur == nums[i-1]:
                continue 
            l,r = i, len(nums)-1
            
            while l<r:
                if nums[r] + nums[l] + cur == 0:
                    result.appendD([nums[l], cur, nums[r]])
                    l+= 1
                    r-= 1
                elif nums[r] + nums[l] + cur < 0:
                    l+= 1
                
                else: 
                    r-=1 
                    

            
        
        return result 


        