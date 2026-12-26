import os
import sys
from pprint import pprint as p

i = 'test'
i = 'test3'
i = 'real'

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
            x = x + distance
            facing = 2
        elif direction == "L":
            x = x - distance
            facing = 4

    elif facing == 2:
        if direction == "R":
            y = y - distance
            facing = 3
        elif direction == "L":
            y = y + distance
            facing = 1

    elif facing == 3:
        if direction == "R":
            x = x - distance
            facing = 4
        elif direction == "L":
            x = x + distance
            facing = 2

    elif facing == 4:
        if direction == "R":
            y = y + distance
            facing = 1
        elif direction == "L":
            y = y - distance
            facing = 3

    current = (x, y)
    print(current)
    


print("+++++++")
print(intial)
print(current)



# 158 too low
# 353

# part 2: 
# 4 is wrong
# 317 is too high
# 313 ?




