class Deque:
    
    def __init__(self):
        self.vals = []
        self.length = 0

    def isEmpty(self) -> bool:
        return self.length == 0

    def append(self, value: int) -> None:
        self.vals.append(value)
        self.length += 1

    def appendleft(self, value: int) -> None:
        self.vals.insert(0, value)
        self.length += 1

    def pop(self) -> int:
        if self.isEmpty():
            return -1
        self.length -= 1
        return self.vals.pop()

    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        self.length -= 1
        return self.vals.pop(0);
        
