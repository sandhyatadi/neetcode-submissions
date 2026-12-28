class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        char1 = [0]*26
        char2 = [0]*26
        for ch in s1:
            char1[ord(ch) - ord('a')] += 1

        l = 0
        for r in range(len(s2)):
            char2[ord(s2[r]) - ord('a')] += 1

            while(r-l+1 > len(s1)):
                char2[ord(s2[l]) - ord('a')] -= 1
                l = l +1
            if char1 == char2:
                return True
        return False

        