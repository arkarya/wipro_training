class Graph:
    def __init__(self):
        self.graph = {}

    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []
            print(f"{vertex} added successfully")
        else:
            print(f"Vertex -> {vertex} already exists")

    def add_edge(self, vertex1, vertex2):
        if vertex1 not in self.graph:
            print(f"{vertex1} not in graph")
            return
        if vertex2 not in self.graph:
            print(f"{vertex2} not in graph")
            return

        self.graph[vertex1].append(vertex2)
        self.graph[vertex2].append(vertex1)
        print(f"Edge added between {vertex1} -> {vertex2}")


    def display(self):
        print("")
        for vertex in self.graph:
            print(f"{vertex} : {self.graph[vertex]}")


def main():
    graph = Graph()
    graph.add_vertex('a')