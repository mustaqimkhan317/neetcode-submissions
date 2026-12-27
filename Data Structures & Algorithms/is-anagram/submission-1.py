class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        countS = {}
        countT = {}

        for i in s:
            countS[i] = 1 + countS.get(i, 0)

        for i in t:
            countS[i] = countS.get(i, 0) - 1
            if countS[i] < 0:
                return False
        return True