import os
import itertools
import math
from pprint import pprint as p


i = 'test'
#i = 'real'

with open(i, 'r') as fd:
    f = fd.read() 

shovel = []
is_at = []
from_ = []
between = []
for line in f.split("\n"):
    print(line)
    if "is at" in line:
        is_at.append(line)
    elif "from" in line:
        from_.append(line)
    elif "SHOVEL" in line:
        shovel.append(line)
    elif "between" in line:
        between.append(line)


print()
print(f"shovel {shovel}")


points = {}

for i in range(2):

    # start with knowns
    print()
    print(f"is at {is_at}")
    for line in is_at:
        try:
            name  = line.split(" is at")[0]
            coord = line.split("is at ")[1:]
            coord = coord[0].split(",")
            coord = (int(coord[0]), int(coord[1]))
            points.update({name:coord})
        except:
            pass

    print("points after is at")
    print(points)

    # get from ones next
    print("\n\n")
    print(f"from {from_}")
    for line in from_:
        try:
            name  = line.split(" is ")[0]
            dest  = line.split(" from ")[1]
            dest_coord = points.get(dest)
            temp_coord = line.split(" is ")[1].split(" from ")[0].split(",")
            temp_coord = (temp_coord[0], int(temp_coord[1]))
            print('?????????')
            print(dest_coord)
            print(temp_coord)
            # x 
            if "+" in temp_coord[0]:
                x = dest_coord[0] + int(temp_coord[0])
            else:
                x = dest_coord[0] - int(temp_coord[0])

            # y
            if "+" in temp_coord[0]:
                y = dest_coord[1] + int(temp_coord[1])
            else:
                y = dest_coord[1] - int(temp_coord[1])

            print(x, y)
            coord = (x, y)
            points.update({name:coord})
        except:
            pass

    # get betwen next
    print("\n\n")
    print(f"between {between}")
    for line in between:
        try:
            name  = line.split(" is ")[0]
            #print(name)
            z = line.split(" is between ")[1]
            z = z.split(" and ")
            a = z[0]
            b = z[1]
            #print(a, b)
            
            p1 = points.get(a)
            p2 = points.get(b)
            #print(p1, p2)

            midpoint = (int((p1[0] + p2[0]) / 2), int((p1[1] + p2[1]) / 2))
            #print(midpoint)
            coord = midpoint
            points.update({name:coord})
        except:
            pass


print("\n\n\n\n\n\n\n\n\n\n\n\n")
p(points)

# get betwen next
print("\n\n")
print(f"SHOVEL {shovel}")
#SHOVEL is between F and C

for line in shovel:
    try:
        name  = line.split(" is ")[0]
        #print(name)
        z = line.split(" is between ")[1]
        z = z.split(" and ")
        a = z[0]
        b = z[1]
        #print(a, b)
        
        p1 = points.get(a)
        p2 = points.get(b)
        #print(p1, p2)

        midpoint = (int((p1[0] + p2[0]) / 2), int((p1[1] + p2[1]) / 2))
        #print(midpoint)
        coord = midpoint
        print("SHOVEL IS AT: ")
        print(coord)
        #points.update({name:coord})
    except:
        pass

"""
You can find the SHOVEL by following the instructions as necessary:

SHOVEL is between F and C. F is at 9960,13817, but C is unknown.
C is -91,+60 from D, but the location of D is unknown.
D is between E (at 10379,13888) and B (unknown).
B is +17,-161 from A (which is at 10606,13707). So, B must be at 10623,13546.
Now that B and E are known, D must be exactly halfway between them at 10501,13717.
That means C must be at 10410,13777 (-91,+60 from D).
Since SHOVEL is exactly halfway between F (9960,13817) and C, SHOVEL must be at 10185,13797.
"""

# do not calcuate if found!