class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dict = {}
    
        for num in nums:
            for start, els in dict.items():
                if num + 1 in els or num -1 in els or num in els or num == start:
                    dict[start].append(num) 

        
        print(dict)

    

            

        