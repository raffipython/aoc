import os
import itertools
import math
from pprint import pprint as p


#i = 'test'
i = 'real'

with open(i, 'r') as fd:
    f = fd.read() 
    lines = f.split("\n")

#print(f)


statements = []

def line_parser(accumlator, line):
    parts = line.split(" ")
    #print(parts)
    if "if acc" in line:
        #print(f"==> if acc: {line}")
        #print(accumlator)
        #print(parts)
        op = parts[7]
        #print(op)
        condition = int(parts[8])
        #print(condition)
        if op == ">":
            i = accumlator > condition
        elif op == "<":
            i = accumlator < condition
        #print("++++++++++")
        if i:
            if parts[2] == "acc":
                if parts[3] == "+":
                    return accumlator + int(parts[4])
                else:
                    return accumlator - int(parts[4])
            else:
                if parts[3] == "+":
                    return int(parts[2]) + accumlator
                else:
                    return int(parts[2]) - accumlator 
        else:
            return accumlator
    else:
        if parts[2] == "acc":
            if parts[3] == "+":
                return accumlator + int(parts[4])
            else:
                return accumlator - int(parts[4])
        else:
            if parts[3] == "+":
                return int(parts[2]) + accumlator
            else:
                return int(parts[2]) - accumlator 

accumlator = 2026
for line in lines:
    accumlator = line_parser(accumlator, line)

print(accumlator)