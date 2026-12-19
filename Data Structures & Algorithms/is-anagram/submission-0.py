class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        contains = {}
        for i in s:
            contains[i] = contains.get(i, 0) + 1
        for j in t:
            contains[j] = contains.get(j, 0) - 1
            if contains[j] < 0:
                return False
        return True  