class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dups = {}
        for i in nums:
            dups[i] = dups.get(i, 0) + 1
            if dups[i] > 1:
                return True
        return False 