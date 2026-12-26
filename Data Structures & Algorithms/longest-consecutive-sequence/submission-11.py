class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dict = {}
    
        for start, els in dict.items():
            for num in nums:
                if num + 1 in els or num -1 in els or num in els :
                    dict[start].append(num) 
                
                else: dict[num] = [num]

        
        print(dict)

    

            

        