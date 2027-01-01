import os
import sys

i = 'test'
i = 'real'

with open(i, 'r') as fd:
    f = fd.read()
    lines = f

print("++++++++++")
print(lines)
print(len(lines))
print("++++++++++")
# 1084
total = 0
counter = 0
for i in lines[1084]:
    try:
        print("=========")
        print(i)
        #print(counter)
        counter += 1084
        Z = lines[counter]

    except:
        Z = lines[0]

    if i == Z:
        total += int(i)
print('===========================')
print(total)


    