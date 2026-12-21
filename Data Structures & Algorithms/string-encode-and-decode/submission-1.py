class Solution:

    def encode(self, strs: List[str]) -> str:
        # first add the strings and return
        # meanwhile add length of the string with a sign

        results = ""
        for i in strs:
            results += str(len(i)) + "!" + i
        
        return results


    def decode(self, s: str) -> List[str]:
        # run a loop throughout the whole array
        # for each word find the "!" sign
        # use two pointers to get the length

        results = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "!":
                j += 1
            length = int(s[i:j])
            results.append(s[j+1 : j+1+length])
            i = j + 1 + length
        return results