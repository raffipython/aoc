import os
import itertools
import math
from pprint import pprint as p


i = 'test'
#i = 'real'

with open(i, 'r') as fd:
    f = fd.read() 


seed = ""
start = 0
length = 0
for line in f.split("\n"):
    print(line)
    if "Seed" in line:
        seed = line.split(": ")[1]
    elif "start" in line:
        start = int(line.split(": ")[1])
    elif "length" in line:
            length = int(line.split(": ")[1])
print(seed, start, length)

# part two
start = start + 100000000000000


step = 1
current_length = 0
word = seed
##while current_length < length:
while current_length < start+1:
    #print("++++++++++++++++")
    #print(f"step {step}")
    ## extend
    # get temp current length
    c = word[step-1:step-1+step]
    #print(f"before\t{c}")
    c = c[::-1]
    #print(f"after\t{c}")

    new = word + c
    #print(f"new\t{new}")

    word = new   
    step += 1

    current_length = len(word)
    #print(current_length)
    print(step)

#print(word)
print(f"Password is: {word[start-1:start-1+length]}")



