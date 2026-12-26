class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        l,r = 0,len(nums) -1 
        result = []

        for i in range (1, len(nums)):
            cur = nums[i]
            if cur == nums[i-1] and i>0:
                continue 
            l,r = i+1, len(nums)-1
            
            while l<r:
                if nums[r] + nums[l] + cur == 0:
                    result.append([nums[l], cur, nums[r]])
                    l+= 1
                    while nums[l] == nums[l-1] and l<r:
                        l+=1

                elif nums[r] + nums[l] + cur < 0:
                    l+= 1
                
                else: 
                    r-=1 


            
        
        return result 


        