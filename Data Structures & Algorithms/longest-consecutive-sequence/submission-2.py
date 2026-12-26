class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dict = {}
        nums = sorted(nums)

        for i in range(len(nums)-1):
            count = 0 
            if i not in dict:
                dict[i] = count 

            if nums[i+1] ==  nums[i]:
                dict[i] += 1
    
        big = 0 

        for i, count in dict.items():
            if count > big:
                big = count 
        print(dict
        )
        return big 
    

            

        