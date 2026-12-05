import os

i = 'test'
#i = 'real'

with open(i, 'r') as fd:
    f = fd.read()
    

grid = []
for line in f.split("\n"):
    l = []
    for i in line:
        l.append(i)
    grid.append(l)
    
mod = len(grid[0])

for i in grid:
    print(i)
print("------")

squares = 0
squares_list = []
sorted_trees = []

def is_square(tree):
    print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
    counter = 0
    list_of_trees = squares_list[squares_list.index(tree)+1:]

    print(f"first:  {tree}")
    print(list_of_trees)

    for possible_tree in list_of_trees:
        
        if tree[0] == possible_tree[0]:
            ##print(f"same line: {tree[0]}, {possible_tree[0]}")
            third  = [possible_tree[1], tree[0]]
            fourth = [possible_tree[1], possible_tree[1]]
            ##print(f"search for => {third}, {fourth}")
            for i in squares_list:
                #print(f"trying to match {i} with third: {third}")
                if i == third:
                    for ii in squares_list:
                        #print(f"trying to match {ii} with fourth: {fourth}")
                        if ii == fourth:
                            print("found possible one!")
                            if tree != possible_tree and tree != third and tree != fourth:
                                if possible_tree != third and possible_tree != fourth:
                                    if third != fourth:
                                        s = sorted([tree, possible_tree, third, fourth])
                                        print(f"f    = {tree}")
                                        print(f"s[0] = {s[0]}")
                                        if s[0] is tree:
                                            sorted_trees.append(s)
                                            print(f"REAL! {s}")
                                            return True
    return False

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

#print(squares_list)

for tree in squares_list:
    if is_square(tree):
        squares += 1


# 126 is too low
print("-----")
print(squares)
print(sorted_trees)