class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []
        
    def push(self, val: int) -> None:
        stack = self.stack
        minStack = self.minStack
        stack.append(val)
        # each val at minStack is min value seen so far
        if not minStack or minStack[-1] >= val:
            minStack.append(val)
        else:
            # min value remains the same 
            minStack.append(minStack[-1])
                
    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
        
