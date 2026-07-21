import tkinter as tk
from collections import deque

import networkx as nx


def bfs_steps(graph, start):
    visited = {start}
    queue = deque([start])

    yield {
        "action": "discover",
        "node": start
    }

    while queue:
        current = queue.popleft()

        yield {
            "action": "visit",
            "node": current
        }

        for neighbor in graph.neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

                yield {
                    "action": "discover",
                    "node": neighbor,
                    "from": current
                }


class GraphVisualizer:
    NODE_RADIUS = 22

    def __init__(self, root):
        self.root = root
        self.root.title("Graph Algorithm Visualizer")

        self.graph = nx.Graph()
        self.positions = {}

        self.node_count = 0
        self.selected_node = None
        self.algorithm_steps = None
        self.animation_running = False

        self.create_controls()

        self.canvas = tk.Canvas(
            root,
            width=800,
            height=600,
            background="white"
        )
        self.canvas.pack()

        self.canvas.bind("<Button-1>", self.handle_click)

    def create_controls(self):
        controls = tk.Frame(self.root)
        controls.pack(fill="x")

        tk.Button(
            controls,
            text="Run BFS",
            command=self.start_bfs
        ).pack(side="left", padx=5, pady=5)

        tk.Button(
            controls,
            text="Reset Colors",
            command=self.reset_colors
        ).pack(side="left", padx=5, pady=5)

        tk.Button(
            controls,
            text="Clear Graph",
            command=self.clear_graph
        ).pack(side="left", padx=5, pady=5)

    def handle_click(self, event):
        if self.animation_running:
            return

        clicked_node = self.get_clicked_node(event.x, event.y)

        if clicked_node is None:
            self.create_node(event.x, event.y)
        else:
            self.select_node(clicked_node)

    def create_node(self, x, y):
        node = str(self.node_count)
        self.node_count += 1

        self.graph.add_node(node)
        self.positions[node] = (x, y)

        radius = self.NODE_RADIUS

        self.canvas.create_oval(
            x - radius,
            y - radius,
            x + radius,
            y + radius,
            fill="lightgray",
            outline="black",
            width=2,
            tags=(f"node_{node}", "node")
        )

        self.canvas.create_text(
            x,
            y,
            text=node,
            font=("Arial", 12, "bold"),
            tags=(f"label_{node}", "label")
        )

    def get_clicked_node(self, x, y):
        for node, position in self.positions.items():
            node_x, node_y = position

            distance_squared = (
                (x - node_x) ** 2
                + (y - node_y) ** 2
            )

            if distance_squared <= self.NODE_RADIUS ** 2:
                return node

        return None

    def select_node(self, node):
        if self.selected_node is None:
            self.selected_node = node
            self.set_node_color(node, "yellow")
            return

        first_node = self.selected_node
        second_node = node

        if first_node != second_node:
            self.add_edge(first_node, second_node)

        self.set_node_color(first_node, "lightgray")
        self.selected_node = None

    def add_edge(self, first_node, second_node):
        if self.graph.has_edge(first_node, second_node):
            return

        self.graph.add_edge(first_node, second_node)

        x1, y1 = self.positions[first_node]
        x2, y2 = self.positions[second_node]

        self.canvas.create_line(
            x1,
            y1,
            x2,
            y2,
            width=2,
            tags=(
                "edge",
                f"edge_{first_node}_{second_node}"
            )
        )

        self.canvas.tag_raise("node")
        self.canvas.tag_raise("label")

    def start_bfs(self):
        if self.animation_running or not self.graph.nodes:
            return

        self.reset_colors()

        # For now, BFS starts from node 0.
        start_node = next(iter(self.graph.nodes))

        self.algorithm_steps = iter(
            bfs_steps(self.graph, start_node)
        )

        self.animation_running = True
        self.show_next_step()

    def show_next_step(self):
        try:
            step = next(self.algorithm_steps)
        except StopIteration:
            self.animation_running = False
            return

        if step["action"] == "discover":
            self.set_node_color(step["node"], "orange")

        elif step["action"] == "visit":
            self.set_node_color(step["node"], "lightgreen")

        self.root.after(700, self.show_next_step)

    def set_node_color(self, node, color):
        self.canvas.itemconfig(
            f"node_{node}",
            fill=color
        )

    def reset_colors(self):
        if self.animation_running:
            return

        for node in self.graph.nodes:
            self.set_node_color(node, "lightgray")

        self.selected_node = None

    def clear_graph(self):
        if self.animation_running:
            return

        self.graph.clear()
        self.positions.clear()
        self.canvas.delete("all")

        self.node_count = 0
        self.selected_node = None


def main():
    root = tk.Tk()
    GraphVisualizer(root)
    root.mainloop()


if __name__ == "__main__":
    main()