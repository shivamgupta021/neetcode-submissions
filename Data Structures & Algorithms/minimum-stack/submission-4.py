class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = [2 ** 31]

    def push(self, val: int) -> None:
        self.stack.append(val)
        minValue = min(self.minStack[-1], val)
        self.minStack.append(minValue)

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
