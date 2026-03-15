from typing import List


class Graph_DFS:
    def __init__(self):
        self.graph = {}
        self.visited = set([])
        self.connected_list = []
    
    # Add edges to the adjacency list
    def adjacency_list(self, u, v) -> None:
        if u not in self.graph:
            self.graph[u] = set([])
        self.graph[u].add(v)

    # Perform DFS to traverse the adjacency list using recursion
    def dfs(self, s) -> List[int]:
        if s in self.visited:
            return
        self.visited.add(s)
        self.connected_list.append(s)
        # print(s)
        if s in self.graph: # This line only used for directed graph
            for i in self.graph[s]:
                self.dfs(i)
        # Print the group of connected vertices
        for i in self.connected_list:
            print(i, end=' ')
        print()
    
    # Findout the connected components
    def connected_components(self) -> int:
        count = 0
        for i in self.graph:
            if i in self.visited:
                continue
            count += 1
            self.connected_list = []
            self.dfs(i)
        return count
    

obj = Graph_DFS()
obj.adjacency_list(0, 1)
obj.adjacency_list(1, 2)
obj.adjacency_list(3, 4)
obj.adjacency_list(4, 5)
print(obj.connected_components())