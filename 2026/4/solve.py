import os

i = 'test'
#i = 'real'

with open(i, 'r') as fd:
    f = fd.read() 

barcodes = []
for line in f.split("\n"):
    barcodes.append(line)

print(barcodes)
for i in barcodes:
    #print(len(i))
    pass