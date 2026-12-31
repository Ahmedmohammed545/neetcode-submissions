class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        l1,l2 = nums1, nums2
        i,j = 0, 0 
        sorted = []

        while i < len(l1) and j < len(l2):
            if l1[i] <= l2[j]: 
                sorted.append(l1[i]) 
                i += 1 
            
            else:
                sorted.append(l2[j])
                j += 1 
            
        
        sorted += l1[i:] + l2[j:] 
        print(sorted)

        if len(sorted) % 2 == 1: 
            return sorted[len(sorted)//2 ]
        else:
            med = (sorted[len(sorted) // 2] + sorted[len(sorted)//2 -1 ]) / 2
            return med
