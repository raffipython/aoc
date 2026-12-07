import os
import itertools
import math
from pprint import pprint as p


#i = 'test'
i = 'real'

with open(i, 'r') as fd:
    f = fd.read() 


edges = []

for line in f.split("\n"):
    #print(line)
    items = line.split("-")
    #print(items)
    start = items[0]
    end_list = items[1]
    for end in end_list.split(","):
        #print(start, end)
        edges.append((start, end))
        #edges.append((end, start))



print(sorted(edges))

# find corner
counter = {}

for i in edges:
    if i[0] not in counter.keys():
        counter.update({i[0]:1})
    else:
        old = counter.get(i[0])
        new = old + 1
        counter.update({i[0]:new})

p(counter)

corner = []
for i in counter.keys():
    v = counter.get(i)
    if v == 2:
        corner.append(i)


#print(corner)
# ['146', '494', '272', '1222']
# ['7', '4', '2', '3']

# test = 12
# real = 3280
# 3280 / 2 = 1640
# 41 * 40
# so 41 x 41 grid
# should be 39 edge nodes times 4 = 156
# edges are : python3 solve.py |tr "," "\n" | sort -k 2 | grep ": 3"

r = 3
if i == "real":
    r = 41
real_grid = []
for i in range(r):
    ii = []
    for j in range(r):
        ii.append([])
    real_grid.append(ii)


######################################


import networkx as nx
from pyvis.network import Network
from collections import Counter


GRID_SIZE = 41
SPACING = 100

# Build undirected graph
G = nx.Graph()
G.add_edges_from(edges)

# ==========================================
# Validate graph
# ==========================================

print("[+] Nodes:", G.number_of_nodes())
print("[+] Edges:", G.number_of_edges())
print("[+] Degree distribution:", Counter(dict(G.degree()).values()))

if G.number_of_nodes() != GRID_SIZE ** 2:
    raise ValueError("Unexpected number of nodes")

if not nx.is_connected(G):
    raise ValueError("Graph is disconnected")

# ==========================================
# Identify corners
# ==========================================

corners = [
    node for node, degree in G.degree()
    if degree == 2
]

print("[+] Corner nodes:", corners)

if len(corners) != 4:
    raise ValueError("Expected exactly four corners")

# Select first corner as top-left
corner_a = corners[0]

# Calculate distances from corner A
dist_a = nx.single_source_shortest_path_length(
    G, corner_a
)

# Find an adjacent corner
corner_b = next(
    (
        node for node in corners
        if dist_a[node] == GRID_SIZE - 1
    ),
    None
)

if corner_b is None:
    raise ValueError("Could not locate adjacent corner")

dist_b = nx.single_source_shortest_path_length(
    G, corner_b
)

print("[+] Top-left corner:", corner_a)
print("[+] Top-right corner:", corner_b)

# ==========================================
# Reconstruct coordinates
# ==========================================

positions = {}

for node in G.nodes:

    da = dist_a[node]
    db = dist_b[node]

    numerator = da - db + GRID_SIZE - 1

    if numerator % 2 != 0:
        raise ValueError(f"Invalid coordinate: {node}")

    x = numerator // 2
    y = da - x

    if not (0 <= x < GRID_SIZE and 0 <= y < GRID_SIZE):
        raise ValueError(f"Out of bounds: {node}")

    positions[node] = (x, y)

# Validate coordinate uniqueness
if len(set(positions.values())) != len(positions):
    raise ValueError("Overlapping grid coordinates")

# Validate that every edge connects adjacent cells
for a, b in G.edges:

    x1, y1 = positions[a]
    x2, y2 = positions[b]

    distance = abs(x1 - x2) + abs(y1 - y2)

    if distance != 1:
        raise ValueError(f"Invalid grid edge: {a} -> {b}")

expected_edges = 2 * GRID_SIZE * (GRID_SIZE - 1)

if G.number_of_edges() != expected_edges:
    raise ValueError("Grid has missing edges")

print("[+] Grid successfully reconstructed!")

# ==========================================
# Render interactive graph
# ==========================================

net = Network(
    height="95vh",
    width="100%",
    directed=False,
    bgcolor="#ffffff",
    font_color="#000000"
)

node_ids = {
    node: i for i, node in enumerate(G.nodes)
}

for node, (x, y) in positions.items():

    degree = G.degree(node)

    if degree == 2:
        color = "#dc5555"
    elif degree == 3:
        color = "#e4ad42"
    else:
        color = "#518dcc"

    net.add_node(
        node_ids[node],
        label=str(node),
        title=(
            f"Node: {node}<br>"
            f"Coordinates: ({x}, {y})<br>"
            f"Connections: {degree}"
        ),
        x=x * SPACING,
        y=y * SPACING,
        color=color,
        size=12,
        physics=False,
        fixed=False,
        shape="dot"
    )

for source, destination in G.edges:

    net.add_edge(
        node_ids[source],
        node_ids[destination],
        color="#999999",
        width=1
    )

net.set_options("""
{
    "physics": {
        "enabled": false
    },
    "interaction": {
        "dragNodes": true,
        "dragView": true,
        "zoomView": true,
        "hover": true,
        "hideEdgesOnDrag": true,
        "hideEdgesOnZoom": true
    },
    "edges": {
        "smooth": false
    }
}
""")

net.write_html("graph.html", open_browser=True)

print("[+] Graph saved to graph.html")


#### in ASCII


import networkx as nx



GRID_SIZE = 41
SHOW_LABELS = True

G = nx.Graph()
G.add_edges_from(edges)

# Find the four corners
corners = [n for n, d in G.degree() if d == 2]

if len(corners) != 4:
    raise ValueError(f"Expected 4 corners, found {len(corners)}")

# Select top-left corner
corner_a = corners[0]

dist_a = nx.single_source_shortest_path_length(G, corner_a)

# Select top-right corner
corner_b = next(
    n for n in corners
    if dist_a[n] == GRID_SIZE - 1
)

dist_b = nx.single_source_shortest_path_length(G, corner_b)

# Reconstruct grid
grid = [[None] * GRID_SIZE for _ in range(GRID_SIZE)]
positions = {}

for node in G.nodes:
    x = (dist_a[node] - dist_b[node] + GRID_SIZE - 1) // 2
    y = dist_a[node] - x

    grid[y][x] = node
    positions[node] = (x, y)

# Determine node label width
width = max(len(str(n)) for n in G.nodes) if SHOW_LABELS else 1

lines = []

# Render ASCII graph
for y in range(GRID_SIZE):

    horizontal = ""
    vertical = ""

    for x in range(GRID_SIZE):

        node = grid[y][x]

        label = str(node) if SHOW_LABELS else "o"

        horizontal += label.center(width)

        # Horizontal connections
        if x < GRID_SIZE - 1:
            neighbor = grid[y][x + 1]

            if G.has_edge(node, neighbor):
                horizontal += "---"
            else:
                horizontal += "   "

        # Vertical connections
        if y < GRID_SIZE - 1:
            neighbor = grid[y + 1][x]

            if G.has_edge(node, neighbor):
                vertical += "|".center(width)
            else:
                vertical += " " * width

            if x < GRID_SIZE - 1:
                vertical += "   "

    lines.append(horizontal)

    if y < GRID_SIZE - 1:
        lines.append(vertical)

output = "\n".join(lines)

print(output)

# Save ASCII graph to a text file
with open("graph.txt", "w") as f:
    f.write(output + "\n")


# use math to rotate 90 degrees the nodes and 27,15 becomes 35,39

