\# Traversal Studio



Traversal Studio is an interactive graph algorithm visualizer built with Python and Tkinter. Users can construct custom graphs, select start and target nodes, and watch graph traversal algorithms execute step-by-step in real time.



The goal of the project is to provide an educational environment for learning graph theory and algorithm behavior through visualization.



\---



\## Features



\### Graph Editor

\- Create nodes by clicking on the canvas

\- Connect nodes with edges

\- Prevent duplicate edges

\- Clear and rebuild graphs instantly



\### Search Algorithms

\- Breadth-First Search (BFS)

\- Depth-First Search (DFS)



\### Interactive Visualization

\- Animated traversal

\- Color-coded node states

\- Start node selection

\- Target node selection

\- Queue/Stack visualization

\- Current node display

\- Visited node tracking



\### Search Results

\- Algorithm used

\- Start node

\- Target node

\- Target found / not found

\- Traversal path

\- Order of visited nodes



\---



\## Technologies



\- Python

\- Tkinter

\- NetworkX



\---



\## Project Structure



```

Traversal Studio/

│

├── main.py

├── traversal\_studio.py

├── algorithms.py

├── graph\_model.py

├── README.md

└── requirements.txt

```



\---



\## Architecture



\### traversal\_studio.py



Responsible for



\- User Interface

\- Canvas rendering

\- Animation

\- User interaction

\- Visualization



\### graph\_model.py



Responsible for



\- Graph storage

\- Node positions

\- Edge creation

\- Neighbor lookup



\### algorithms.py



Responsible for



\- Breadth-First Search

\- Depth-First Search

\- Path reconstruction

\- Search result generation



\---



\## Current Algorithms



\- Breadth-First Search

\- Depth-First Search



\---



\## Planned Features



\- Dijkstra's Algorithm

\- A\* Search

\- Prim's Algorithm

\- Kruskal's Algorithm

\- Topological Sort

\- Bellman-Ford

\- Bidirectional Search



\---



\## Future Improvements



\- Weighted graphs

\- Directed graphs

\- Edge labels

\- Adjustable animation speed

\- Pause / Resume

\- Step-by-step execution

\- Graph import/export

\- Save and load graphs

\- Random graph generation

\- Dark mode

\- Statistics panel

\- Complexity analysis

\- Performance metrics



\---



\## Installation



```bash

git clone https://github.com/yourusername/Traversal-Studio.git



cd Traversal-Studio



pip install -r requirements.txt



python main.py

```



\---



\## License



MIT License

