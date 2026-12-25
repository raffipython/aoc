import os
import sys
from pprint import pprint as p

i = 'test'
i = 'test2'
i = 'real'

with open(i, 'r') as fd:
    f = fd.read()
    lines = f.split('\n')

#print(lines)

directions = lines[0]

grid = []

# 8192
# 16384 + 1 = 16385
# 8

grid_size = 16384
for xx in range(grid_size):
    x = []

    for yy in range(grid_size):
        x.append([])

    grid.append(x)

#p(grid)

current_santa = (grid_size/2, grid_size/2)
current_robot = (grid_size/2, grid_size/2)

visited = []

counter = 0 
for d in directions:
    
    if d == ">":
        temp_current = current
        x = temp_current[0] + 1
        y = temp_current[1]

    elif d == "<":
        temp_current = current
        x = temp_current[0] - 1
        y = temp_current[1]

    elif d == "^":
        temp_current = current
        x = temp_current[0]
        y = temp_current[1] + 1

    elif d == "v":
        temp_current = current
        x = temp_current[0]
        y = temp_current[1] - 1

    current = (int(x), int(y))
    
    #print(current)
    visited.append(current)


visited = set(visited)
print(visited)

print(len(visited))
# 2 is wrong :)

# 2572 correct
















