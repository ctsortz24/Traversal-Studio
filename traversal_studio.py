import tkinter as tk
import inspect
import algorithms

print("Algorithms file:", algorithms.__file__)
print("BFS signature:", inspect.signature(algorithms.bfs_steps))
print("DFS signature:", inspect.signature(algorithms.dfs_steps))

from algorithms import bfs_steps, dfs_steps
from graph_model import GraphModel


class TraversalStudio:
    NODE_RADIUS = 22

    DEFAULT_NODE_COLOR = "lightgray"
    SELECTED_NODE_COLOR = "yellow"
    START_NODE_COLOR = "lightblue"
    TARGET_NODE_COLOR = "orange"
    DISCOVERED_NODE_COLOR = "yellow"
    VISITED_NODE_COLOR = "lightgreen"

    ANIMATION_DELAY = 600

    def __init__(self, root):
        self.root = root
        self.root.title("Traversal Studio")
        self.root.geometry("1100x700")

        self.model = GraphModel()

        self.selected_node = None
        self.start_node = None
        self.target_node = None

        self.algorithm_steps = None
        self.animation_running = False
        self.paused = False

        # Available modes:
        # edit, set_start, set_target
        self.mode = "edit"

        self.create_controls()
        self.create_main_layout()

    # ---------------------------------------------------------
    # Interface creation
    # ---------------------------------------------------------

    def create_controls(self):
        controls = tk.Frame(self.root)
        controls.pack(fill="x", padx=10, pady=(10, 0))

        tk.Button(
            controls,
            text="Run BFS",
            command=self.start_bfs
        ).pack(side="left", padx=5, pady=5)

        tk.Button(
            controls,
            text="Run DFS",
            command=self.start_dfs
        ).pack(side="left", padx=5, pady=5)

        tk.Button(
            controls,
            text="Set Start",
            command=self.enter_start_mode
        ).pack(side="left", padx=5, pady=5)

        tk.Button(
            controls,
            text="Set Target",
            command=self.enter_target_mode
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

    def create_main_layout(self):
        self.main_frame = tk.Frame(self.root)

        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.canvas = tk.Canvas(
            self.main_frame,
            width=800,
            height=600,
            bg="white",
            highlightthickness=1,
            highlightbackground="gray"
        )

        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.canvas.bind(
            "<Button-1>",
            self.handle_click
        )

        self.create_algorithm_panel()

    def create_algorithm_panel(self):
        self.algorithm_panel = tk.Frame(
            self.main_frame,
            width=280,
            relief="groove",
            borderwidth=2
        )

        self.algorithm_panel.pack(
            side="right",
            fill="y",
            padx=(10, 0)
        )

        self.algorithm_panel.pack_propagate(False)

        title_label = tk.Label(
            self.algorithm_panel,
            text="Algorithm Information",
            font=("Arial", 15, "bold")
        )

        title_label.pack(
            pady=(15, 10)
        )

        separator = tk.Frame(
            self.algorithm_panel,
            height=2,
            bg="gray"
        )

        separator.pack(
            fill="x",
            padx=10,
            pady=(0, 10)
        )

        self.algorithm_label = tk.Label(
            self.algorithm_panel,
            text="Algorithm: None",
            anchor="w"
        )

        self.algorithm_label.pack(
            fill="x",
            padx=15,
            pady=4
        )

        self.start_label = tk.Label(
            self.algorithm_panel,
            text="Start Node: None",
            anchor="w"
        )

        self.start_label.pack(
            fill="x",
            padx=15,
            pady=4
        )

        self.target_label = tk.Label(
            self.algorithm_panel,
            text="Target Node: None",
            anchor="w"
        )

        self.target_label.pack(
            fill="x",
            padx=15,
            pady=4
        )

        self.current_node_label = tk.Label(
            self.algorithm_panel,
            text="Current Node: None",
            anchor="w"
        )

        self.current_node_label.pack(
            fill="x",
            padx=15,
            pady=4
        )

        self.structure_label = tk.Label(
            self.algorithm_panel,
            text="Queue/Stack: []",
            anchor="w",
            justify="left",
            wraplength=245
        )

        self.structure_label.pack(
            fill="x",
            padx=15,
            pady=4
        )

        self.visited_label = tk.Label(
            self.algorithm_panel,
            text="Visited: []",
            anchor="w",
            justify="left",
            wraplength=245
        )

        self.visited_label.pack(
            fill="x",
            padx=15,
            pady=4
        )

        self.status_label = tk.Label(
            self.algorithm_panel,
            text="Status: Ready",
            anchor="w",
            justify="left",
            wraplength=245
        )

        self.status_label.pack(
            fill="x",
            padx=15,
            pady=4
        )

        result_title = tk.Label(
            self.algorithm_panel,
            text="Search Result",
            font=("Arial", 12, "bold")
        )

        result_title.pack(
            anchor="w",
            padx=15,
            pady=(20, 5)
        )

        self.result_text = tk.Text(
            self.algorithm_panel,
            height=10,
            width=30,
            wrap="word"
        )

        self.result_text.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 15)
        )

        self.set_result_text(
            "No search has been performed."
        )

    # ---------------------------------------------------------
    # Editing modes
    # ---------------------------------------------------------

    def enter_start_mode(self):
        if self.animation_running:
            return

        self.mode = "set_start"

        self.status_label.config(
            text="Status: Click a node to set the start node."
        )

    def enter_target_mode(self):
        if self.animation_running:
            return

        self.mode = "set_target"

        self.status_label.config(
            text="Status: Click a node to set the target node."
        )

    # ---------------------------------------------------------
    # Canvas interaction
    # ---------------------------------------------------------

    def handle_click(self, event):
        if self.animation_running:
            return

        clicked_node = self.get_clicked_node(
            event.x,
            event.y
        )

        if clicked_node is None:
            if self.mode == "edit":
                self.create_node(
                    event.x,
                    event.y
                )

            return

        if self.mode == "set_start":
            self.set_start_node(clicked_node)

        elif self.mode == "set_target":
            self.set_target_node(clicked_node)

        else:
            self.select_node(clicked_node)

    def create_node(self, x, y):
        node = self.model.add_node(x, y)

        radius = self.NODE_RADIUS

        self.canvas.create_oval(
            x - radius,
            y - radius,
            x + radius,
            y + radius,
            fill=self.DEFAULT_NODE_COLOR,
            outline="black",
            width=2,
            tags=(
                f"node_{node}",
                "node"
            )
        )

        self.canvas.create_text(
            x,
            y,
            text=str(node),
            font=("Arial", 12, "bold"),
            tags=(
                f"label_{node}",
                "label"
            )
        )

        self.status_label.config(
            text=f"Status: Node {node} created."
        )

    def get_clicked_node(self, x, y):
        for node in self.model.get_nodes():
            node_x, node_y = self.model.get_position(node)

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
            self.refresh_node_colors()

            self.status_label.config(
                text=(
                    f"Status: Node {node} selected. "
                    f"Click another node to create an edge."
                )
            )

            return

        first_node = self.selected_node
        second_node = node

        if first_node != second_node:
            self.create_edge(
                first_node,
                second_node
            )

        self.selected_node = None
        self.refresh_node_colors()

    def create_edge(self, first_node, second_node):
        edge_was_added = self.model.add_edge(
            first_node,
            second_node
        )

        if not edge_was_added:
            self.status_label.config(
                text="Status: That edge already exists."
            )
            return

        x1, y1 = self.model.get_position(first_node)
        x2, y2 = self.model.get_position(second_node)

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

        self.canvas.tag_lower("edge")

        self.status_label.config(
            text=(
                f"Status: Edge created between "
                f"{first_node} and {second_node}."
            )
        )

    # ---------------------------------------------------------
    # Start and target selection
    # ---------------------------------------------------------

    def set_start_node(self, node):
        self.start_node = node
        self.mode = "edit"

        self.start_label.config(
            text=f"Start Node: {node}"
        )

        self.status_label.config(
            text=f"Status: Node {node} selected as the start."
        )

        self.refresh_node_colors()

    def set_target_node(self, node):
        self.target_node = node
        self.mode = "edit"

        self.target_label.config(
            text=f"Target Node: {node}"
        )

        self.status_label.config(
            text=f"Status: Node {node} selected as the target."
        )

        self.refresh_node_colors()

    # ---------------------------------------------------------
    # Search algorithms
    # ---------------------------------------------------------

    def start_bfs(self):
        if not self.prepare_search():
            return

        self.algorithm_label.config(
            text="Algorithm: Breadth-First Search"
        )

        self.structure_label.config(
            text="Queue: []"
        )

        self.status_label.config(
            text="Status: BFS is running..."
        )

        self.algorithm_steps = iter(
            bfs_steps(
                self.model,
                self.start_node,
                self.target_node
            )
        )

        self.animation_running = True
        self.run_next_step()

    def start_dfs(self):
        if not self.prepare_search():
            return

        self.algorithm_label.config(
            text="Algorithm: Depth-First Search"
        )

        self.structure_label.config(
            text="Stack: []"
        )

        self.status_label.config(
            text="Status: DFS is running..."
        )

        self.algorithm_steps = iter(
            dfs_steps(
                self.model,
                self.start_node,
                self.target_node
            )
        )

        self.animation_running = True
        self.run_next_step()

    def prepare_search(self):
        if self.animation_running:
            self.status_label.config(
                text="Status: An algorithm is already running."
            )
            return False

        if self.start_node is None:
            self.status_label.config(
                text="Status: Select a start node first."
            )
            return False

        if self.target_node is None:
            self.status_label.config(
                text="Status: Select a target node first."
            )
            return False

        self.selected_node = None
        self.paused = False

        self.reset_algorithm_colors()

        self.current_node_label.config(
            text="Current Node: None"
        )

        self.visited_label.config(
            text="Visited: []"
        )

        self.set_result_text(
            "Search is currently running..."
        )

        return True

    def run_next_step(self):
        if not self.animation_running:
            return

        if self.paused:
            return

        try:
            step = next(self.algorithm_steps)
            self.process_step(step)

            if self.animation_running:
                self.root.after(
                    self.ANIMATION_DELAY,
                    self.run_next_step
                )

        except StopIteration:
            self.animation_running = False

            self.status_label.config(
                text="Status: Search finished."
            )

    def process_step(self, step):
        action = step.get("action")

        if "node" in step:
            self.current_node_label.config(
                text=f"Current Node: {step['node']}"
            )

        if "queue" in step:
            self.structure_label.config(
                text=f"Queue: {step['queue']}"
            )

        elif "stack" in step:
            self.structure_label.config(
                text=f"Stack: {step['stack']}"
            )

        if "visited" in step:
            self.visited_label.config(
                text=f"Visited: {step['visited']}"
            )

        if action == "discover":
            node = step["node"]

            if node not in (
                self.start_node,
                self.target_node
            ):
                self.set_node_color(
                    node,
                    self.DISCOVERED_NODE_COLOR
                )

        elif action == "visit":
            node = step["node"]

            if node not in (
                self.start_node,
                self.target_node
            ):
                self.set_node_color(
                    node,
                    self.VISITED_NODE_COLOR
                )

        elif action == "search_complete":
            self.display_search_result(
                step["result"]
            )

    # ---------------------------------------------------------
    # Result display
    # ---------------------------------------------------------

    def display_search_result(self, result):
        self.animation_running = False

        visited_order = result.get(
            "visited_order",
            []
        )

        visited_text = " -> ".join(
            str(node)
            for node in visited_order
        )

        if result.get("found", False):
            path = result.get("path", [])

            path_text = " -> ".join(
                str(node)
                for node in path
            )

            output = (
                f"Algorithm: {result['algorithm']}\n\n"
                f"Target found: Yes\n\n"
                f"Start: {result['start']}\n"
                f"Target: {result['target']}\n\n"
                f"Path:\n{path_text}\n\n"
                f"Visited order:\n{visited_text}\n\n"
                f"Nodes visited: {len(visited_order)}"
            )

            if result.get("cost") is not None:
                output += (
                    f"\n\nTotal cost: "
                    f"{result['cost']}"
                )

            self.status_label.config(
                text="Status: Target found."
            )

            self.highlight_result_path(path)

        else:
            output = (
                f"Algorithm: {result['algorithm']}\n\n"
                f"Target found: No\n\n"
                f"Start: {result['start']}\n"
                f"Target: {result['target']}\n\n"
                f"Visited order:\n{visited_text}\n\n"
                f"Nodes visited: {len(visited_order)}"
            )

            self.status_label.config(
                text="Status: Target could not be found."
            )

        self.set_result_text(output)
        print(output)

    def highlight_result_path(self, path):
        for node in path:
            if node == self.start_node:
                self.set_node_color(
                    node,
                    self.START_NODE_COLOR
                )

            elif node == self.target_node:
                self.set_node_color(
                    node,
                    self.TARGET_NODE_COLOR
                )

            else:
                self.set_node_color(
                    node,
                    "cyan"
                )

    def set_result_text(self, text):
        self.result_text.config(
            state="normal"
        )

        self.result_text.delete(
            "1.0",
            tk.END
        )

        self.result_text.insert(
            "1.0",
            text
        )

        self.result_text.config(
            state="disabled"
        )

    # ---------------------------------------------------------
    # Colors and reset functions
    # ---------------------------------------------------------

    def set_node_color(self, node, color):
        self.canvas.itemconfig(
            f"node_{node}",
            fill=color
        )

    def refresh_node_colors(self):
        for node in self.model.get_nodes():
            color = self.DEFAULT_NODE_COLOR

            if node == self.start_node:
                color = self.START_NODE_COLOR

            if node == self.target_node:
                color = self.TARGET_NODE_COLOR

            if node == self.selected_node:
                color = self.SELECTED_NODE_COLOR

            self.set_node_color(
                node,
                color
            )

    def reset_algorithm_colors(self):
        for node in self.model.get_nodes():
            if node == self.start_node:
                color = self.START_NODE_COLOR

            elif node == self.target_node:
                color = self.TARGET_NODE_COLOR

            else:
                color = self.DEFAULT_NODE_COLOR

            self.set_node_color(
                node,
                color
            )

    def reset_colors(self):
        if self.animation_running:
            return

        self.selected_node = None
        self.algorithm_steps = None
        self.paused = False
        self.mode = "edit"

        self.reset_algorithm_colors()
        self.reset_algorithm_panel()

    def reset_algorithm_panel(self):
        self.algorithm_label.config(
            text="Algorithm: None"
        )

        self.start_label.config(
            text=f"Start Node: {self.start_node}"
        )

        self.target_label.config(
            text=f"Target Node: {self.target_node}"
        )

        self.current_node_label.config(
            text="Current Node: None"
        )

        self.structure_label.config(
            text="Queue/Stack: []"
        )

        self.visited_label.config(
            text="Visited: []"
        )

        self.status_label.config(
            text="Status: Ready"
        )

        self.set_result_text(
            "No search has been performed."
        )

    def clear_graph(self):
        if self.animation_running:
            return

        self.model.clear()
        self.canvas.delete("all")

        self.selected_node = None
        self.start_node = None
        self.target_node = None

        self.algorithm_steps = None
        self.paused = False
        self.mode = "edit"

        self.reset_algorithm_panel()
