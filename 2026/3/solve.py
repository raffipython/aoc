import os

i = 'test'
i = 'real'

with open(i, 'r') as fd:
    f = fd.read() 

grid = []
for line in f.split("\n"):
    l = []
    for i in line:
        l.append(i)
    grid.append(l)
    
mod = len(grid[0])

squares = 0
squares_list = []
sorted_trees = []

x = 0
y = 0

for j in grid:   
    for k in j:
        if k == "#":
            temp_x = x % mod
            temp_y = y % mod
            squares_list.append([temp_x, temp_y])            
        y += 1
    x += 1

print("squares_list")
print(squares_list)
print(len(squares_list))

def candidate_square(square, size):

    #print(square[0])
    #print(square[1])

    tl = [square[0], square[1]]
    tr = [square[0], square[1]+size]
    bl = [square[0]+size, square[1]]
    br = [square[0]+size, square[1]+size]

    #print(f"candidate is: {tl} {tr} {bl} {br}")
    #print(squares_list)
    if tl in squares_list and tr in squares_list and bl in squares_list and br in squares_list:
        #print("FOUND!")
        return True
    #print("NOT NOT NOT FOUND")
    return False

for tree in squares_list:
    for i in range(1,mod):        
        #print(f"finding square of size {i} [the mod size is {mod}]")
        if candidate_square(tree, i):
            squares += 1


# 126 is too low
# 298 worked for part 1 !
print("-----")
print(squares)
