import tkinter as tk
import networkx as nx

graph = nx.Graph()

graph.add_node("A")
graph.add_node("B")
graph.add_edge("A", "B")

def bfs (graph, start):
    visited = {start}
    queue = [start]
    order = []

    while queue:
        curr = queue.pop(0)
        order.append(curr)

        for neighbor in graph.neighbors(curr):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
            
    return order

class TraversalStudio:
    NODE_RADIUS = 20

    def __init__(self, root):
        self.root = root
        self.root.title("Traversal Studio")

        self.canvas = tk.Canvas(
            root,
            width=800,
            height=600,
            background="white"
        )
        self.canvas.pack()

        self.graph = nx.Graph()
        self.positions = {}
        self.node_count = 0
        self.canvas.bind("<Button-1>", self.add_node)

    def add_node(self, event):
        node_name = str(self.node_count)
        self.node_count += 1

        self.graph.add_node(node_name)
        self.positions[node_name] = (event.x, event.y)

        radius = self.NODE_RADIUS

        self.canvas.create_oval(
             event.x - radius,
             event.y - radius,
             event.x + radius,
             event.y + radius,
             fill="lightgray",
             tags=(f"node_name{node_name}", "node")
        )

        self.canvas.create_text(
            event.x - radius,
            event.y - radius,
            text=node_name,
            tags=(f"label_{node_name}", "label")
        )
    
def main():
        root = tk.Tk()
        TraversalStudio(root)
        root.mainloop()

if __name__ == "__main__":
        main()

