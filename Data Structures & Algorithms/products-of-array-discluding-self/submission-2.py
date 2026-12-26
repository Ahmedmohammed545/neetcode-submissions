class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        dict = {i:[] for i in range(len(nums))}
        for i in range(len(nums)):
            for j in range(len(nums)):
                if j != i:
                    dict[i].append(nums[j]) 
        out = [1 for i in range(len(nums))]
        for k in dict:
            for j in dict[k]:
                out[k] *= j

        return out