class MinStack:

    def __init__(self):
        self.items = []

    def push(self, val: int) -> None:
        self.items.append(val)

    def pop(self) -> None:
        self.items.pop()        

    def top(self) -> int:
        return self.items[len(self.items) - 1]

    def getMin(self) -> int:
        minval = self.items[0]
        for n in self.items:
            if n < minval:
                minval = n
        return minval
