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
