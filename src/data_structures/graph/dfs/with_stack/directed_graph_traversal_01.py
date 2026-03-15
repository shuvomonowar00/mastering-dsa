# Example of directed graph
class Graph:
    def __init__(self):
        self.graph = {}
        self.visited = set([])
        # self.stack = []
    
    # Add vertices with adjacent vertices in a graph
    def add(self, u, v):
        if u not in self.graph:
            self.graph[u] = set([])
        self.graph[u].add(v)
    
    # Traverse each vertices with each adjacent vertices with stack
    # def traverse(self, start):
    #     self.stack = [start]
    #     while self.stack:
    #         top = self.stack.pop()
    #         self.visited.add(top)
    #         print(top)
    #         # Iteration over the adjacent vertices
    #         if top in self.graph:
    #             for i in self.graph[top]:
    #                 if i in self.visited:
    #                     continue
    #                 self.stack.append(i)

    # Traverse each vertices with each adjacent vertices with recursion
    def traverse(self, start):
        if start in self.visited:
            return
        self.visited.add(start)
        print(start)
        # Iteration over the adjacent vertices
        if start in self.graph:
            for i in self.graph[start]:
                self.traverse(i)


obj = Graph()
obj.add(0, 3)
obj.add(0, 1)
obj.add(1, 2)
obj.add(2, 4)
obj.traverse(0)


