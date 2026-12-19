class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        results = {}

        for s in strs:
            count = [0] * 26

            for c in s:
                count[ord(c) - ord("a")] += 1

            if tuple(count) not in results:
                results[tuple(count)] = []
            results[tuple(count)].append(s)

        return list(results.values())       