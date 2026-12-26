class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dict = {}
    
        for num in nums:
            for start, els in dict.items():
                if num + 1 in els or num -1 in els or num in els :
                    dict[start].append(num) 
                
            else: dict[num] = [num]

        big = -1
        for c,le in dict.items():
            print(le)
            print(len(le))
            if len(le) > big:
                big = len(le) 
        return big

    

            

        