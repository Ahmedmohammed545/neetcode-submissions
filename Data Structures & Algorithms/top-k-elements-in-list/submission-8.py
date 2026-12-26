class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freq = {}

        for el in nums:
            if el in freq:
                freq[el] += 1
            else:
                freq[el] = 1
        print(freq)
    
        bucket = [[[]* i for i in range(len(freq))]]
        print(bucket)
        for i in range(len(freq)-1 , 0, -1):
            bucket.insert(freq[i], [i])
        print(bucket)
        
        return bucket