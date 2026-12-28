class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.array = [None] * self.capacity

    def get(self, i: int) -> int:
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        self.array[i] = n

    def pushback(self, n: int) -> None:
        if self.size == self.capacity:
            self.resize()
        self.size += 1
        self.array[self.size - 1] = n        
        
    def popback(self) -> int:
        i = self.size - 1
        item = self.array[i]
        self.array[i] = None
        self.size -= 1
        return item

    def resize(self) -> None:
        self.capacity *= 2
        tmp = [None] * self.capacity
        for i in range(self.size):
            print(i, self.array[i])
            tmp[i] = self.array[i]
        self.array = tmp

    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.capacity