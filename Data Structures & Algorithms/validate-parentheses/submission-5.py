class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            '(' : ')',
            '{' : '}',
            '[' : ']',
            # ')' : '(',
            # '}' : '{',
            # ']' : '['
        }

        stack = deque()
        stack.append(s[0])

        for i in range(1, len(s)):
            if stack and pairs.get(stack[-1], None) == s[i]:
                stack.pop()
            else:
                stack.append(s[i])

        return len(stack) == 0


