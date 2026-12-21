class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        # first create the count
        for i in nums:
            count[i] = count.get(i, 0) + 1
        
        # need to populate the freq 
        for i, j in count.items(): # bcz items return tuple as (2, 3)
            freq[j].append(i)
        
        # lets loop backwards and get the elements
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res