class DynamicArray:
    
    def __init__(self, capacity: int):
       self.items = []
       self.count = 0
       self.capacity = capacity

    def get(self, i: int) -> int:
        return self.items[i]

    def set(self, i: int, n: int) -> None:
        self.items[i] = n

    def pushback(self, n: int) -> None:
        if self.count == self.capacity:
            self.resize()

        self.count += 1
        self.items.append(n)

    def popback(self) -> int:
        self.count -= 1
        return self.items.pop()

    def resize(self) -> None:
        self.capacity *= 2

    def getSize(self) -> int:
        return self.count
    
    def getCapacity(self) -> int:
        return self.capacity