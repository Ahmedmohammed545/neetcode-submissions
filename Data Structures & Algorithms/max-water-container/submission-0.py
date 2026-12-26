class Solution:
    def maxArea(self, heights: List[int]) -> int:

        dict = {}
        for i in range(len(nums)):
            num = nums[i]
            for j in range(i+1, len(nums)):
                dict[(i,j)] = min(i,j) * j-i


        print(dict)
        