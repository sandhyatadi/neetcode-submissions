class Solution:
    def isValid(self, s: str) -> bool:
        paran = {'}':'{', ']' :'[', ')':'('}
        stack = []
        for i in range(len(s)):
            if s[i] not in paran:
                stack.append(s[i])
            else:
                if len(stack)==0 or stack.pop() != paran.get(s[i]):
                    return False
        return True and len(stack) == 0


        