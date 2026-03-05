from collections import deque
import matplotlib.pyplot as plt
import networkx as nx
class Graph:
    def __init__(self):
        self.graph = {}
    def addVertex(self, vertex):
        self.graph[vertex] = deque()

    def addEdge(self , u , v):
        if v not in self.graph[u]:
            self.graph[u].append(v)
        if u not in self.graph[v]:
            self.graph[v].append(u)
    def printGraph(self):
        for vertex, neighbors in self.graph.items():
            print(f"{vertex} :{list(neighbors)}")

# # List of vertices and edges

vertices = ["Seattle", "San Francisco", "Los Angeles", "Denver", 
            "Kansas City", "Chicago", "Boston", "New York", 
            "Atlanta", "Miami", "Dallas", "Houston"]

edges = [
    [0, 1], [0, 3], [0, 5],            # Seattle - San Francisco, Denver, Chicago
    [1, 2], [1, 3],                    # San Francisco - Los Angeles, Denver
    [2, 3], [2, 4], [2, 10],           # Los Angeles - Denver, Kansas City, Dallas
    [3, 4], [3, 5],                    # Denver - Kansas City, Chicago
    [4, 5], [4, 7], [4, 8], [4, 10],   # Kansas City - Chicago, New York, Atlanta, Dallas
    [5, 6], [5, 7],                    # Chicago - Boston, New York
    [6, 7],                            # Boston - New York
    [7, 8],                            # New York - Atlanta
    [8, 9], [8, 10], [8, 11],          # Atlanta - Miami, Dallas, Houston
    [9, 11],                           # Miami - Houston
    [10, 11]                           # Dallas - Houston
]
    
# g = Graph()
# for vertex in vertices:
#     g.addVertex(vertex)

# for edge in edges:
#     g.addEdge(vertices[edge[0]], vertices[edge[1]])
# print("Graph representation:")
# g.printGraph()

g = nx.Graph()
g.add_nodes_from(vertices)
nx_edges = [(vertices[u], vertices[v]) for u, v in edges]
g.add_edges_from(nx_edges)

nx.draw(g, with_labels=True, node_color='lightblue', node_size=2000, font_size=10)
plt.title("Graph Visualization")
plt.show()
