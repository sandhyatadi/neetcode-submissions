class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token not in ('+', '-', '*', '/'):
                stack.append(int(token))
            else:
                if len(stack) >=2:
                    b = stack.pop()
                    a = stack.pop()
                    if token == '+':
                        res = a+b
                        stack.append(res)
                    if token == '-':
                        res = a-b
                        stack.append(res)
                    if token == '*':
                        res = a*b
                        stack.append(res)
                    if token == '/':
                        res = int(float(a/b))
                        stack.append(res)
        return (stack.pop())


