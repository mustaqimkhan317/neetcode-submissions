class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dups = {}

        for i in nums:
            dups[i] = 1 + dups.get(i, 0)
            if dups[i] > 1:
                return True
        return False
        