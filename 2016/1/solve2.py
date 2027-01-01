import os
import sys
from pprint import pprint as p

i = 'test4'
#i = 'real'

with open(i, 'r') as fd:
    f = fd.read()
    lines = f.split(',')

directions = [i.strip() for i in lines]
print(directions)

grid = []

grid_size = 10
for xx in range(grid_size):
    x = []

    for yy in range(grid_size):
        x.append([])

    grid.append(x)

#p(grid)

current = (int(grid_size/2), int(grid_size/2))
current = (0,0)
intial = current
facing  = 1 
# 1 = north , 2 = east , 3 = south , 4 = west
visited = []

for d in directions:
    print("-------")
    print(d)
    direction = d[0]
    distance = int(d[1:])

    print(direction)
    print(distance)

    temp_current = current
    x = temp_current[0]
    y = temp_current[1]       


    if facing == 1:
        if direction == "R":
            for i in range(x, distance):
                print(i, y)
            x = x + distance
            facing = 2
        elif direction == "L":
            x = x - distance
            for i in range(x, distance, -1):
                print(i, y)
            facing = 4

    elif facing == 2:
        if direction == "R":
            for i in range(y, distance, -1):
                print(x, i)
            y = y - distance
            facing = 3
        elif direction == "L":
            for i in range(y, distance):
                print(x, i)
            y = y + distance
            facing = 1

    elif facing == 3:
        if direction == "R":
            for i in range(x, distance, -1):
                print(i, y)
            x = x - distance
            facing = 4
        elif direction == "L":
            for i in range(x, distance):
                print(i, y)
            x = x + distance
            facing = 2

    elif facing == 4:
        if direction == "R":
            for i in range(y, distance):
                print(x, i)
            y = y + distance
            facing = 1
        elif direction == "L":
            for i in range(y, distance, -1):
                print(x, i)
            y = y - distance
            facing = 3

    current = (x, y)
    print(current)
    
    if current in visited:
        print("!!!!!!!!")
        print(x, y)
        sys.exit(1)
    else:
        visited.append((x, y))

print("+++++++")
print(intial)
print(current)


# part 2: 
# 4 is wrong
# 317 is too high
# 313 is too high
# need to track EVERY point as passing.



