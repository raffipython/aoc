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
        print("A")
        #print(f"==> if acc: {line}")
        #print(accumlator)
        #print(parts)
        op = parts[7]
        #print(op)
        condition = int(parts[8])
        #print(condition)
        if op == ">":
            print("AAA")
            i = accumlator > condition
        elif op == "<":
            print("AAB")
            i = accumlator < condition
        #print("++++++++++")
        if i:
            print("ABA")
            if parts[2] == "acc":
                print("ABAA")
                if parts[3] == "+":
                    print("ABAAA")
                    return accumlator + int(parts[4])
                else:
                    print("ABAAB")
                    return accumlator - int(parts[4])
            else:
                print("ABAB")
                if parts[3] == "+":
                    print("ABABA")
                    return int(parts[2]) + accumlator
                else:
                    print("ABABA")
                    return int(parts[2]) - accumlator 
        else:
            print("ABB")
            return accumlator
    else:
        print("B")
        if parts[2] == "acc":
            print("BA")
            if parts[3] == "+":
                print("BAA")
                return accumlator + int(parts[4])
            else:
                print("BAB")
                return accumlator - int(parts[4])
        else:
            print("BB")
            if parts[3] == "+":
                print("BBA")
                return int(parts[2]) + accumlator
            else:
                print("BBB")
                return int(parts[2]) - accumlator 

#accumlator = 2026

## good! 
#accumlator = -100000000 # part two first example

###
for i in range(-5000000000000, -400000000):
    accumlator = i


    for line in lines:
        print(f"\n------\nbefore: {accumlator} | {line}")
        accumlator = line_parser(accumlator, line)
        print(f"after: {accumlator}")

    print(accumlator)
    if accumlator == 2026:
        print("GOOD!")
    # 50 is too low