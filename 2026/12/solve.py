import os
import itertools
import math
from pprint import pprint as p


i = 'test'
#i = 'real'

with open(i, 'r') as fd:
    f = fd.read() 
    lines = f.split("\n")

print(f)
