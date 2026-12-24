import os
import sys

#i = 'test'
i = 'real'

with open(i, 'r') as fd:
    f = fd.read()
    lines = f.split('\n')[0]

print(lines)
print(lines.count("("))
print(lines.count(")"))

print(lines.count("(") - lines.count(")"))


# part two

position = 0
counter = 1

for i in lines:
    print("---------------")
    print(i)
    if i == ")":
        position = position - 1
        if position == -1:
            print(position, counter)
            sys.exit(0)
    else:
        position = position + 1
        if position == -1:
            print(position, counter)
            sys.exit(0)
    counter += 1
            

