class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ans = []
        for token in tokens:
            if token == "*":
                ans.append(ans.pop() * ans.pop())
            elif token == "+":
                ans.append(ans.pop() + ans.pop())
            elif token == "-":
                second = ans.pop()
                first = ans.pop()
                ans.append(first - second)
            elif token == "/":
                second = ans.pop()
                first = ans.pop()
                ans.append(int(first / second))
            else:
                ans.append(int(token))

        return ans[0]
