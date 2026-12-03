import os

i = 'test'
#i = 'real'

with open(i, 'r') as fd:
    f = fd.read()
    program = f.split('\n')[0]

print(program)

# rvbgyo
print(program.count('r'))

p = "r" * program.count('r') + "v" * program.count('v') + "b" * program.count('b') + "g" * program.count('g') + "y" * program.count('y') + "o" * program.count('o')
print(p)

program = p 
import os

i = 'waypoints'
#i = 'real'

with open(i, 'r') as fd:
    waypoints = fd.read()

print(waypoints)

#################

# roygbv
# rvbgyo 
# rvvvbg 33 

current = 'r'
counter = 0

d = {'r': 6, 'v': 5, 'b': 4, 'g': 3, 'y': 2, 'o': 1}

for i in program:
    print("========")
    print(i)
    c = d.get(i)
    print(c)
    counter += c
    print(counter)

    zz = """
    if current == 'r':
        if i == "o":
            counter += 1
        if i == "y":
            counter += 2
        if i == "g":
            counter += 3
        if i == "b":
            counter += 4           
        if i == "v":
            counter += 5 
        if i == "r":
            counter += 6        

    if current == 'o':
        if i == "y":
            counter += 1
        if i == "g":
            counter += 2
        if i == "b":
            counter += 3
        if i == "v":
            counter += 4           
        if i == "r":
            counter += 5 
        if i == "o":
            counter += 6    

    if current == 'y':
        if i == "g":
            counter += 1
        if i == "b":
            counter += 2
        if i == "v":
            counter += 3
        if i == "r":
            counter += 4           
        if i == "o":
            counter += 5 
        if i == "y":
            counter += 6                

    if current == 'g':
        if i == "b":
            counter += 1
        if i == "v":
            counter += 2
        if i == "r":
            counter += 3
        if i == "o":
            counter += 4           
        if i == "y":
            counter += 5 
        if i == "g":
            counter += 6        

    if current == 'b':
        if i == "v":
            counter += 1
        if i == "r":
            counter += 2
        if i == "o":
            counter += 3
        if i == "y":
            counter += 4           
        if i == "g":
            counter += 5 
        if i == "b":
            counter += 6    

    if current == 'v':
        if i == "r":
            counter += 1
        if i == "o":
            counter += 2
        if i == "y":
            counter += 3
        if i == "g":
            counter += 4           
        if i == "b":
            counter += 5 
        if i == "v":
            counter += 6  
"""

    current = i
    print(counter)

