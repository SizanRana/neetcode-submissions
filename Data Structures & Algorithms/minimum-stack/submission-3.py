class MinStack:

    def __init__(self):
        self.stack = []
        self.smallest = []
        

    def push(self, val: int) -> None:
        if not self.smallest or val <= self.smallest[- 1]:
            self.smallest.append(val)

        self.stack.append(val)
        

    def pop(self) -> None:
        if self.stack[- 1] == self.smallest[- 1]:
            self.smallest.pop()
        self.stack.pop()
        

    def top(self) -> int:
        return self.stack[- 1] if self.stack else None
        

    def getMin(self) -> int:
        return self.smallest[- 1] if self.smallest else None

        
