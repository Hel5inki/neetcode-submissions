class Graph:
    
    def __init__(self):
       self.adj_list = {} # src -> Set() of neighbors 

    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.adj_list:
            self.adj_list[src] = set()
        if dst not in self.adj_list:
            self.adj_list[dst] = set()
        self.adj_list[src].add(dst)

    def removeEdge(self, src: int, dst: int) -> bool:
        if src not in self.adj_list or dst not in self.adj_list[src]:
            return False
        self.adj_list[src].remove(dst)
        return True

    def hasPath(self, src: int, dst: int) -> bool:
        visited = set()
        return self.dfs(src, dst, visited)

    def dfs(self, src, dst, visited):
        if src == dst:
            return True
        visited.add(src)
        # we can't index here I think because if it's not found it would return
        # a value that is not iterable, which I believe the loop may require
        # so we use the get method and return a default set() value in that case
        for neighbor in self.adj_list.get(src, set()):
            if neighbor not in visited:
                if self.dfs(neighbor, dst, visited):
                    return True
        return False
        # so basically each time dfs() is called we will fetch that src node's
        # neighbors list and iterate through it. If the current neighbor has yet
        # to be visited, then we will recursively call dfs() again using that
        # neighbor as the src node. We do this until we find a pair of neighbors
        # that are the same because a cycle occurs when an overlapping loop occurs
        

