class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False
        n = len(s1)
        chars = [0]*26
        chars2 = [0]*26
        for c in s1:
            chars[ord(c) - ord('a')] += 1
        l = 0
        for r in range(len(s2)):
            chars2[ord(s2[r]) - ord('a')] += 1
            while(r-l+1 > n):
                chars2[ord(s2[l]) - ord('a')] -= 1
                l = l + 1
            if chars == chars2:
                return True
        return False



        